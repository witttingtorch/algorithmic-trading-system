"""
Unit tests for DataLoader.
"""

import pandas as pd
import numpy as np

from src.data.data_loader import DataLoader


def create_sample_csv(tmp_path):
    """
    Create temporary CSV file for testing.
    """

    dates = pd.date_range(start="2022-01-01", periods=50)

    df = pd.DataFrame({
        "open": np.random.rand(50) * 100,
        "high": np.random.rand(50) * 100,
        "low": np.random.rand(50) * 100,
        "close": np.random.rand(50) * 100,
        "volume": np.random.randint(1000, 5000, 50)
    }, index=dates)

    file_path = tmp_path / "AAPL_daily.csv"

    df.to_csv(file_path)

    return file_path


def test_load_csv(tmp_path):

    file_path = create_sample_csv(tmp_path)

    loader = DataLoader(data_dir=tmp_path)

    df = loader.load_csv("AAPL")

    assert isinstance(df, pd.DataFrame)


def test_clean_data(tmp_path):

    file_path = create_sample_csv(tmp_path)

    loader = DataLoader(data_dir=tmp_path)

    df = loader.load_and_clean("AAPL")

    assert "close" in df.columns
    assert "open" in df.columns
    assert "high" in df.columns
    assert "low" in df.columns