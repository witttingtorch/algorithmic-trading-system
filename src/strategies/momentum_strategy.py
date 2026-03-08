"""
Momentum Strategy

Uses past returns to generate momentum alpha.
"""

import pandas as pd

from src.strategies.base_strategy import BaseStrategy


class MomentumStrategy(BaseStrategy):

    def __init__(
        self,
        lookback=20,
        leverage=1.0
    ):

        super().__init__(
            name="Momentum Strategy",
            long_threshold=0.0,
            short_threshold=0.0,
            leverage=leverage
        )

        self.lookback = lookback


    # ---------------------------------------------
    # ALPHA MODEL
    # ---------------------------------------------

    def compute_alpha(self, data: pd.DataFrame):

        close = data["close"]

        momentum = close.pct_change(self.lookback)

        alpha = momentum

        return alpha


    # ---------------------------------------------
    # SIGNAL GENERATION
    # ---------------------------------------------

    def generate_signals(self, weights: pd.Series):

        signals = pd.Series(0, index=weights.index)

        signals[weights > 0] = 1
        signals[weights < 0] = -1

        return signals