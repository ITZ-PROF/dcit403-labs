import asyncio
import csv
from pathlib import Path

import server


ROOT = Path(__file__).resolve().parent


def test_read_tools():
    rows = server.check_stock("amoxicillin", "500mg")
    assert len(rows) == 1
    assert rows[0]["quantity"] == "40"
    assert server.get_price("paracetamol", "500mg", 2)["total_ghs"] == 16.0
    assert server.list_expiring(60)


def test_sale_safety_and_restore():
    backup = ROOT / "data" / "pharmacy_stock.csv.backup"
    backup.write_bytes((ROOT / "data" / "pharmacy_stock.csv").read_bytes())
    try:
        result = server.record_sale("amoxicillin", "500mg", 1)
        assert result["ok"] is True

        rows = server.load()
        row = next(r for r in rows
                   if r["item"].lower() == "amoxicillin"
                   and r["strength"] == "500mg")
        assert row["quantity"] == "39"

        oversale = server.record_sale("amoxicillin", "500mg", 100000)
        assert oversale["ok"] is False
        assert "only" in oversale["message"]
        assert server.record_sale("amoxicillin", "500mg", 0)["ok"] is False
    finally:
        (ROOT / "data" / "pharmacy_stock.csv").write_bytes(backup.read_bytes())
        backup.unlink()


if __name__ == "__main__":
    test_read_tools()
    test_sale_safety_and_restore()
    print("Lab 3 tool tests passed.")
