"""Kody rabatowe."""

from __future__ import annotations

from decimal import Decimal

DISCOUNT_CODES: dict[str, dict] = {
    "LATO10": {"type": "percent", "value": 10},
    "WITAJ20": {"type": "fixed", "value": 20},
    "DUZE15": {"type": "percent", "value": 15, "min_total": 300},
}


class InvalidDiscountCodeError(ValueError):
    """Nieznany kod rabatowy."""


class DiscountNotApplicableError(ValueError):
    """Kod istnieje, ale nie spełniono jego warunków (np. minimalnej kwoty)."""


def normalize_code(code: str) -> str:
    """Ujednolica kod wpisany przez klienta: bez spacji wokół, wielkimi literami."""
    return code.strip().upper()


def get_discount(code: str) -> dict:
    rule = DISCOUNT_CODES.get(normalize_code(code))
    if rule is None:
        raise InvalidDiscountCodeError(f"Nieznany kod rabatowy: {code.strip()}")
    return rule


def apply_discount(total: Decimal, code: str) -> Decimal:
    """Zwraca kwotę brutto po rabacie (niezaokrągloną; zaokrągla wywołujący)."""
    rule = get_discount(code)
    if total < Decimal(rule.get("min_total", 0)):
        raise DiscountNotApplicableError(
            f"Kod {normalize_code(code)} wymaga zamówienia za min. {rule['min_total']} zł"
        )
    value = Decimal(rule["value"])
    if rule["type"] == "percent":
        return total * (1 - value / 100)
    if rule["type"] == "fixed":
        return max(total - value, Decimal("0"))
    raise ValueError(f"Nieznany typ rabatu: {rule['type']}")
