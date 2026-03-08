"""
Stop-loss and take-profit management.
"""


class StopLossManager:

    def __init__(self, stop_loss_pct=0.02, take_profit_pct=0.05):
        """
        Parameters
        ----------
        stop_loss_pct : float
            Maximum loss allowed per trade (e.g. 2%)
        take_profit_pct : float
            Profit target (e.g. 5%)
        """

        self.stop_loss_pct = stop_loss_pct
        self.take_profit_pct = take_profit_pct


    def check_stop_loss(self, entry_price, current_price):
        """
        Check if stop loss level is reached.
        """

        loss = (entry_price - current_price) / entry_price

        if loss >= self.stop_loss_pct:
            return True

        return False


    def check_take_profit(self, entry_price, current_price):
        """
        Check if take-profit level is reached.
        """

        profit = (current_price - entry_price) / entry_price

        if profit >= self.take_profit_pct:
            return True

        return False


    def trailing_stop(self, entry_price, current_price, peak_price, trailing_pct=0.03):
        """
        Trailing stop-loss logic.
        """

        drawdown = (peak_price - current_price) / peak_price

        if drawdown >= trailing_pct:
            return True

        return False