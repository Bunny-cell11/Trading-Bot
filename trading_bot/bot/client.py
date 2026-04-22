import random
import time

class BinanceClient:
    def __init__(self, api_key=None, api_secret=None):
        # Mock mode: no real API calls
        pass

    def place_order(self, **kwargs):
        time.sleep(1)  # simulate delay

        return {
            "orderId": random.randint(100000, 999999),
            "symbol": kwargs.get("symbol"),
            "status": "FILLED" if kwargs.get("type") == "MARKET" else "NEW",
            "executedQty": kwargs.get("quantity"),
            "avgPrice": kwargs.get("price", "Market Price"),
        }