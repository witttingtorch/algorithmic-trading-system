"""
Trade executor that converts trading signals into orders.
"""

from src.execution.order_manager import OrderManager
from src.execution.broker_api import BrokerAPI


class TradeExecutor:

    def __init__(self, broker=None):

        # Use provided broker or default broker
        self.broker = broker if broker else BrokerAPI()

        # Order management system
        self.order_manager = OrderManager()

    def buy(self, symbol, quantity=1):
        """
        Execute a buy order
        """

        order = self.order_manager.create_order(
            symbol=symbol,
            quantity=quantity,
            side="buy"
        )

        response = self.order_manager.submit_order(
            self.broker,
            order
        )

        return response

    def sell(self, symbol, quantity=1):
        """
        Execute a sell order
        """

        order = self.order_manager.create_order(
            symbol=symbol,
            quantity=quantity,
            side="sell"
        )

        response = self.order_manager.submit_order(
            self.broker,
            order
        )

        return response

    def execute_signal(self, symbol, signal, quantity=1):
        """
        Execute trade based on strategy signal
        """

        if signal == 1:
            return self.buy(symbol, quantity)

        elif signal == -1:
            return self.sell(symbol, quantity)

        else:
            print("No trade signal")
            return None