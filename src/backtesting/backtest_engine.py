"""
Backtesting engine for evaluating trading strategies.

Supports:
- single asset strategies
- multi asset portfolio strategies
- transaction costs
"""

import pandas as pd
import numpy as np


class BacktestEngine:

    def __init__(
        self,
        data,
        strategy,
        initial_capital=100000,
        transaction_cost=0.0005
    ):

        self.data = data.copy()
        self.strategy = strategy
        self.initial_capital = initial_capital
        self.transaction_cost = transaction_cost

        self.results = None


    # ------------------------------------------------
    # RUN BACKTEST
    # ------------------------------------------------

    def run(self):

        signals = self.strategy.generate_signals(self.data)

        self.data["signal"] = signals

        # Market returns
        self.data["returns"] = self.data["close"].pct_change()

        # Strategy returns
        self.data["strategy_returns"] = (
            self.data["signal"].shift(1) * self.data["returns"]
        )

        # Transaction costs
        trades = self.data["signal"].diff().abs()

        costs = trades * self.transaction_cost

        self.data["strategy_returns"] = (
            self.data["strategy_returns"] - costs
        )

        # Equity curve
        self.data["equity_curve"] = (
            (1 + self.data["strategy_returns"]).cumprod()
            * self.initial_capital
        )

        self.results = self.performance_metrics()

        return self.results


    # ------------------------------------------------
    # PERFORMANCE METRICS
    # ------------------------------------------------

    def performance_metrics(self):

        returns = self.data["strategy_returns"].dropna()

        equity = self.data["equity_curve"]

        total_return = equity.iloc[-1] / self.initial_capital - 1

        sharpe_ratio = np.sqrt(252) * returns.mean() / returns.std()

        drawdown = self.calculate_drawdown(equity)

        volatility = returns.std() * np.sqrt(252)

        win_rate = (returns > 0).sum() / len(returns)

        return {
            "Total Return": round(total_return, 4),
            "Sharpe Ratio": round(sharpe_ratio, 4),
            "Max Drawdown": round(drawdown, 4),
            "Annual Volatility": round(volatility, 4),
            "Win Rate": round(win_rate, 4)
        }


    # ------------------------------------------------
    # DRAWDOWN
    # ------------------------------------------------

    def calculate_drawdown(self, equity):

        peak = equity.cummax()

        drawdown = (equity - peak) / peak

        return drawdown.min()


    # ------------------------------------------------
    # RETURN FULL BACKTEST DATA
    # ------------------------------------------------

    def get_results(self):

        return self.data