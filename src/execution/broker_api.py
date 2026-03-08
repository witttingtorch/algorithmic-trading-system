"""
Broker API interface for executing trades.
"""

class BrokerAPI:
    """
    Base broker API class.
    Defines standard methods for trading.
    """

    def __init__(self):
        pass


    def connect(self):
        """
        Connect to broker API
        """
        print("Connecting to broker...")


    def get_account_balance(self):
        """
        Retrieve account balance
        """
        raise NotImplementedError


    def get_position(self, symbol):
        """
        Get current position for a symbol
        """
        raise NotImplementedError


    def place_order(self, symbol, quantity, side, order_type="market"):
        """
        Execute a trade
        """

        order = {
            "symbol": symbol,
            "quantity": quantity,
            "side": side,
            "type": order_type
        }

        print("Placing order:", order)

        return order


    def cancel_order(self, order_id):
        """
        Cancel an open order
        """
        print(f"Cancelling order {order_id}")


    def close_position(self, symbol):
        """
        Close an open position
        """
        print(f"Closing position for {symbol}")