"""Lab 3, Step 1: native function calling with one tool."""
import csv
import json
import os

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "pharmacy_stock.csv")


def check_stock(item: str, strength: str = "") -> list[dict]:
    """Return stock rows whose item name contains `item` (and strength, if given)."""
    with open(DATA, newline="") as f:
        rows = list(csv.DictReader(f))
    rows = [r for r in rows if item.lower() in r["item"].lower()]
    if strength:
        rows = [r for r in rows if strength.lower() in r["strength"].lower()]
    return rows


TOOLS = {"check_stock": check_stock}

tool_schemas = [{
    "type": "function",
    "function": {
        "name": "check_stock",
        "description": "Look up pharmacy stock by item name and optional strength. "
                       "Returns quantity, unit price in GHS and expiry date.",
        "parameters": {
            "type": "object",
            "properties": {
                "item": {"type": "string", "description": "Item name, e.g. amoxicillin"},
                "strength": {"type": "string", "description": "Strength, e.g. 500mg (optional)"},
            },
            "required": ["item"],
        },
    },
}]

messages = [
    {"role": "system", "content": "You are a pharmacy stock assistant. "
                                  "Use the tools for stock facts; never guess."},
    {"role": "user", "content": "Do we have amoxicillin 500mg?"},
]

resp = completion(model=MODEL, messages=messages, tools=tool_schemas, temperature=0)

msg = resp.choices[0].message
print("tool_calls:", msg.tool_calls)          # inspect what the model asked for
messages.append(msg.model_dump())
for tc in msg.tool_calls or []:
    args = json.loads(tc.function.arguments)
    result = TOOLS[tc.function.name](**args)
    messages.append({"role": "tool", "tool_call_id": tc.id,
                     "content": json.dumps(result)})
resp = completion(model=MODEL, messages=messages, tools=tool_schemas, temperature=0)
print(resp.choices[0].message.content)