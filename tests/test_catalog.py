from decimal import Decimal

import pytest

from shopcart.catalog import Catalog, ProductNotFoundError


def test_loads_all_products(catalog):
    assert len(catalog) == 10


def test_get_returns_product(catalog):
    product = catalog.get("KUB-001")
    assert product.name == "Kubek ceramiczny Kraków"
    assert product.price == Decimal("29.99")


def test_get_unknown_sku_raises(catalog):
    with pytest.raises(ProductNotFoundError):
        catalog.get("NIE-MA")


def test_search_is_case_insensitive(catalog):
    skus = [p.sku for p in catalog.search("KUBEK")]
    assert skus == ["KUB-001", "KUB-002"]


def test_books_have_reduced_vat(catalog):
    assert all(p.vat_rate == Decimal("0.05") for p in catalog.by_category("książki"))


def test_prices_and_vat_are_exact_decimals(catalog):
    """#4: ceny wczytane bez pośrednictwa float (brak ogonów typu 29.98999...)."""
    for p in catalog.all():
        assert isinstance(p.price, Decimal)
        assert isinstance(p.vat_rate, Decimal)
        assert p.price.as_tuple().exponent >= -2


def test_default_vat_rate_is_23_percent(catalog):
    assert catalog.get("KUB-001").vat_rate == Decimal("0.23")


def test_from_json_never_goes_through_float(tmp_path):
    path = tmp_path / "products.json"
    path.write_text(
        '[{"sku": "X-1", "name": "X", "price": 0.1, "category": "c", "vat_rate": 0.08},'
        ' {"sku": "X-2", "name": "Y", "price": 10, "category": "c"}]',
        encoding="utf-8",
    )
    cat = Catalog.from_json(path)
    assert cat.get("X-1").price == Decimal("0.1")
    assert cat.get("X-1").vat_rate == Decimal("0.08")
    assert cat.get("X-2").price == Decimal("10")
