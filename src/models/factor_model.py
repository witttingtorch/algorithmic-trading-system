"""
Factor model implementation for portfolio risk analysis.

Supports regression-based factor exposure estimation.
"""

import pandas as pd
import numpy as np
import statsmodels.api as sm


class FactorModel:

    def __init__(self, asset_returns: pd.DataFrame, factor_returns: pd.DataFrame):
        """
        Parameters
        ----------
        asset_returns : DataFrame
            Returns of assets (columns = assets)
        factor_returns : DataFrame
            Factor returns (columns = factors)
        """

        self.asset_returns = asset_returns
        self.factor_returns = factor_returns

        self.betas = None
        self.residuals = None


    # ------------------------------------------------
    # FIT FACTOR MODEL
    # ------------------------------------------------

    def fit(self):

        betas = {}
        residuals = {}

        for asset in self.asset_returns.columns:

            y = self.asset_returns[asset].dropna()

            X = self.factor_returns.loc[y.index]

            X = sm.add_constant(X)

            model = sm.OLS(y, X).fit()

            betas[asset] = model.params

            residuals[asset] = model.resid

        self.betas = pd.DataFrame(betas)

        self.residuals = pd.DataFrame(residuals)

        return self.betas


    # ------------------------------------------------
    # GET FACTOR EXPOSURES
    # ------------------------------------------------

    def get_betas(self):

        return self.betas


    # ------------------------------------------------
    # GET RESIDUAL RETURNS
    # ------------------------------------------------

    def get_residual_returns(self):

        return self.residuals


    # ------------------------------------------------
    # FACTOR NEUTRALIZATION
    # ------------------------------------------------

    def neutralize(self):

        """
        Remove factor exposures from returns.
        """

        if self.residuals is None:
            raise ValueError("Run fit() before neutralization")

        return self.residuals