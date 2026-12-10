"""Generate fake shop sales for the sample monthly report.

All rows are made up. They do not come from any real company.

Usage, from the repo root:
    python logic/generator.py
    python logic/generator.py --rows 600 --months 12 --seed 7
"""

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

DEFAULT_OUTPUT = Path(__file__).resolve().parent.parent / "data" / "sales.csv"

# Shop id -> relative share of sales. S01 gets about 6 times as many as S06.
SHOP_WEIGHTS = {"S01": 30, "S02": 25, "S03": 18, "S04": 12, "S05": 10, "S06": 5}

# Most sales are small and a few are large, which is the log-normal shape.
MEDIAN_AMOUNT = 35.00
AMOUNT_SPREAD = 0.6


def first_day_after(start, months):
    """Return the first day of the month that is `months` after `start`."""
    month_index = start.year * 12 + (start.month - 1) + months
    return date(month_index // 12, month_index % 12 + 1, 1)


def generate_sales(rows, start, months, seed):
    """Return a list of (shop_id, date, amount) tuples, sorted by date."""
    rng = random.Random(seed)
    days = (first_day_after(start, months) - start).days
    shops = list(SHOP_WEIGHTS)
    weights = list(SHOP_WEIGHTS.values())

    sales = []
    for _ in range(rows):
        shop_id = rng.choices(shops, weights=weights)[0]
        sale_date = start + timedelta(days=rng.randrange(days))
        amount = MEDIAN_AMOUNT * rng.lognormvariate(0, AMOUNT_SPREAD)
        sales.append((shop_id, sale_date.isoformat(), f"{amount:.2f}"))

    sales.sort(key=lambda sale: sale[1])
    return sales


def write_csv(sales, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["shop_id", "date", "amount"])
        writer.writerows(sales)


def parse_month(text):
    """Turn '2026-01' into the date 2026-01-01."""
    return date.fromisoformat(f"{text}-01")


def main():
    parser = argparse.ArgumentParser(description="Generate fake shop sales.")
    parser.add_argument("--rows", type=int, default=400)
    parser.add_argument("--start", type=parse_month, default="2026-01", help="first month, YYYY-MM")
    parser.add_argument("--months", type=int, default=6)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    sales = generate_sales(args.rows, args.start, args.months, args.seed)
    write_csv(sales, args.output)
    print(f"Wrote {len(sales)} generated sales to {args.output}")


if __name__ == "__main__":
    main()
