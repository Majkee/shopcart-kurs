from decimal import Decimal

import pytest

from shopcart.discounts import (
    DiscountNotApplicableError,
    InvalidDiscountCodeError,
    apply_discount,
    get_discount,
)


def test_percent_discount():
    assert apply_discount(Decimal("200.0"), "LATO10") == Decimal("180.0")


def test_fixed_discount():
    assert apply_discount(Decimal("100.0"), "WITAJ20") == Decimal("80.0")


def test_min_total_not_met():
    with pytest.raises(DiscountNotApplicableError):
        apply_discount(Decimal("100.0"), "DUZE15")


def test_min_total_met():
    assert apply_discount(Decimal("400.0"), "DUZE15") == Decimal("340.0")


@pytest.mark.parametrize("code", ["lato10", "Lato10", "LATO10", "  LATO10  ", "\tlato10\n"])
def test_code_ignores_case_and_surrounding_whitespace(code):
    assert get_discount(code) == get_discount("LATO10")
    assert apply_discount(Decimal("200.0"), code) == Decimal("180.0")


def test_unknown_code_has_readable_message():
    with pytest.raises(InvalidDiscountCodeError, match=r"^Nieznany kod rabatowy: XYZ$"):
        get_discount("XYZ")


def test_unknown_code_message_shows_code_without_surrounding_whitespace():
    with pytest.raises(InvalidDiscountCodeError, match=r"^Nieznany kod rabatowy: xyz$"):
        get_discount("  xyz ")


def test_fixed_discount_larger_than_total_gives_zero():
    """#2: rabat kwotowy większy od kwoty nie może dać ujemnego wyniku."""
    assert apply_discount(Decimal("4.91"), "WITAJ20") == 0


@pytest.mark.parametrize("code", ["LATO10", "WITAJ20", "DUZE15"])
def test_discount_returns_decimal(code):
    assert isinstance(apply_discount(Decimal("400.00"), code), Decimal)


def test_percent_discount_is_exact():
    # 195.57 * 0.9 = 176.013 — dokładnie, bez ogona float
    assert apply_discount(Decimal("195.57"), "LATO10") == Decimal("176.013")
