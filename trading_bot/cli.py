"""CLI entrypoint for Binance Futures Testnet trading bot.

Usage examples:
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
  python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
"""
from __future__ import annotations

import argparse
import logging
import sys
from typing import Optional

from bot.logging_config import configure_logging, LOG_FILE
from bot.client import BinanceClient, BinanceClientError
from bot import orders
from bot import validators

try:
    from rich.console import Console
    from rich.table import Table
    RICH_AVAILABLE = True
except Exception:
    RICH_AVAILABLE = False


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    p.add_argument("--symbol", required=True, help="Trading pair symbol, e.g., BTCUSDT")
    p.add_argument("--side", required=True, help="BUY or SELL")
    p.add_argument("--type", required=True, choices=["MARKET", "LIMIT"], help="Order type: MARKET or LIMIT")
    p.add_argument("--quantity", required=True, help="Order quantity (numeric)")
    p.add_argument("--price", required=False, help="Price for LIMIT orders")
    return p.parse_args(argv)


def print_summary(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float]) -> None:
    if RICH_AVAILABLE:
        console = Console()
        table = Table(title="ORDER REQUEST SUMMARY", show_header=False)
        table.add_column("Field", style="cyan", no_wrap=True)
        table.add_column("Value", style="white")
        table.add_row("Symbol", symbol)
        table.add_row("Side", side)
        table.add_row("Order Type", order_type)
        table.add_row("Quantity", str(quantity))
        if price is not None:
            table.add_row("Price", str(price))
        console.print(table)
    else:
        print("=" * 48)
        print("ORDER REQUEST SUMMARY")
        print("=" * 48)
        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Order Type  : {order_type}")
        print(f"Quantity    : {quantity}")
        if price is not None:
            print(f"Price       : {price}")
        print("=" * 48)


def print_response(resp: dict) -> None:
    if RICH_AVAILABLE:
        console = Console()
        table = Table(title="ORDER RESPONSE", show_header=False)
        table.add_column("Field", style="magenta", no_wrap=True)
        table.add_column("Value", style="white")
        table.add_row("Order ID", str(resp.get("orderId")))
        table.add_row("Status", resp.get("status", "-"))
        table.add_row("Executed Qty", str(resp.get("executedQty", "-")))
        table.add_row("Avg Price", str(resp.get("avgPrice", resp.get("fills", "-"))))
        console.print(table)
    else:
        print("=" * 48)
        print("ORDER RESPONSE")
        print("=" * 48)
        print(f"Order ID        : {resp.get('orderId')}")
        print(f"Status          : {resp.get('status')}")
        print(f"Executed Qty    : {resp.get('executedQty')}")
        print(f"Average Price   : {resp.get('avgPrice')}")
        print()


def main(argv: Optional[list[str]] = None) -> int:
    configure_logging()
    logging.getLogger("bot").setLevel(logging.INFO)
    args = parse_args(argv)

    # Validate inputs
    try:
        side = validators.validate_side(args.side)
        order_type = validators.validate_type(args.type)
        quantity = validators.validate_quantity(args.quantity)
        price = None
        if order_type == "LIMIT":
            price = validators.validate_price_for_limit(order_type, args.price)
    except validators.ValidationError as exc:
        print(f"Input error: {exc}")
        return 2

    print_summary(args.symbol, side, order_type, quantity, price)

    try:
        client = BinanceClient()
    except BinanceClientError as exc:
        print(f"Configuration error: {exc}")
        return 3

    try:
        if order_type == "MARKET":
            resp = orders.place_market_order(client, args.symbol, side, quantity)
        else:
            resp = orders.place_limit_order(client, args.symbol, side, quantity, price)

        print_response(resp)
        print("SUCCESS: Order placed successfully")
        return 0
    except BinanceClientError as exc:
        print(f"ERROR: {exc}")
        return 4


if __name__ == "__main__":
    raise SystemExit(main())
