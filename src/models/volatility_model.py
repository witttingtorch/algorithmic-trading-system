"""
Volatility models for financial time series.
"""

import numpy as np
import pandas as pd

from src.models.garch_model import GARCHModel


class VolatilityModel:

    def __init__(self, returns):

        self.returns = returns.dropna()


    def historical_volatility(self, window=20):
        """
        Calculate rolling historical volatility.
        """

        vol = self.returns.rolling(window).std() * np.sqrt(252)

        return vol


    def ewma_volatility(self, lambda_=0.94):
        """
        Exponentially Weighted Moving Average volatility.
        """

        weights = np.array([(1 - lambda_) * lambda_**i for i in range(len(self.returns))])
        weights = weights[::-1]

        squared_returns = self.returns**2

        ewma_var = np.sum(weights * squared_returns)

        ewma_vol = np.sqrt(ewma_var * 252)

        return ewma_vol


    def garch_volatility(self):
        """
        Estimate volatility using GARCH(1,1).
        """

        model = GARCHModel(self.returns)

        model.fit()

        forecast = model.forecast_volatility()

        return forecast