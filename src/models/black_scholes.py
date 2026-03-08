"""
Black-Scholes option pricing model.
"""

import numpy as np
from scipy.stats import norm


class BlackScholes:

    def __init__(self, S, K, T, r, sigma):
        """
        Parameters
        ----------
        S : float
            Current stock price
        K : float
            Strike price
        T : float
            Time to maturity (years)
        r : float
            Risk-free interest rate
        sigma : float
            Volatility of the underlying asset
        """

        self.S = S
        self.K = K
        self.T = T
        self.r = r
        self.sigma = sigma

    def d1(self):

        return (
            np.log(self.S / self.K)
            + (self.r + 0.5 * self.sigma**2) * self.T
        ) / (self.sigma * np.sqrt(self.T))

    def d2(self):

        return self.d1() - self.sigma * np.sqrt(self.T)

    def call_price(self):
        """
        Price of a European call option
        """

        d1 = self.d1()
        d2 = self.d2()

        call = (
            self.S * norm.cdf(d1)
            - self.K * np.exp(-self.r * self.T) * norm.cdf(d2)
        )

        return call

    def put_price(self):
        """
        Price of a European put option
        """

        d1 = self.d1()
        d2 = self.d2()

        put = (
            self.K * np.exp(-self.r * self.T) * norm.cdf(-d2)
            - self.S * norm.cdf(-d1)
        )

        return put