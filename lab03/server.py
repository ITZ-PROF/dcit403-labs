"""Lab 3, Steps 2, 4 and 5: pharmacy MCP server.

Run from inside lab03/ so the data path resolves.
Read tools (percepts): check_stock, search_items, list_expiring, get_price
Write tool (action):   record_sale
Every call is logged to evidence/tool_calls.jsonl.
"""
import csv
import functools
import json
import time
from datetime import date, datetime, timedelta
from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("pharmacy-stock")

HERE = Path(__file__).parent
DATA = HERE / "data" / "pharmacy_stock.csv"
LOG = HERE / "evidence" / "tool_calls.jsonl"


def load() -> list[dict]:
    with open(DATA, newline="") as f:
        return list(csv.DictReader(f))


def save(rows: list[dict]) -> None:
    with open(DATA, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def logged(fn):
    """Step 5: log every tool call (time, tool, args, short result, duration ms)."""
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        entry = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "tool": fn.__name__,
            "arguments": kwargs if kwargs else list(args),
            "result_summary": str(result)[:120],
            "duration_ms": round((time.perf_counter() - start) * 1000, 2),
        }
        LOG.parent.mkdir(exist_ok=True)
        with open(LOG, "a") as f:
            f.write(json.dumps(entry) + "\n")
        return result
    return wrapper


@mcp.tool()
@logged
def check_stock(item: str, strength: str = "") -> list[dict]:
    """Return stock rows whose item name contains item (and strength, if given).
    Each row has item, strength, form, quantity, unit_price_ghs and expiry_date.
    Use this for questions like 'Do we have amoxicillin 500mg?'."""
    rows = [r for r in load() if item.lower() in r["item"].lower()]
    if strength:
        rows = [r for r in rows if strength.lower() in r["strength"].lower()]
    return rows


@mcp.tool()
@logged
def search_items(query: str) -> list[dict]:
    """Search all stock rows where the query appears in the item name, strength
    or form. Use this for vague questions such as 'what antibiotics do we have?'."""
    q = query.lower()
    return [r for r in load()
            if q in r["item"].lower() or q in r["strength"].lower()
            or q in r["form"].lower()]


@mcp.tool()
@logged
def list_expiring(days: int) -> list[dict]:
    """List items whose expiry_date is within the next `days` days from today
    (including items already expired). Expiry dates are YYYY-MM-DD."""
    cutoff = date.today() + timedelta(days=days)
    out = []
    for r in load():
        try:
            if date.fromisoformat(r["expiry_date"]) <= cutoff:
                out.append(r)
        except ValueError:
            continue  # skip rows with a malformed date
    return out


@mcp.tool()
@logged
def get_price(item: str, strength: str, qty: int = 1) -> dict:
    """Return the total price in GHS for qty packs of an item and strength,
    e.g. 'What do 2 packs of paracetamol cost?'. Does not change stock."""
    rows = [r for r in load()
            if item.lower() in r["item"].lower()
            and strength.lower() in r["strength"].lower()]
    if not rows:
        return {"error": f"No stock row found for {item} {strength}."}
    r = rows[0]
    unit = float(r["unit_price_ghs"])
    return {"item": r["item"], "strength": r["strength"], "qty": qty,
            "unit_price_ghs": unit, "total_ghs": round(unit * qty, 2)}


@mcp.tool()
@logged
def record_sale(item: str, strength: str, qty: int) -> dict:
    """ACTION: record a sale and REDUCE stock by qty packs. Only call this when
    the user clearly asks to sell or record a sale. Needs the exact item name,
    strength and a positive whole number qty. Refuses if stock is insufficient."""
    if qty <= 0:
        return {"ok": False, "message": "Refused: quantity must be a positive number."}
    rows = load()
    matches = [r for r in rows
               if r["item"].lower() == item.lower()
               and r["strength"].lower() == strength.lower()]
    if len(matches) != 1:
        return {"ok": False,
                "message": f"Refused: expected exactly one match for {item} {strength}, "
                           f"found {len(matches)}. Check the name and strength first."}
    row = matches[0]
    available = int(row["quantity"])
    if qty > available:
        return {"ok": False,
                "message": f"Refused: only {available} packs of {item} {strength} in stock, "
                           f"cannot sell {qty}."}
    row["quantity"] = str(available - qty)
    save(rows)
    return {"ok": True,
            "message": f"Sold {qty} x {item} {strength}. {available - qty} packs left."}


if __name__ == "__main__":
    mcp.run()