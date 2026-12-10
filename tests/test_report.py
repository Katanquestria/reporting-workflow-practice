"""Tests that guard the monthly report totals."""

from decimal import Decimal

from report import monthly_totals


def test_monthly_totals_adds_up_each_month():
    # Made-up sales. The expected totals were worked out by hand.
    sales = [
        {"shop_id": "S01", "date": "2026-01-04", "amount": "10.00"},
        {"shop_id": "S02", "date": "2026-01-20", "amount": "5.50"},
        {"shop_id": "S01", "date": "2026-02-03", "amount": "7.00"},
    ]

    assert monthly_totals(sales) == {
        "2026-01": Decimal("15.50"),
        "2026-02": Decimal("7.00"),
    }
