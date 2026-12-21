"""Testy raportu sprzedaży (#4: kwoty na Decimal i po polsku)."""

from decimal import Decimal
from pathlib import Path

import pytest

from shopcart.reports import load_orders, render_report, revenue_by_day, total_revenue

FIXTURE = Path(__file__).parent / "fixtures" / "orders_small.csv"


@pytest.fixture
def orders():
    return load_orders(FIXTURE)


def test_load_orders_reads_prices_as_decimal(orders):
    assert all(isinstance(o["unit_price"], Decimal) for o in orders)
    assert orders[0]["unit_price"] == Decimal("29.99")


def test_total_revenue_is_exact(orders):
    # na float: 129.92000000000002 + 211.99
    assert total_revenue(orders) == Decimal("341.91")


def test_revenue_by_day_is_exact(orders):
    assert revenue_by_day(orders) == {
        "2026-10-01": Decimal("129.92"),
        "2026-10-02": Decimal("211.99"),
    }


def test_empty_orders_give_decimal_zero():
    assert total_revenue([]) == Decimal("0")
    assert isinstance(total_revenue([]), Decimal)


def test_render_report_formats_amounts_in_polish(orders):
    report = render_report(orders)
    assert "Przychód łącznie: 341,91 zł" in report
    assert "  2026-10-01: 129,92 zł" in report
    assert "  2026-10-02: 211,99 zł" in report
    assert "0000" not in report
