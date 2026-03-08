"""
Technical indicators used for feature engineering and strategies.
"""

import pandas as pd
import numpy as np


def moving_average(series, window):
    """
    Simple Moving Average (SMA)
    """
    return series.rolling(window=window).mean()


def exponential_moving_average(series, window):
    """
    Exponential Moving Average (EMA)
    """
    return series.ewm(span=window, adjust=False).mean()


def rsi(series, window=14):
    """
    Relative Strength Index (RSI)
    """

    delta = series.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return rsi


def bollinger_bands(series, window=20, num_std=2):
    """
    Bollinger Bands
    """

    ma = series.rolling(window).mean()

    std = series.rolling(window).std()

    upper_band = ma + num_std * std
    lower_band = ma - num_std * std

    return upper_band, lower_band


def macd(series, fast=12, slow=26, signal=9):
    """
    Moving Average Convergence Divergence
    """

    ema_fast = exponential_moving_average(series, fast)
    ema_slow = exponential_moving_average(series, slow)

    macd_line = ema_fast - ema_slow

    signal_line = macd_line.ewm(span=signal, adjust=False).mean()

    histogram = macd_line - signal_line

    return macd_line, signal_line, histogram


def atr(high, low, close, window=14):
    """
    Average True Range (ATR)
    """

    high_low = high - low
    high_close = (high - close.shift()).abs()
    low_close = (low - close.shift()).abs()

    true_range = pd.concat(
        [high_low, high_close, low_close],
        axis=1
    ).max(axis=1)

    atr = true_range.rolling(window).mean()

    return atr