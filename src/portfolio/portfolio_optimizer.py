import numpy as np
import pandas as pd


class PortfolioOptimizer:

    def mean_variance(self, returns):

        cov = returns.cov()

        inv_cov = np.linalg.inv(cov)

        weights = inv_cov @ returns.mean()

        weights = weights / weights.sum()

        return weights


    def risk_parity(self, returns):

        vol = returns.std()

        weights = 1 / vol

        weights = weights / weights.sum()

        return weights