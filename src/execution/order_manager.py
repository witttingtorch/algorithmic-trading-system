"""
Order management system for the trading engine.
Tracks and manages orders sent to the broker.
"""

import uuid


class OrderManager:

    def __init__(self):

        self.orders = {}

    def create_order(self, symbol, quantity, side, order_type="market"):
        """
        Create a new order object
        """

        order_id = str(uuid.uuid4())

        order = {
            "order_id": order_id,
            "symbol": symbol,
            "quantity": quantity,
            "side": side,
            "type": order_type,
            "status": "created"
        }

        self.orders[order_id] = order

        return order

    def submit_order(self, broker, order):
        """
        Send order to broker
        """

        response = broker.place_order(
            symbol=order["symbol"],
            quantity=order["quantity"],
            side=order["side"],
            order_type=order["type"]
        )

        order["status"] = "submitted"

        return response

    def cancel_order(self, broker, order_id):
        """
        Cancel an existing order
        """

        if order_id not in self.orders:
            raise ValueError("Order not found")

        broker.cancel_order(order_id)

        self.orders[order_id]["status"] = "cancelled"

    def get_order(self, order_id):
        """
        Retrieve order details
        """

        return self.orders.get(order_id)

    def list_orders(self):
        """
        Return all tracked orders
        """

        return list(self.orders.values())