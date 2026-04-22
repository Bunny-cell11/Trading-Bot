import argparse
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type, validate_price
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET, LIMIT, STOP_MARKET")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT & STOP_MARKET")

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_price(args.type, args.price)

        # 🔐 Replace with your Testnet keys
        client = BinanceClient("ZFf77U3QwUK3avsAJAqTjWVHq3Eo3S8KVhMkqxZzKchjhGdiuvCkltv13yBjaK9y", "lkMaJ6rzgCyTpHnsJF8S0Zfbb4wBjDimk1xGQ6lKkAu8AvfB9GcKQLkjPtnglGBr")

        print("\n--- ORDER REQUEST ---")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")
        if args.price:
            print(f"Price    : {args.price}")

        response = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n✅ ORDER SUCCESS")
        print(f"Order ID       : {response.get('orderId', 'N/A')}")
        print(f"Status         : {response.get('status', 'N/A')}")
        print(f"Executed Qty   : {response.get('executedQty', 'N/A')}")
        print(f"Avg Price      : {response.get('avgPrice', 'N/A')}")

    except Exception as e:
        print("\n❌ ORDER FAILED")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
