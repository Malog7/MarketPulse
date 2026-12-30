import numpy as np
import pandas as pd
import pytest

from src.analytics.risk import calculate_risk_metrics


def test_volatility():
    """Test annualized volatility with known returns."""
    prices = pd.DataFrame({"A": [100, 110, 99]})

    metrics, _ = calculate_risk_metrics(prices)

    expected = np.sqrt(0.02 * 252)

    assert metrics.loc["A", "annualized_volatility"] == pytest.approx(expected)


def test_max_drawdown():
    """Test maximum drawdown after a price increase."""
    prices = pd.DataFrame({"A": [100, 120, 90, 130]})

    metrics, _ = calculate_risk_metrics(prices)

    assert metrics.loc["A", "max_drawdown"] == pytest.approx(-0.25)


def test_positive_correlation():
    """Test perfectly correlated returns."""
    prices = pd.DataFrame(
        {
            "A": [100, 110, 99, 120],
            "B": [200, 220, 198, 240],
        }
    )

    _, correlation = calculate_risk_metrics(prices)

    assert correlation.loc["A", "B"] == pytest.approx(1.0)


def test_negative_correlation():
    """Test perfectly negatively correlated returns."""
    prices = pd.DataFrame(
        {
            "A": [100, 110, 99, 108.9],
            "B": [100, 90, 99, 89.1],
        }
    )

    _, correlation = calculate_risk_metrics(prices)

    assert correlation.loc["A", "B"] == pytest.approx(-1.0)


def test_constant_prices():
    """Test constant price series."""
    prices = pd.DataFrame({"A": [100, 100, 100]})

    metrics, correlation = calculate_risk_metrics(prices)

    assert metrics.loc["A", "annualized_volatility"] == 0
    assert metrics.loc["A", "max_drawdown"] == 0
    assert pd.isna(correlation.loc["A", "A"])


def test_insufficient_data():
    """Test insufficient observations."""
    prices = pd.DataFrame({"A": [100, 110]})

    with pytest.raises(ValueError):
        calculate_risk_metrics(prices)


def test_missing_prices():
    """Test missing prices."""
    prices = pd.DataFrame({"A": [100, None, 110]})

    with pytest.raises(ValueError):
        calculate_risk_metrics(prices)


def test_negative_prices():
    """Test negative prices."""
    prices = pd.DataFrame({"A": [100, -90, 110]})

    with pytest.raises(ValueError):
        calculate_risk_metrics(prices)


def test_unsorted_dates():
    """Test incorrectly ordered dates."""
    prices = pd.DataFrame(
        {"A": [100, 110, 120]},
        index=[2, 1, 3],
    )

    with pytest.raises(ValueError):
        calculate_risk_metrics(prices)


def test_duplicate_dates():
    """Test duplicated dates."""
    prices = pd.DataFrame(
        {"A": [100, 110, 120]},
        index=[1, 1, 2],
    )

    with pytest.raises(ValueError):
        calculate_risk_metrics(prices)
