"""
Data cleaning utilities for market data.
"""

import pandas as pd


class DataCleaner:

    def __init__(self, df):
        self.df = df.copy()

    def standardize_columns(self):
        """
        Ensure column names follow the system standard.
        """

        self.df.columns = [c.lower().strip() for c in self.df.columns]

        return self.df

    def convert_types(self):
        """
        Convert columns to numeric values where appropriate.
        """

        numeric_cols = ["open", "high", "low", "close", "volume"]

        for col in numeric_cols:
            if col in self.df.columns:
                self.df[col] = pd.to_numeric(self.df[col], errors="coerce")

        return self.df

    def remove_duplicates(self):
        """
        Remove duplicate timestamps.
        """

        self.df = self.df[~self.df.index.duplicated(keep="first")]

        return self.df

    def fill_missing(self):
        """
        Handle missing values.
        """

        self.df = self.df.fillna(method="ffill")

        return self.df

    def sort_index(self):
        """
        Ensure time series is sorted.
        """

        self.df = self.df.sort_index()

        return self.df

    def clean(self):
        """
        Full cleaning pipeline.
        """

        self.standardize_columns()
        self.convert_types()
        self.remove_duplicates()
        self.fill_missing()
        self.sort_index()

        return self.df