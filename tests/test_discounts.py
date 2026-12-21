import pytest

from shopcart.discounts import (
    DiscountNotApplicableError,
    InvalidDiscountCodeError,
    apply_discount,
    get_discount,
)


def test_percent_discount():
    assert apply_discount(200.0, "LATO10") == pytest.approx(180.0)


def test_fixed_discount():
    assert apply_discount(100.0, "WITAJ20") == pytest.approx(80.0)


def test_min_total_not_met():
    with pytest.raises(DiscountNotApplicableError):
        apply_discount(100.0, "DUZE15")


def test_min_total_met():
    assert apply_discount(400.0, "DUZE15") == pytest.approx(340.0)


@pytest.mark.parametrize("code", ["lato10", "Lato10", "LATO10", "  LATO10  ", "\tlato10\n"])
def test_code_ignores_case_and_surrounding_whitespace(code):
    assert get_discount(code) == get_discount("LATO10")
    assert apply_discount(200.0, code) == pytest.approx(180.0)


def test_unknown_code_has_readable_message():
    with pytest.raises(InvalidDiscountCodeError, match=r"^Nieznany kod rabatowy: XYZ$"):
        get_discount("XYZ")


def test_unknown_code_message_shows_code_without_surrounding_whitespace():
    with pytest.raises(InvalidDiscountCodeError, match=r"^Nieznany kod rabatowy: xyz$"):
        get_discount("  xyz ")


def test_fixed_discount_larger_than_total_gives_zero():
    """#2: rabat kwotowy większy od kwoty nie może dać ujemnego wyniku."""
    assert apply_discount(4.91, "WITAJ20") == 0
