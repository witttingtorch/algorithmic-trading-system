"""
Client for retrieving market data from Alpha Vantage API.
"""

import os
import requests
import pandas as pd
from dotenv import load_dotenv


class AlphaVantageClient:

    def __init__(self):

        load_dotenv()

        self.api_key = os.getenv("ALPHAVANTAGE_API_KEY")

        if not self.api_key:
            raise ValueError("ALPHAVANTAGE_API_KEY not found in environment variables")

        self.base_url = "https://www.alphavantage.co/query"

    def get_daily(self, symbol="AAPL", outputsize="compact"):
        """
        Download daily OHLCV price data.
        """

        params = {
            "function": "TIME_SERIES_DAILY",
            "symbol": symbol,
            "apikey": self.api_key,
            "outputsize": outputsize
        }

        response = requests.get(self.base_url, params=params)

        data = response.json()

        if "Time Series (Daily)" not in data:
            raise Exception(f"AlphaVantage API error: {data}")

        df = pd.DataFrame.from_dict(
            data["Time Series (Daily)"],
            orient="index"
        )

        df = df.astype(float)

        df.columns = ["open", "high", "low", "close", "volume"]

        df.index = pd.to_datetime(df.index)

        df = df.sort_index()

        return df

    def get_intraday(self, symbol="AAPL", interval="5min"):
        """
        Download intraday OHLCV data.
        """

        params = {
            "function": "TIME_SERIES_INTRADAY",
            "symbol": symbol,
            "interval": interval,
            "apikey": self.api_key,
            "outputsize": "compact"
        }

        response = requests.get(self.base_url, params=params)

        data = response.json()

        key = f"Time Series ({interval})"

        if key not in data:
            raise Exception(f"AlphaVantage API error: {data}")

        df = pd.DataFrame.from_dict(
            data[key],
            orient="index"
        )

        df = df.astype(float)

        df.columns = ["open", "high", "low", "close", "volume"]

        df.index = pd.to_datetime(df.index)

        df = df.sort_index()

        return df