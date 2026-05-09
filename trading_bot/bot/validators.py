"""Input validators for trading bot CLI.

Validate sides, order types, quantities and prices.
"""
from __future__ import annotations

from typing import Literal


OrderSide = Literal["BUY", "SELL"]
OrderType = Literal["MARKET", "LIMIT"]


class ValidationError(ValueError):
    pass


def validate_side(side: str) -> OrderSide:
    s = side.strip().upper()
    if s not in ("BUY", "SELL"):
        raise ValidationError("Invalid side. Must be BUY or SELL")
    return s  # type: ignore


def validate_type(order_type: str) -> OrderType:
    t = order_type.strip().upper()
    if t not in ("MARKET", "LIMIT"):
        raise ValidationError("Invalid order type. Must be MARKET or LIMIT")
    return t  # type: ignore


def validate_quantity(quantity: float) -> float:
    try:
        q = float(quantity)
    except (TypeError, ValueError):
        raise ValidationError("Quantity must be a numeric value")
    if q <= 0:
        raise ValidationError("Quantity must be greater than 0")
    return q


def validate_price_for_limit(order_type: str, price: Optional[float]) -> Optional[float]:
    from typing import Optional

    t = order_type.strip().upper()
    if t == "LIMIT":
        if price is None:
            raise ValidationError("LIMIT orders require a price")
        try:
            p = float(price)
        except (TypeError, ValueError):
            raise ValidationError("Price must be a numeric value")
        if p <= 0:
            raise ValidationError("Price must be greater than 0")
        return p
    return None


__all__ = [
    "validate_side",
    "validate_type",
    "validate_quantity",
    "validate_price_for_limit",
    "ValidationError",
]
