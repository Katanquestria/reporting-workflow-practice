"""Compute total sales per month from the generated sales CSV.

Usage, from the repo root:
    python logic/report.py
    python logic/report.py --input data/raw/test.csv
"""

import argparse
import csv
from decimal import Decimal
from pathlib import Path

DEFAULT_INPUT = Path(__file__).resolve().parent.parent / "data" / "sales.csv"


def read_sales(path):
    """Return the CSV rows as a list of dicts, one per sale."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def monthly_totals(sales):
    """Return a dict of month ('2026-01') -> total amount, in month order."""
    totals = {}
    seen = set()
    for sale in sales:
        # Skip duplicate rows so they are not counted twice.
        key = (sale["shop_id"], sale["date"])
        if key in seen:
            continue
        seen.add(key)

        month = sale["date"][:7]
        totals[month] = totals.get(month, Decimal("0")) + Decimal(sale["amount"])
    return dict(sorted(totals.items()))


def format_report(totals):
    """Return the report as text, one line per month."""
    lines = ["Monthly sales totals (generated data)"]
    for month, total in totals.items():
        lines.append(f"{month}:  {total:>15,.2f}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Report total sales per month.")
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    args = parser.parse_args()

    print(format_report(monthly_totals(read_sales(args.input))))


if __name__ == "__main__":
    main()
