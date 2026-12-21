from decimal import Decimal

import pytest

from shopcart.cart import Cart
from shopcart.discounts import InvalidDiscountCodeError


def test_empty_cart_total_is_zero(catalog):
    assert Cart(catalog).total() == 0


def test_adding_same_sku_merges_lines(catalog):
    cart = Cart(catalog)
    cart.add("KUB-001")
    cart.add("KUB-001", 2)
    assert len(cart.lines) == 1
    assert cart.item_count() == 3


def test_add_rejects_non_positive_quantity(catalog):
    with pytest.raises(ValueError):
        Cart(catalog).add("KUB-001", 0)


def test_remove(catalog):
    cart = Cart(catalog)
    cart.add("KUB-001")
    cart.add("TSH-001")
    cart.remove("KUB-001")
    assert [line.product.sku for line in cart.lines] == ["TSH-001"]


def test_total_includes_vat(catalog):
    cart = Cart(catalog)
    cart.add("TSH-001", 2)  # 2 x 49.99 netto
    assert cart.total() == Decimal("122.98")


def test_total_with_percent_code(catalog):
    cart = Cart(catalog)
    cart.add("BLU-001")  # 159.00 netto -> 195.57 brutto
    cart.apply_code("LATO10")
    assert cart.total() == Decimal("176.01")


def test_unknown_code_is_rejected(catalog):
    with pytest.raises(InvalidDiscountCodeError):
        Cart(catalog).apply_code("NIEISTNIEJE")


@pytest.mark.parametrize("code", ["lato10", "Lato10", "  LATO10  "])
def test_cart_accepts_code_in_any_case_with_spaces(catalog, code):
    cart = Cart(catalog)
    cart.add("BLU-001")  # 195.57 brutto
    cart.apply_code(code)
    assert cart.discount_code == "LATO10"
    assert cart.total() == Decimal("176.01")


def test_fixed_code_never_makes_total_negative(catalog):
    """#2: WITAJ20 (-20 zł) na długopis za 4,91 zł brutto dawał -15,09 zł."""
    cart = Cart(catalog)
    cart.add("DLG-001")  # 3.99 netto -> 4.91 brutto
    cart.apply_code("WITAJ20")
    assert cart.total() == 0


def test_empty_cart_amounts_are_decimal(catalog):
    cart = Cart(catalog)
    for amount in (cart.subtotal_net(), cart.subtotal_gross(), cart.total()):
        assert isinstance(amount, Decimal)
    assert cart.total() == Decimal("0.00")


def test_total_is_rounded_to_grosz_half_up(catalog):
    cart = Cart(catalog)
    cart.add("BLU-001")  # 195.57 brutto * 0.9 = 176.013
    cart.apply_code("LATO10")
    total = cart.total()
    assert isinstance(total, Decimal)
    assert total.as_tuple().exponent == -2


def test_mixed_vat_rates(catalog):
    cart = Cart(catalog)
    cart.add("KSI-001")  # 69.00 * 1.05 = 72.45
    cart.add("KUB-001", 3)  # 89.97 * 1.23 = 110.6631 -> 110.66
    assert cart.subtotal_net() == Decimal("158.97")
    assert cart.subtotal_gross() == Decimal("183.11")
    assert cart.total() == Decimal("183.11")


def test_vat_exactly_half_grosz_rounds_up(catalog):
    """#4: 24.50 * 1.23 = 30.135 dokładnie -> 30.14 (na float wychodziło 30.134999... -> 30.13)."""
    cart = Cart(catalog)
    cart.add("NOT-001")
    assert cart.subtotal_gross() == Decimal("30.14")
