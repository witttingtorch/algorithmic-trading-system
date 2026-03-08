"""
Generate trading signals based on engineered features.
"""

import pandas as pd


class SignalGenerator:

    def __init__(self, df):
        self.df = df.copy()


    def moving_average_signal(self, short="ma_20", long="ma_50"):
        """
        Generate signals using moving average crossover.
        """

        self.df["signal"] = 0

        self.df.loc[self.df[short] > self.df[long], "signal"] = 1
        self.df.loc[self.df[short] < self.df[long], "signal"] = -1

        return self.df


    def rsi_signal(self, rsi_column="rsi"):
        """
        RSI strategy:
        Buy when RSI < 30
        Sell when RSI > 70
        """

        self.df["signal"] = 0

        self.df.loc[self.df[rsi_column] < 30, "signal"] = 1
        self.df.loc[self.df[rsi_column] > 70, "signal"] = -1

        return self.df


    def bollinger_signal(self):
        """
        Bollinger Band strategy.
        """

        self.df["signal"] = 0

        self.df.loc[self.df["close"] < self.df["bb_lower"], "signal"] = 1
        self.df.loc[self.df["close"] > self.df["bb_upper"], "signal"] = -1

        return self.df