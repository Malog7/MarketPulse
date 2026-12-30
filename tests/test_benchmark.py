import pandas as pd
import pytest

from src.analytics.benchmark import calculate_relative_performance


def test_relative_performance():
    """Test positive performance differences."""
    data = pd.DataFrame(
        {
            "BNP": [0.0, 0.10],
            "SG": [0.0, 0.12],
            "CAC40": [0.0, 0.02],
        }
    )

    result = calculate_relative_performance(data, "CAC40")

    assert result["BNP"].iloc[1] == pytest.approx(0.08)
    assert result["SG"].iloc[1] == pytest.approx(0.10)


def test_underperformance():
    """Test negative performance differences."""
    data = pd.DataFrame(
        {
            "BNP": [0.0, 0.02],
            "SG": [0.0, -0.03],
            "CAC40": [0.0, 0.05],
        }
    )

    result = calculate_relative_performance(data, "CAC40")

    assert result["BNP"].iloc[1] == pytest.approx(-0.03)
    assert result["SG"].iloc[1] == pytest.approx(-0.08)


def test_equal_performance():
    """Test identical asset and benchmark performance."""
    data = pd.DataFrame(
        {
            "BNP": [0.0, 0.05],
            "CAC40": [0.0, 0.05],
        }
    )

    result = calculate_relative_performance(data, "CAC40")

    assert result["BNP"].iloc[1] == pytest.approx(0.0)


def test_benchmark_excluded():
    """Test that the benchmark is excluded from results."""
    data = pd.DataFrame(
        {
            "BNP": [0.0, 0.10],
            "SG": [0.0, 0.12],
            "CAC40": [0.0, 0.02],
        }
    )

    result = calculate_relative_performance(data, "CAC40")

    assert "CAC40" not in result.columns
    assert result.shape == (2, 2)


def test_empty_data():
    """Test empty input data."""
    data = pd.DataFrame()

    with pytest.raises(ValueError):
        calculate_relative_performance(data, "CAC40")


def test_missing_benchmark():
    """Test missing benchmark column."""
    data = pd.DataFrame(
        {
            "BNP": [0.0, 0.10],
            "SG": [0.0, 0.12],
        }
    )

    with pytest.raises(ValueError):
        calculate_relative_performance(data, "CAC40")


def test_only_benchmark():
    """Test input containing only the benchmark."""
    data = pd.DataFrame({"CAC40": [0.0, 0.02]})

    with pytest.raises(ValueError):
        calculate_relative_performance(data, "CAC40")


def test_negative_benchmark():
    """Test relative performance when the market declines."""
    data = pd.DataFrame(
        {
            "BNP": [0.0, -0.05],
            "CAC40": [0.0, -0.10],
        }
    )

    result = calculate_relative_performance(data, "CAC40")

    assert result["BNP"].iloc[1] == pytest.approx(0.05)
