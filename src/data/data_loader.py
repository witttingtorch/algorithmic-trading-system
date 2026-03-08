"""
Data loading utilities for the algorithmic trading system.

Supports:
- Single asset loading
- Multi-asset loading
- Portfolio price matrix construction
"""

import os
import pandas as pd

from src.data.data_cleaner import DataCleaner


class DataLoader:

    def __init__(self, data_dir="data/raw"):
        self.data_dir = data_dir


    # ------------------------------------------------
    # LOAD SINGLE CSV
    # ------------------------------------------------

    def load_csv(self, symbol):
        """
        Load CSV data for a given symbol.
        """

        file_path = os.path.join(self.data_dir, f"{symbol}_daily.csv")

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Data file not found: {file_path}")

        df = pd.read_csv(file_path, index_col=0, parse_dates=True)

        return df


    # ------------------------------------------------
    # LOAD + CLEAN DATA
    # ------------------------------------------------

    def load_and_clean(self, symbol):
        """
        Load data and run the cleaning pipeline.
        """

        df = self.load_csv(symbol)

        cleaner = DataCleaner(df)

        clean_df = cleaner.clean()

        return clean_df


    # ------------------------------------------------
    # LOAD MULTIPLE ASSETS
    # ------------------------------------------------

    def load_multiple(self, symbols):
        """
        Load multiple assets into a dictionary.

        Returns
        -------
        dict
            {symbol: DataFrame}
        """

        data = {}

        for symbol in symbols:
            data[symbol] = self.load_and_clean(symbol)

        return data


    # ------------------------------------------------
    # BUILD PRICE MATRIX
    # ------------------------------------------------

    def load_price_matrix(self, symbols, column="close"):
        """
        Load multiple assets and return a price matrix.

        Returns
        -------
        pd.DataFrame

        Example:

        date        AAPL   MSFT   TSLA
        2023-01-01  180    250    200
        2023-01-02  182    251    198
        """

        prices = {}

        for symbol in symbols:

            df = self.load_and_clean(symbol)

            prices[symbol] = df[column]

        price_matrix = pd.DataFrame(prices)

        return price_matrix


    # ------------------------------------------------
    # LOAD RETURNS MATRIX
    # ------------------------------------------------

    def load_returns_matrix(self, symbols):
        """
        Build returns matrix for portfolio strategies.
        """

        prices = self.load_price_matrix(symbols)

        returns = prices.pct_change()

        return returns


    # ------------------------------------------------
    # DATE FILTERING
    # ------------------------------------------------

    def filter_dates(self, df, start=None, end=None):
        """
        Filter dataset by date range.
        """

        if start:
            df = df[df.index >= start]

        if end:
            df = df[df.index <= end]

        return df