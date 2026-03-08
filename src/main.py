"""
Main entry point for the algorithmic trading system.
"""

from src.utils.config_loader import ConfigLoader
from src.utils.logger import setup_logger

from src.data.data_loader import DataLoader

from src.strategies.moving_average import MovingAverageStrategy

from src.backtesting.backtest_engine import BacktestEngine


def main():

    # -------------------------------------
    # Initialize Logger
    # -------------------------------------

    logger = setup_logger(__name__)

    logger.info("Starting trading system")


    # -------------------------------------
    # Load configuration
    # -------------------------------------

    config = ConfigLoader()

    settings = config.get_config()

    symbol = settings["data"]["symbol"]

    logger.info(f"Loading data for {symbol}")


    # -------------------------------------
    # Load market data
    # -------------------------------------

    loader = DataLoader()

    data = loader.load_and_clean(symbol)


    # -------------------------------------
    # Initialize strategy
    # -------------------------------------

    strategy = MovingAverageStrategy(
        short_window=20,
        long_window=50
    )

    logger.info(f"Running strategy: {strategy.name}")


    # -------------------------------------
    # Run backtest
    # -------------------------------------

    engine = BacktestEngine(data, strategy)

    results = engine.run()


    # -------------------------------------
    # Display results
    # -------------------------------------

    logger.info("Backtest completed")

    print("\nBacktest Results")

    for key, value in results.items():

        print(f"{key}: {value}")


if __name__ == "__main__":

    main()