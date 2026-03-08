"""
Walk-forward testing module.

Implements rolling train/test evaluation for trading strategies.
"""

import pandas as pd

from src.backtesting.backtest_engine import BacktestEngine


class WalkForward:

    def __init__(
        self,
        data,
        strategy_class,
        train_window=252 * 2,
        test_window=252,
        initial_capital=100000
    ):
        """
        Parameters
        ----------
        data : DataFrame
            Market data
        strategy_class : Strategy class
        train_window : int
            Training period length
        test_window : int
            Testing period length
        """

        self.data = data
        self.strategy_class = strategy_class
        self.train_window = train_window
        self.test_window = test_window
        self.initial_capital = initial_capital

        self.results = []


    # ---------------------------------------------
    # WALK FORWARD SPLITS
    # ---------------------------------------------

    def generate_splits(self):

        start = 0

        while start + self.train_window + self.test_window <= len(self.data):

            train_start = start
            train_end = start + self.train_window

            test_start = train_end
            test_end = train_end + self.test_window

            yield (
                self.data.iloc[train_start:train_end],
                self.data.iloc[test_start:test_end]
            )

            start += self.test_window


    # ---------------------------------------------
    # RUN WALK FORWARD
    # ---------------------------------------------

    def run(self):

        for train_data, test_data in self.generate_splits():

            strategy = self.strategy_class()

            engine = BacktestEngine(
                data=test_data,
                strategy=strategy,
                initial_capital=self.initial_capital
            )

            metrics = engine.run()

            metrics["Train Start"] = train_data.index[0]
            metrics["Train End"] = train_data.index[-1]

            metrics["Test Start"] = test_data.index[0]
            metrics["Test End"] = test_data.index[-1]

            self.results.append(metrics)

        return pd.DataFrame(self.results)