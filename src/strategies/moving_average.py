"""
Moving Average Crossover Strategy
"""

import pandas as pd

from src.strategies.base_strategy import BaseStrategy


class MovingAverageStrategy(BaseStrategy):

    def __init__(
        self,
        short_window=20,
        long_window=50,
        leverage=1.0
    ):

        super().__init__(
            name="Moving Average Strategy",
            long_threshold=0.0,
            short_threshold=0.0,
            leverage=leverage
        )

        self.short_window = short_window
        self.long_window = long_window


    # ---------------------------------------------
    # ALPHA MODEL
    # ---------------------------------------------

    def compute_alpha(self, data: pd.DataFrame):

        close = data["close"]

        short_ma = close.rolling(self.short_window).mean()

        long_ma = close.rolling(self.long_window).mean()

        alpha = short_ma - long_ma

        return alpha


    # ---------------------------------------------
    # SIGNAL GENERATION
    # ---------------------------------------------

    def generate_signals(self, weights: pd.Series):

        signals = pd.Series(0, index=weights.index)

        signals[weights > 0] = 1
        signals[weights < 0] = -1

        return signals