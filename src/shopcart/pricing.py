"""Obliczenia cenowe: VAT, zaokrąglanie do groszy i formatowanie kwot.

Wszystkie kwoty pieniężne w projekcie są typu Decimal. Do groszy zaokrąglamy
wyłącznie przez to_money (ROUND_HALF_UP), nigdy przez round().
"""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal

GROSZ = Decimal("0.01")


def to_money(amount: Decimal) -> Decimal:
    """Zaokrągla kwotę do groszy (ROUND_HALF_UP), np. 0.125 -> 0.13."""
    return amount.quantize(GROSZ, rounding=ROUND_HALF_UP)


def gross(net: Decimal, vat_rate: Decimal) -> Decimal:
    """Zwraca kwotę brutto zaokrągloną do groszy."""
    return to_money(net * (1 + vat_rate))


def format_pln(amount: Decimal) -> str:
    """Formatuje kwotę po polsku, np. Decimal('1234.5') -> '1234,50 zł'."""
    return f"{to_money(amount)} zł".replace(".", ",")
