"""
Unit tests for financial models.
"""

import numpy as np
import pandas as pd

from src.models.black_scholes import BlackScholes
from src.models.garch_model import GARCHModel
from src.models.volatility_model import VolatilityModel


def test_black_scholes_prices():

    model = BlackScholes(
        S=100,
        K=100,
        T=1,
        r=0.05,
        sigma=0.2
    )

    call = model.call_price()
    put = model.put_price()

    assert call > 0
    assert put > 0


def test_garch_model_fit():

    returns = pd.Series(
        np.random.normal(0, 0.01, 500)
    )

    model = GARCHModel(returns)

    results = model.fit()

    assert results is not None


def test_volatility_model():

    returns = pd.Series(
        np.random.normal(0, 0.01, 200)
    )

    vol_model = VolatilityModel(returns)

    hist_vol = vol_model.historical_volatility()

    assert hist_vol is not None