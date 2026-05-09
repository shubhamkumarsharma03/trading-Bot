"""Order placement utilities for the trading bot.

Provides `place_market_order` and `place_limit_order` wrappers around the client.
Includes logging and exception handling.
"""
from __future__ import annotations

import logging
from typing import Any, Dict, Optional

from .client import BinanceClient, BinanceClientError

LOGGER = logging.getLogger(__name__)


def place_market_order(client: BinanceClient, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
    """Place a MARKET order.

    Raises BinanceClientError on API or network failures.
    """
    try:
        payload = client.place_order(symbol=symbol, side=side, order_type="MARKET", quantity=quantity)
        LOGGER.info("Market order payload: %s", payload)
        return payload
    except BinanceClientError:
        LOGGER.exception("Failed to place market order")
        raise


def place_limit_order(client: BinanceClient, symbol: str, side: str, quantity: float, price: float, time_in_force: str = "GTC") -> Dict[str, Any]:
    """Place a LIMIT order.

    Raises BinanceClientError on API or network failures.
    """
    try:
        payload = client.place_order(
            symbol=symbol, side=side, order_type="LIMIT", quantity=quantity, price=price, time_in_force=time_in_force
        )
        LOGGER.info("Limit order payload: %s", payload)
        return payload
    except BinanceClientError:
        LOGGER.exception("Failed to place limit order")
        raise


__all__ = ["place_market_order", "place_limit_order"]
