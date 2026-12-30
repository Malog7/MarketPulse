import pandas as pd
import pytest

from src.analytics.returns import calculate_returns


def test_calculate_returns():
    """Test daily returns with known prices."""
    prices = pd.DataFrame({"A": [100, 110, 121]})

    result = calculate_returns(prices)

    assert pd.isna(result.iloc[0, 0])
    assert result.iloc[1, 0] == pytest.approx(0.10)
    assert result.iloc[2, 0] == pytest.approx(0.10)


def test_negative_returns():
    """Test negative daily returns."""
    prices = pd.DataFrame({"A": [100, 90, 81]})

    result = calculate_returns(prices)

    assert result.iloc[1, 0] == pytest.approx(-0.10)
    assert result.iloc[2, 0] == pytest.approx(-0.10)


def test_empty_prices():
    """Test that empty data raises an error."""
    prices = pd.DataFrame()

    with pytest.raises(ValueError):
        calculate_returns(prices)


def test_zero_prices():
    """Test that zero prices raise an error."""
    prices = pd.DataFrame({"A": [100, 0, 110]})

    with pytest.raises(ValueError):
        calculate_returns(prices)


def test_multiple_assets():
    """Test returns for three financial instruments."""
    prices = pd.DataFrame(
        {
            "BNP": [100, 105],
            "SG": [50, 55],
            "CAC40": [7000, 7070],
        }
    )

    result = calculate_returns(prices)

    assert result.shape == (2, 3)
    assert result["BNP"].iloc[1] == pytest.approx(0.05)
    assert result["SG"].iloc[1] == pytest.approx(0.10)
    assert result["CAC40"].iloc[1] == pytest.approx(0.01)


def test_missing_prices():
    """Test that missing prices are not filled."""
    prices = pd.DataFrame({"A": [100, None, 110]})

    result = calculate_returns(prices)

    assert pd.isna(result.iloc[1, 0])
    assert pd.isna(result.iloc[2, 0])
