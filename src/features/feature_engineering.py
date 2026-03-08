"""
Feature engineering utilities for trading strategies.
"""

import pandas as pd
import numpy as np

from src.features.technical_indicators import (
    moving_average,
    rsi,
    bollinger_bands
)


class FeatureEngineer:

    def __init__(self, df):

        self.df = df.copy()

    def add_returns(self):
        """
        Calculate daily returns.
        """

        self.df["returns"] = self.df["close"].pct_change()

        return self.df

    def add_log_returns(self):
        """
        Calculate log returns.
        """

        self.df["log_returns"] = np.log(self.df["close"] / self.df["close"].shift(1))

        return self.df

    def add_volatility(self, window=20):
        """
        Rolling volatility.
        """

        self.df["volatility"] = self.df["returns"].rolling(window).std()

        return self.df

    def add_moving_averages(self):
        """
        Add moving averages.
        """

        self.df["ma_20"] = moving_average(self.df["close"], 20)
        self.df["ma_50"] = moving_average(self.df["close"], 50)

        return self.df

    def add_rsi(self):
        """
        Add RSI indicator.
        """

        self.df["rsi"] = rsi(self.df["close"])

        return self.df

    def add_bollinger_bands(self):
        """
        Add Bollinger Bands.
        """

        upper, lower = bollinger_bands(self.df["close"])

        self.df["bb_upper"] = upper
        self.df["bb_lower"] = lower

        return self.df

    def build_features(self):
        """
        Full feature engineering pipeline.
        """

        self.add_returns()
        self.add_log_returns()
        self.add_volatility()
        self.add_moving_averages()
        self.add_rsi()
        self.add_bollinger_bands()

        return self.df