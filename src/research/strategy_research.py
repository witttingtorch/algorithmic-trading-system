"""
Strategy research module.

Runs parameter sweeps and ranks strategy configurations.
"""

import itertools
import pandas as pd

from src.backtesting.backtest_engine import BacktestEngine
from src.data.data_loader import DataLoader


class StrategyResearch:

    def __init__(self, symbol, strategy_class, param_grid, initial_capital=100000):

        self.symbol = symbol
        self.strategy_class = strategy_class
        self.param_grid = param_grid
        self.initial_capital = initial_capital

        self.loader = DataLoader()
        self.results = []


    # ------------------------------------------------
    # PARAMETER COMBINATIONS
    # ------------------------------------------------

    def generate_param_sets(self):

        keys = self.param_grid.keys()

        values = self.param_grid.values()

        for combo in itertools.product(*values):

            yield dict(zip(keys, combo))


    # ------------------------------------------------
    # RUN SINGLE EXPERIMENT
    # ------------------------------------------------

    def run_single(self, params):

        data = self.loader.load_and_clean(self.symbol)

        strategy = self.strategy_class(**params)

        engine = BacktestEngine(
            data=data,
            strategy=strategy,
            initial_capital=self.initial_capital
        )

        metrics = engine.run()

        metrics.update(params)

        self.results.append(metrics)


    # ------------------------------------------------
    # RUN FULL GRID SEARCH
    # ------------------------------------------------

    def run(self):

        for params in self.generate_param_sets():

            self.run_single(params)

        return self.compile_results()


    # ------------------------------------------------
    # COMPILE RESULTS
    # ------------------------------------------------

    def compile_results(self):

        df = pd.DataFrame(self.results)

        df = df.sort_values(by="Sharpe Ratio", ascending=False)

        return df