"""
Risk management module for the trading system.
"""

class RiskManager:

    def __init__(
        self,
        max_position_size=0.1,
        max_drawdown=0.2,
        max_open_positions=5
    ):
        """
        Parameters
        ----------
        max_position_size : float
            Maximum percentage of capital allowed per position
        max_drawdown : float
            Maximum portfolio drawdown allowed
        max_open_positions : int
            Maximum number of open trades
        """

        self.max_position_size = max_position_size
        self.max_drawdown = max_drawdown
        self.max_open_positions = max_open_positions


    def check_position_size(self, position_value, portfolio_value):
        """
        Ensure position size does not exceed risk limits.
        """

        if position_value / portfolio_value > self.max_position_size:
            return False

        return True


    def check_drawdown(self, current_equity, peak_equity):
        """
        Check if drawdown exceeds allowed limit.
        """

        drawdown = (peak_equity - current_equity) / peak_equity

        if drawdown > self.max_drawdown:
            return False

        return True


    def check_open_positions(self, current_positions):
        """
        Limit number of simultaneous trades.
        """

        if current_positions >= self.max_open_positions:
            return False

        return True


    def approve_trade(
        self,
        position_value,
        portfolio_value,
        current_positions,
        current_equity,
        peak_equity
    ):
        """
        Determine if a trade should be allowed.
        """

        if not self.check_position_size(position_value, portfolio_value):
            print("Trade rejected: position size too large")
            return False

        if not self.check_drawdown(current_equity, peak_equity):
            print("Trade rejected: drawdown limit exceeded")
            return False

        if not self.check_open_positions(current_positions):
            print("Trade rejected: too many open positions")
            return False

        return True