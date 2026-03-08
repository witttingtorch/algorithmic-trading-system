"""
Download market data from AlphaVantage and store it locally.
"""

import os
import requests
import pandas as pd
from dotenv import load_dotenv


# Load API key from .env
load_dotenv()

API_KEY = os.getenv("ALPHAVANTAGE_API_KEY")


def download_daily(symbol="AAPL"):
    """
    Download daily stock prices from AlphaVantage
    """

    url = "https://www.alphavantage.co/query"

    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": API_KEY,
        "outputsize": "full"
    }

    response = requests.get(url, params=params)

    data = response.json()

    if "Time Series (Daily)" not in data:
        raise Exception("API Error: ", data)

    prices = pd.DataFrame.from_dict(
        data["Time Series (Daily)"],
        orient="index"
    )

    prices = prices.astype(float)

    prices.columns = ["open", "high", "low", "close", "volume"]

    prices.index = pd.to_datetime(prices.index)

    prices = prices.sort_index()

    return prices


def save_data(df, symbol):

    path = f"data/raw/{symbol}_daily.csv"

    df.to_csv(path)

    print(f"Saved data to {path}")


def main():

    symbol = "AAPL"

    print(f"Downloading {symbol} data...")

    df = download_daily(symbol)

    save_data(df, symbol)

    print("Download complete.")


if __name__ == "__main__":
    main()