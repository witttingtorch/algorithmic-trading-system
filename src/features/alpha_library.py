"""
Quantitative Alpha Factor Library

Collection of reusable alpha factors for systematic trading research.
"""

import numpy as np
import pandas as pd


# --------------------------------------------------
# MOMENTUM FACTORS
# --------------------------------------------------

def momentum(close, window=20):
    return close.pct_change(window)


def short_term_momentum(close):
    return close.pct_change(5)


def long_term_momentum(close):
    return close.pct_change(60)


# --------------------------------------------------
# MEAN REVERSION FACTORS
# --------------------------------------------------

def mean_reversion(close, window=20):

    mean = close.rolling(window).mean()
    std = close.rolling(window).std()

    zscore = (close - mean) / std

    return -zscore


def distance_from_mean(close, window=20):

    mean = close.rolling(window).mean()

    return (close - mean) / mean


# --------------------------------------------------
# VOLATILITY FACTORS
# --------------------------------------------------

def volatility(close, window=20):

    return close.pct_change().rolling(window).std()


def volatility_ratio(close):

    short_vol = close.pct_change().rolling(10).std()
    long_vol = close.pct_change().rolling(50).std()

    return short_vol / long_vol


# --------------------------------------------------
# TREND FACTORS
# --------------------------------------------------

def moving_average_spread(close, short=20, long=50):

    ma_short = close.rolling(short).mean()
    ma_long = close.rolling(long).mean()

    return ma_short - ma_long


def trend_strength(close):

    ma = close.rolling(50).mean()

    return close / ma


# --------------------------------------------------
# PRICE STRUCTURE FACTORS
# --------------------------------------------------

def price_acceleration(close):

    return close.pct_change().diff()


def price_range(high, low):

    return high - low


def close_position(high, low, close):

    return (close - low) / (high - low)


# --------------------------------------------------
# VOLUME FACTORS
# --------------------------------------------------

def volume_momentum(volume):

    return volume.pct_change(10)


def volume_spike(volume):

    mean = volume.rolling(20).mean()

    return volume / mean


# --------------------------------------------------
# COMBINED FACTORS
# --------------------------------------------------

def volatility_adjusted_momentum(close):

    momentum = close.pct_change(20)
    vol = close.pct_change().rolling(20).std()

    return momentum / vol


def risk_adjusted_return(close):

    returns = close.pct_change()

    vol = returns.rolling(20).std()

    return returns / vol