# Binance Futures Testnet Trading Bot

This project is a lightweight, production-inspired CLI trading bot that can place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

**Features**
- Place MARKET and LIMIT orders
- Support BUY and SELL
- CLI interface with input validation
- Structured modules: API client, orders, validators, logging
- Console and file logging (timestamped)
- Uses `.env` for API keys (no hardcoding)

Project structure

```bash
.
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
│   └── trading.log
├── assets/
│   └── output.png
├── cli.py
├── .env.example
├── requirements.txt
├── README.md
├── EXAMPLES.md
└── .gitignore
```

Setup

1. Create a virtual environment and activate it.

Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Binance Testnet setup

1. Visit https://testnet.binancefuture.com and create a testnet account.
2. Create API keys on the testnet (enable futures permissions where required).
3. Copy `API Key` and `Secret` into a local `.env` file based on `.env.example`.

Environment variables

Create `.env` at project root with:

```
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
# optional: BINANCE_FUTURES_BASE_URL if you need to override
```

Run examples

Market order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit order:

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

Sample output

Expected terminal output (example):

![](assets/output.png)

Or textual form (matching image):




Logging

- Logs are written to `logs/trading.log` and also printed to console.
- The logger includes timestamp, level, module and message.
- Requests and responses are logged at INFO level; exceptions at ERROR.

```powershell
Get-Content logs\trading.log -Tail 50 -Wait
```

```bash
tail -n 50 logs/trading.log
```

Successful run (example)

An example real run against Binance Futures Testnet (captured for documentation):

2026-05-09 12:06:00 | INFO    | bot.client | Request => POST https://testnet.binancefuture.com/fapi/v1/order {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001, 'timestamp': 1778308560270, 'signature': 'a180581d03f70e0119f11b478ea164c378433f208cd7ec2e9daab3bfb5fed75d'}
2026-05-09 12:06:00 | INFO    | bot.client | Response <= {'orderId': 13122977201, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': '3PG7PmV0vCIVSs7mtdeb0b', 'price': '0.00', 'avgPrice': '0.00', 'origQty': '0.0010', 'executedQty': '0.0000'}
2026-05-09 12:06:00 | INFO    | bot.orders | Market order payload: {'orderId': 13122977201, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': '3PG7PmV0vCIVSs7mtdeb0b', 'price': '0.00', 'avgPrice': '0.00', 'origQty': '0.0010', 'executedQty': '0.0000'}

ORDER RESPONSE (printed)

Order ID        : 13122977201
Status          : NEW
Executed Qty    : 0.0000
Average Price   : 0.00

SUCCESS: Order placed successfully

Assumptions

- The user will supply valid testnet API keys via `.env`.
- The symbol provided is a valid USDT-M futures symbol on testnet.

Error handling

- Validation errors (invalid side/type/quantity/price) print a user-friendly message.
- Network errors, API errors, and unexpected responses are captured and rethrown as friendly errors.
- Insufficient balance or other exchange-side errors are surfaced from the Binance API message.



