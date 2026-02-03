#!/usr/bin/env python3
import argparse
from bot.logging_config import setup_logger
from bot.orders import place_order

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument('symbol', help="e.g., BTCUSDT")
    parser.add_argument('side', choices=['BUY', 'SELL'], help="Order side")
    parser.add_argument('type', choices=['MARKET', 'LIMIT'], help="Order type")
    parser.add_argument('quantity', type=float, help="Order quantity")
    parser.add_argument('--price', type=float, help="Price (required for LIMIT)")
    
    args = parser.parse_args()
    
    if args.type == 'LIMIT' and args.price is None:
        print("Error: --price required for LIMIT orders")
        return
    
    print("Order Summary:")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")
    if args.price:
        print(f"Price: {args.price}")
    
    try:
        response = place_order(args.symbol, args.side, args.type, args.quantity, args.price)
        print("\nOrder Response:")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty', 'N/A')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")
        print("SUCCESS: Order placed!")
    except ValueError as e:
        print(f"Validation error: {e}")
        logger.error(f"Validation error: {e}")
    except Exception as e:
        print(f"Failed: {e}")
        logger.error(f"Failure: {e}")

if __name__ == "__main__":
    main()
