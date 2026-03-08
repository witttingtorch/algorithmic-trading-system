"""
Client for retrieving market data from Yahoo Finance.
"""

import pandas as pd
import yfinance as yf


class YahooFinanceClient:

    def __init__(self):
        pass

    def get_daily(self, symbol="AAPL", start="2015-01-01", end=None):
        """
        Download daily OHLCV price data from Yahoo Finance.
        """

        df = yf.download(
            symbol,
            start=start,
            end=end,
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        if df.empty:
            raise ValueError(f"No data returned for {symbol}")

        df.columns = [c.lower() for c in df.columns]

        df = df.rename(
            columns={
                "adj close": "close"
            }
        )

        return df[["open", "high", "low", "close", "volume"]]