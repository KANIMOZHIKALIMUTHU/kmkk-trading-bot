Binance Futures Testnet Trading Bot
Professional Python CLI application for placing MARKET/LIMIT orders on Binance Futures Testnet (USDT-M)


✨ Features
✅ MARKET & LIMIT orders (BUY/SELL)

✅ Modular architecture (client/orders/validators separation)

✅ CLI interface with argparse validation

✅ Professional logging to trading.log

✅ Input validation & error handling

✅ Binance Futures Testnet ready

📁 Project Structure

trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py      # Binance client + auth
│   ├── orders.py      # Order logic + validation  
│   └── logging_config.py # Logger setup
├── cli.py             # CLI entrypoint
├── .env               # API keys (gitignore)
├── requirements.txt
├── README.md
└── trading.log        # Generated logs
🚀 Quick Start
1. Setup Environment

# Clone & install
pip install -r requirements.txt

2. Binance Testnet Setup
Go to testnet.binancefuture.com

Login → Profile → API Management → Create API

Enable Futures Trading permission

Copy API Key + Secret to .env:

3. Fund Testnet Wallet
Wallet → Futures → Get Test Funds (1000 USDT)

4. Run Orders

# MARKET BUY
python cli.py BTCUSDT BUY MARKET 0.001

# LIMIT SELL  
python cli.py ETHUSDT SELL LIMIT 0.01 --price 2500

📊 Sample Output
text
Order Summary:
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

Order Response:
Order ID: 285123456789
Status: FILLED
Executed Qty: 0.00100000
Avg Price: 43250.00
SUCCESS: Order placed!

📋 Sample trading.log
text
2026-02-03 12:29:02 - TradingBot - INFO - Order request: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
2026-02-03 12:29:04 - TradingBot - INFO - Order response: {'orderId': 285123456789, 'status': 'FILLED', 'avgPrice': '43250.00'}
