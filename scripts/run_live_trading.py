"""
Run live trading using the algorithmic trading system.
"""

import time
import pandas as pd

from src.data.alphavantage_client import AlphaVantageClient
from src.strategies.moving_average import MovingAverageStrategy
from src.execution.trade_executor import TradeExecutor


SYMBOL = "AAPL"
SLEEP_TIME = 60 * 5   # run every 5 minutes


def main():

    print("Starting live trading system...")

    # Initialize components
    data_client = AlphaVantageClient()
    strategy = MovingAverageStrategy(short_window=20, long_window=50)
    executor = TradeExecutor()

    while True:

        try:

            print("Fetching latest market data...")

            df = data_client.get_daily(SYMBOL)

            signal = strategy.generate_signal(df)

            print("Signal:", signal)

            if signal == 1:
                executor.buy(SYMBOL)

            elif signal == -1:
                executor.sell(SYMBOL)

            else:
                print("No trade signal")

            print("Waiting for next cycle...\n")

            time.sleep(SLEEP_TIME)

        except Exception as e:

            print("Error occurred:", e)

            time.sleep(60)


if __name__ == "__main__":
    main()