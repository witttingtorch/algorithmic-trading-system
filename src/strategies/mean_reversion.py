"""
Mean Reversion Strategy

Uses z-score of price relative to rolling mean.
"""

import pandas as pd
import numpy as np

from src.strategies.base_strategy import BaseStrategy


class MeanReversionStrategy(BaseStrategy):

    def __init__(
        self,
        window=20,
        entry_threshold=1.5,
        exit_threshold=0.5,
        leverage=1.0
    ):

        super().__init__(
            name="Mean Reversion Strategy",
            long_threshold=0.0,
            short_threshold=0.0,
            leverage=leverage
        )

        self.window = window
        self.entry_threshold = entry_threshold
        self.exit_threshold = exit_threshold


    # ------------------------------------------------
    # ALPHA MODEL
    # ------------------------------------------------

    def compute_alpha(self, data: pd.DataFrame):

        price = data["close"]

        rolling_mean = price.rolling(self.window).mean()
        rolling_std = price.rolling(self.window).std()

        z_score = (price - rolling_mean) / rolling_std

        # Mean reversion alpha
        alpha = -z_score

        return alpha


    # ------------------------------------------------
    # SIGNAL GENERATION
    # ------------------------------------------------

    def generate_signals(self, weights: pd.Series):

        signals = pd.Series(0, index=weights.index)

        signals[weights > self.entry_threshold] = 1
        signals[weights < -self.entry_threshold] = -1

        return signals