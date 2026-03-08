"""
Performance metrics used to evaluate trading strategies.
"""

import numpy as np
import pandas as pd


def total_return(equity_curve):
    """
    Calculate total return of the strategy
    """

    return equity_curve.iloc[-1] / equity_curve.iloc[0] - 1


def annualized_return(returns, periods_per_year=252):
    """
    Annualized return based on daily returns
    """

    compounded = (1 + returns).prod()

    n_periods = len(returns)

    return compounded ** (periods_per_year / n_periods) - 1


def sharpe_ratio(returns, risk_free_rate=0, periods_per_year=252):
    """
    Calculate Sharpe ratio
    """

    excess_returns = returns - risk_free_rate / periods_per_year

    return np.sqrt(periods_per_year) * excess_returns.mean() / excess_returns.std()


def volatility(returns, periods_per_year=252):
    """
    Annualized volatility
    """

    return returns.std() * np.sqrt(periods_per_year)


def max_drawdown(equity_curve):
    """
    Calculate maximum drawdown
    """

    cumulative_max = equity_curve.cummax()

    drawdown = (equity_curve - cumulative_max) / cumulative_max

    return drawdown.min()


def win_rate(strategy_returns):
    """
    Percentage of profitable trades
    """

    wins = (strategy_returns > 0).sum()

    total = strategy_returns.count()

    return wins / total


def performance_summary(returns, equity_curve):
    """
    Return all metrics together
    """

    return {
        "Total Return": round(total_return(equity_curve), 3),
        "Annualized Return": round(annualized_return(returns), 3),
        "Sharpe Ratio": round(sharpe_ratio(returns), 3),
        "Volatility": round(volatility(returns), 3),
        "Max Drawdown": round(max_drawdown(equity_curve), 3),
        "Win Rate": round(win_rate(returns), 3),
    }