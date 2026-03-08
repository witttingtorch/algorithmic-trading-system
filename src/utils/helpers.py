"""
General helper functions used across the trading system.
"""

import pandas as pd
import numpy as np


def calculate_returns(series):
    """
    Calculate percentage returns.
    """

    return series.pct_change()


def calculate_log_returns(series):
    """
    Calculate log returns.
    """

    return np.log(series / series.shift(1))


def annualize_return(returns, periods_per_year=252):
    """
    Convert returns to annualized return.
    """

    compounded = (1 + returns).prod()

    n_periods = len(returns)

    return compounded ** (periods_per_year / n_periods) - 1


def annualize_volatility(returns, periods_per_year=252):
    """
    Annualized volatility.
    """

    return returns.std() * np.sqrt(periods_per_year)


def calculate_drawdown(equity_curve):
    """
    Calculate drawdown series.
    """

    peak = equity_curve.cummax()

    drawdown = (equity_curve - peak) / peak

    return drawdown


def filter_date_range(df, start_date=None, end_date=None):
    """
    Filter dataframe by date range.
    """

    if start_date:
        df = df[df.index >= start_date]

    if end_date:
        df = df[df.index <= end_date]

    return df


def validate_price_data(df):
    """
    Ensure required price columns exist.
    """

    required_columns = ["open", "high", "low", "close"]

    for col in required_columns:

        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    return True