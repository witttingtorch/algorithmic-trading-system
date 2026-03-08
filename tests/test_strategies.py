"""
Unit tests for trading strategies.
"""

import pandas as pd
import numpy as np

from src.strategies.moving_average import MovingAverageStrategy
from src.strategies.mean_reversion import MeanReversionStrategy
from src.strategies.momentum_strategy import MomentumStrategy


def create_sample_data():
    """
    Create synthetic price data for testing.
    """

    dates = pd.date_range(start="2022-01-01", periods=200)

    prices = np.cumsum(np.random.normal(0, 1, 200)) + 100

    df = pd.DataFrame({
        "close": prices
    }, index=dates)

    return df


def test_moving_average_strategy():

    data = create_sample_data()

    strategy = MovingAverageStrategy(
        short_window=5,
        long_window=20
    )

    results = strategy.run(data)

    signals = results["signals"]

    assert isinstance(signals, pd.Series)


def test_mean_reversion_strategy():

    data = create_sample_data()

    strategy = MeanReversionStrategy()

    results = strategy.run(data)

    signals = results["signals"]

    assert isinstance(signals, pd.Series)


def test_momentum_strategy():

    data = create_sample_data()

    strategy = MomentumStrategy()

    results = strategy.run(data)

    signals = results["signals"]

    assert isinstance(signals, pd.Series)