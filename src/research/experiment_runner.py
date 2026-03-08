"""
Experiment Runner

Runs multiple strategies and compares their performance.
"""

import pandas as pd

from src.data.data_loader import DataLoader
from src.backtesting.backtest_engine import BacktestEngine

from src.strategies.moving_average import MovingAverageStrategy
from src.strategies.momentum_strategy import MomentumStrategy
from src.strategies.mean_reversion import MeanReversionStrategy


class ExperimentRunner:

    def __init__(self, symbols, initial_capital=100000):

        self.symbols = symbols
        self.initial_capital = initial_capital
        self.loader = DataLoader()

        self.results = []


    # ------------------------------------------------
    # LOAD DATA
    # ------------------------------------------------

    def load_data(self):

        data = {}

        for symbol in self.symbols:

            df = self.loader.load_and_clean(symbol)

            data[symbol] = df

        return data


    # ------------------------------------------------
    # RUN SINGLE STRATEGY
    # ------------------------------------------------

    def run_strategy(self, symbol, strategy):

        data = self.loader.load_and_clean(symbol)

        engine = BacktestEngine(
            data=data,
            strategy=strategy,
            initial_capital=self.initial_capital
        )

        metrics = engine.run()

        metrics["Strategy"] = strategy.name
        metrics["Symbol"] = symbol

        self.results.append(metrics)


    # ------------------------------------------------
    # RUN ALL EXPERIMENTS
    # ------------------------------------------------

    def run(self):

        strategies = [
            MovingAverageStrategy(),
            MomentumStrategy(),
            MeanReversionStrategy()
        ]

        for symbol in self.symbols:

            for strategy in strategies:

                self.run_strategy(symbol, strategy)

        return self.compile_results()


    # ------------------------------------------------
    # COMPILE RESULTS
    # ------------------------------------------------

    def compile_results(self):

        df = pd.DataFrame(self.results)

        df = df.sort_values(by="Sharpe Ratio", ascending=False)

        return df