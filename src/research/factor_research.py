"""
Factor research utilities.

Evaluates predictive power of alpha factors.
"""

import pandas as pd
import numpy as np


class FactorResearch:

    def __init__(self, prices: pd.DataFrame):

        self.prices = prices
        self.returns = prices.pct_change()

    # ------------------------------------------------
    # FORWARD RETURNS
    # ------------------------------------------------

    def forward_returns(self, horizon=5):

        """
        Compute future returns.
        """

        fwd_returns = self.prices.pct_change(horizon).shift(-horizon)

        return fwd_returns


    # ------------------------------------------------
    # INFORMATION COEFFICIENT
    # ------------------------------------------------

    def information_coefficient(self, factor, horizon=5):

        """
        Calculate IC between factor and future returns.
        """

        future_returns = self.forward_returns(horizon)

        ic_series = factor.corrwith(future_returns, axis=1)

        return ic_series


    # ------------------------------------------------
    # FACTOR PERFORMANCE
    # ------------------------------------------------

    def evaluate_factor(self, factor, horizon=5):

        ic = self.information_coefficient(factor, horizon)

        results = {
            "Mean IC": ic.mean(),
            "IC Std": ic.std(),
            "IC Sharpe": ic.mean() / ic.std()
        }

        return results


    # ------------------------------------------------
    # FACTOR RANKING
    # ------------------------------------------------

    def rank_factors(self, factors: dict, horizon=5):

        """
        Compare multiple factors.
        """

        results = []

        for name, factor in factors.items():

            metrics = self.evaluate_factor(factor, horizon)

            metrics["Factor"] = name

            results.append(metrics)

        df = pd.DataFrame(results)

        df = df.sort_values(by="IC Sharpe", ascending=False)

        return df