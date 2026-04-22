# Binance Futures Testnet Trading Bot

## Setup
1. Clone repo
2. Install dependencies:
   pip install -r requirements.txt

3. Add API keys in cli.py

## Run

Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Features
- Market & Limit Orders
- BUY / SELL support
- CLI input validation
- Logging to file
- Error handling

## Assumptions
- Testnet API keys used
- Only USDT-M futures

## Logs
Check logs/bot.log
