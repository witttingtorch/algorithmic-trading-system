"""
Unit tests for the backtesting engine.
"""

import pandas as pd
import numpy as np

from src.backtesting.backtest_engine import BacktestEngine
from src.strategies.moving_average import MovingAverageStrategy


def create_sample_data():
    """
    Generate synthetic price data for testing.
    """

    dates = pd.date_range(start="2022-01-01", periods=200)

    prices = np.cumsum(np.random.normal(0, 1, 200)) + 100

    df = pd.DataFrame({
        "close": prices
    }, index=dates)

    return df


def test_backtest_runs():

    data = create_sample_data()

    strategy = MovingAverageStrategy(
        short_window=5,
        long_window=20
    )

    engine = BacktestEngine(data, strategy)

    results = engine.run()

    assert isinstance(results, dict)


def test_backtest_metrics_exist():

    data = create_sample_data()

    strategy = MovingAverageStrategy(
        short_window=5,
        long_window=20
    )

    engine = BacktestEngine(data, strategy)

    results = engine.run()

    assert "Total Return" in results
    assert "Sharpe Ratio" in results
    assert "Max Drawdown" in results