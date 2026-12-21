"""Modele danych sklepu."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

DEFAULT_VAT_RATE = Decimal("0.23")


@dataclass(frozen=True)
class Product:
    """Produkt z katalogu. Cena jest ceną NETTO w PLN (Decimal)."""

    sku: str
    name: str
    price: Decimal
    category: str
    vat_rate: Decimal = DEFAULT_VAT_RATE


@dataclass
class CartLine:
    """Jedna pozycja w koszyku."""

    product: Product
    quantity: int

    @property
    def net_total(self) -> Decimal:
        return self.product.price * self.quantity
