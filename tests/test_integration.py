import pandas as pd
import pytest

from src.analytics.benchmark import calculate_relative_performance
from src.analytics.performance import (
    calculate_base_100,
    calculate_cumulative_returns,
)
from src.analytics.returns import calculate_returns


def test_financial_pipeline():
    """Test the complete financial analytics pipeline."""

    prices = pd.DataFrame(
        {
            "BNP": [100, 105, 102, 108, 110],
            "SG": [50, 52, 51, 54, 56],
            "CAC40": [7000, 7070, 7040, 7100, 7140],
        }
    )

    # Daily returns
    returns = calculate_returns(prices)

    # Cumulative returns
    cumulative = calculate_cumulative_returns(prices)

    # Base 100 normalization
    normalized = calculate_base_100(prices)

    # Benchmark comparison
    relative = calculate_relative_performance(cumulative, "CAC40")

    # Check daily returns
    assert returns.iloc[0].isna().all()
    assert returns["BNP"].iloc[1] == pytest.approx(0.05)

    # Check final cumulative returns
    assert cumulative["BNP"].iloc[-1] == pytest.approx(0.10)
    assert cumulative["SG"].iloc[-1] == pytest.approx(0.12)
    assert cumulative["CAC40"].iloc[-1] == pytest.approx(0.02)

    # Check base 100
    assert (normalized.iloc[0] == 100).all()
    assert normalized["BNP"].iloc[-1] == pytest.approx(110)
    assert normalized["SG"].iloc[-1] == pytest.approx(112)
    assert normalized["CAC40"].iloc[-1] == pytest.approx(102)

    # Check relative performance
    assert relative["BNP"].iloc[-1] == pytest.approx(0.08)
    assert relative["SG"].iloc[-1] == pytest.approx(0.10)

    # Check mathematical consistency
    reconstructed = (1 + returns.iloc[1:]).cumprod() - 1

    pd.testing.assert_frame_equal(
        reconstructed,
        cumulative.iloc[1:],
        check_exact=False,
        rtol=1e-8,
        atol=1e-10,
    )
