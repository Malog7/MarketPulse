import pandas as pd
import pytest

from src.analytics.performance import (
    calculate_base_100,
    calculate_cumulative_returns,
)


def test_cumulative_returns():
    """Test cumulative returns with known prices."""
    prices = pd.DataFrame({"A": [100, 110, 121]})

    result = calculate_cumulative_returns(prices)

    assert result.iloc[0, 0] == pytest.approx(0.0)
    assert result.iloc[1, 0] == pytest.approx(0.10)
    assert result.iloc[2, 0] == pytest.approx(0.21)


def test_negative_cumulative_returns():
    """Test negative cumulative returns."""
    prices = pd.DataFrame({"A": [100, 90, 81]})

    result = calculate_cumulative_returns(prices)

    assert result.iloc[1, 0] == pytest.approx(-0.10)
    assert result.iloc[2, 0] == pytest.approx(-0.19)


def test_base_100():
    """Test normalization with an initial price different from 100."""
    prices = pd.DataFrame({"A": [50, 55, 60]})

    result = calculate_base_100(prices)

    assert result.iloc[0, 0] == pytest.approx(100)
    assert result.iloc[1, 0] == pytest.approx(110)
    assert result.iloc[2, 0] == pytest.approx(120)


def test_multiple_assets():
    """Test normalization of three financial instruments."""
    prices = pd.DataFrame(
        {
            "BNP": [100, 110],
            "SG": [50, 60],
            "CAC40": [7000, 7140],
        }
    )

    result = calculate_base_100(prices)

    assert result.shape == (2, 3)
    assert (result.iloc[0] == 100).all()
    assert result["BNP"].iloc[1] == pytest.approx(110)
    assert result["SG"].iloc[1] == pytest.approx(120)
    assert result["CAC40"].iloc[1] == pytest.approx(102)


def test_empty_prices():
    """Test empty price data."""
    prices = pd.DataFrame()

    with pytest.raises(ValueError):
        calculate_cumulative_returns(prices)


def test_zero_initial_price():
    """Test zero initial prices."""
    prices = pd.DataFrame({"A": [0, 100, 110]})

    with pytest.raises(ValueError):
        calculate_base_100(prices)


def test_missing_initial_price():
    """Test missing initial prices."""
    prices = pd.DataFrame({"A": [None, 100, 110]})

    with pytest.raises(ValueError):
        calculate_cumulative_returns(prices)


def test_constant_prices():
    """Test constant prices over time."""
    prices = pd.DataFrame({"A": [50, 50, 50]})

    cumulative = calculate_cumulative_returns(prices)
    normalized = calculate_base_100(prices)

    assert (cumulative == 0).all().all()
    assert (normalized == 100).all().all()
