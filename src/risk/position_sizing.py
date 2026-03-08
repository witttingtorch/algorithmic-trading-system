"""
Position sizing methods for risk management.
"""

import numpy as np


class PositionSizer:

    def __init__(self, capital):
        """
        Parameters
        ----------
        capital : float
            Total trading capital
        """

        self.capital = capital


    def fixed_size(self, quantity=1):
        """
        Fixed number of shares/contracts.
        """

        return quantity


    def percent_of_capital(self, price, percent=0.02):
        """
        Allocate a percentage of capital to a trade.
        Example: 2% rule.
        """

        position_value = self.capital * percent

        quantity = position_value / price

        return int(quantity)


    def volatility_position_size(self, price, volatility, risk_per_trade=0.01):
        """
        Position size based on volatility.
        """

        dollar_risk = self.capital * risk_per_trade

        if volatility == 0:
            return 0

        position_value = dollar_risk / volatility

        quantity = position_value / price

        return int(quantity)


    def update_capital(self, new_capital):
        """
        Update portfolio capital after trades.
        """

        self.capital = new_capital