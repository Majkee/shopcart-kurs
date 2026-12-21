from decimal import Decimal

import pytest

from shopcart.pricing import format_pln, gross, to_money


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        ("0.125", "0.13"),  # ROUND_HALF_EVEN dałby 0.12
        ("0.135", "0.14"),
        ("2.675", "2.68"),
        ("10", "10.00"),
        ("0.124", "0.12"),
    ],
)
def test_to_money_rounds_half_up_to_grosz(amount, expected):
    result = to_money(Decimal(amount))
    assert isinstance(result, Decimal)
    assert result == Decimal(expected)
    assert result.as_tuple().exponent == -2


def test_gross_adds_vat_and_rounds_to_grosz():
    assert gross(Decimal("49.99"), Decimal("0.23")) == Decimal("61.49")


def test_gross_rounds_half_up():
    # 0.50 * 1.05 = 0.525 -> 0.53 (HALF_EVEN dałby 0.52)
    assert gross(Decimal("0.50"), Decimal("0.05")) == Decimal("0.53")


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        ("1283.12", "1283,12 zł"),
        ("0", "0,00 zł"),
        ("1283.125", "1283,13 zł"),
        ("4.5", "4,50 zł"),
    ],
)
def test_format_pln(amount, expected):
    assert format_pln(Decimal(amount)) == expected
