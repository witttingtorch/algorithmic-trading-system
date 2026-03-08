"""
GARCH volatility model for financial time series.
"""

import pandas as pd
from arch import arch_model


class GARCHModel:

    def __init__(self, returns, p=1, q=1):
        """
        Parameters
        ----------
        returns : pd.Series
            Asset returns
        p : int
            ARCH lag
        q : int
            GARCH lag
        """

        self.returns = returns.dropna() * 100  # scale for numerical stability
        self.p = p
        self.q = q
        self.model = None
        self.results = None

    def fit(self):
        """
        Fit the GARCH model.
        """

        self.model = arch_model(
            self.returns,
            vol="Garch",
            p=self.p,
            q=self.q,
            mean="Constant"
        )

        self.results = self.model.fit(disp="off")

        return self.results

    def forecast_volatility(self, horizon=5):
        """
        Forecast future volatility.
        """

        if self.results is None:
            raise ValueError("Model must be fitted before forecasting.")

        forecast = self.results.forecast(horizon=horizon)

        variance = forecast.variance.iloc[-1]

        volatility = variance ** 0.5

        return volatility

    def summary(self):
        """
        Print model summary.
        """

        if self.results is None:
            raise ValueError("Model must be fitted first.")

        return self.results.summary()