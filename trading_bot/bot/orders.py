import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        params = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        # ✅ LIMIT ORDER
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        # ✅ STOP MARKET (BONUS)
        elif order_type == "STOP_MARKET":
            params["stopPrice"] = price

        logging.info(f"Request: {params}")

        response = client.place_order(**params)

        logging.info(f"Response: {response}")

        return response

    except Exception as e:
        logging.error(f"Error placing order: {str(e)}")
        raise
