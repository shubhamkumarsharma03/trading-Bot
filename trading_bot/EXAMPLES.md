# Examples & Run Instructions

This file provides quick commands and sample outputs for running the trading bot locally against Binance Futures Testnet.

Prerequisites

- Create a `.env` file in the project root from `.env.example` and fill in `BINANCE_API_KEY` and `BINANCE_API_SECRET`.
- Install dependencies:

```bash
pip install -r requirements.txt
```

Basic usage

Market order example (buy):

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```


Expected terminal output (example):

![](assets/output.png)

Or textual form (matching image):





Limit order example (sell):

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

Expected terminal output (example):

![](assets/sell.png)

Or textual form (matching image):

Logs

- Runtime logs (requests, responses, and errors) are written to `logs/trading.log` and also printed to console.
- Example log entries were added to [trading_bot/logs/trading.log](trading_bot/logs/trading.log) for reference.

Notes

- The CLI will validate inputs locally before making API calls. For LIMIT orders the `--price` flag is required.
- If you want to test without interacting with Binance, you can temporarily stub `BinanceClient.place_order` to return a fake response.
