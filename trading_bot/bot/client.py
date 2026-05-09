"""Binance Futures Testnet API client (signed requests).

This module provides a lightweight wrapper to place signed requests
against the Binance USDT-M Futures Testnet API.
"""
from __future__ import annotations

import hashlib
import hmac
import logging
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv
import os

load_dotenv()

LOGGER = logging.getLogger(__name__)


# Testnet base URL for Binance Futures (USDT-M)
BASE_URL = os.getenv("BINANCE_FUTURES_BASE_URL", "https://testnet.binancefuture.com")


class BinanceClientError(Exception):
    pass


class BinanceClient:
    """Minimal Binance Futures client for placing orders.

    Loads `BINANCE_API_KEY` and `BINANCE_API_SECRET` from environment.
    """

    def __init__(self, api_key: Optional[str] = None, api_secret: Optional[str] = None, timeout: int = 10) -> None:
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        if not self.api_key or not self.api_secret:
            raise BinanceClientError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in environment")

        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key, "User-Agent": "trading-bot/1.0"})
        self.timeout = timeout

    def _sign(self, params: Dict[str, Any]) -> str:
        # Build the query string using urlencode to match requests' encoding
        # and ensure the exact same string is signed and sent.
        query = urlencode(params, doseq=True)
        signature = hmac.new(self.api_secret.encode(), query.encode(), hashlib.sha256).hexdigest()
        return signature

    def _request(self, method: str, path: str, params: Optional[Dict[str, Any]] = None, signed: bool = False) -> Dict[str, Any]:
        url = BASE_URL.rstrip("/") + path
        params = params or {}
        if signed:
            params["timestamp"] = int(time.time() * 1000)
            # Compute signature over the exact urlencode representation
            signature = self._sign(params)
            params["signature"] = signature

        try:
            LOGGER.info("Request => %s %s %s", method.upper(), url, params)
            if method.lower() == "get":
                r = self.session.get(url, params=params, timeout=self.timeout)
            elif method.lower() == "post":
                r = self.session.post(url, params=params, timeout=self.timeout)
            elif method.lower() == "delete":
                r = self.session.delete(url, params=params, timeout=self.timeout)
            else:
                raise BinanceClientError(f"Unsupported HTTP method: {method}")
        except requests.RequestException as exc:
            LOGGER.exception("Network error while calling Binance API")
            raise BinanceClientError(f"Network error: {exc}") from exc

        try:
            data = r.json()
        except ValueError:
            LOGGER.error("Non-JSON response: %s", r.text)
            raise BinanceClientError("Invalid response from Binance API (non-JSON)")

        if not r.ok:
            msg = data.get("msg") or data.get("message") or str(data)
            LOGGER.error("Binance API error: %s", msg)
            raise BinanceClientError(msg)

        LOGGER.info("Response <= %s", data)
        return data

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None, time_in_force: str = "GTC") -> Dict[str, Any]:
        """Place an order on the USDT-M futures testnet.

        Args:
            symbol: Trading pair symbol, e.g., BTCUSDT
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Limit price (required for LIMIT)
        """
        path = "/fapi/v1/order"
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }
        if order_type.upper() == "LIMIT":
            if price is None:
                raise BinanceClientError("LIMIT orders require a price")
            params["price"] = price
            params["timeInForce"] = time_in_force

        return self._request("post", path, params=params, signed=True)


__all__ = ["BinanceClient", "BinanceClientError", "BASE_URL"]
