"""
Run a backtest for a trading strategy.
"""

import pandas as pd

from src.strategies.moving_average import MovingAverageStrategy
from src.backtesting.backtest_engine import BacktestEngine


def load_data(symbol="AAPL"):
    """
    Load historical price data from local storage
    """

    path = f"data/raw/{symbol}_daily.csv"

    df = pd.read_csv(path, index_col=0, parse_dates=True)

    return df


def main():

    symbol = "AAPL"

    print("Loading data...")

    data = load_data(symbol)

    print("Initializing strategy...")

    strategy = MovingAverageStrategy(
        short_window=20,
        long_window=50
    )

    print("Running backtest...")

    engine = BacktestEngine(data, strategy)

    results = engine.run()

    print("\nBacktest Results")

    for k, v in results.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()