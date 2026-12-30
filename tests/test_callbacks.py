import pandas as pd
import pytest

from src.app.callbacks import filter_period
from src.app.layout import build_figure


@pytest.fixture
def prices():
    """One year of business days for the three instruments."""
    dates = pd.bdate_range("2026-01-01", "2026-12-31")
    return pd.DataFrame(
        {
            "BNP": range(100, 100 + len(dates)),
            "SG": range(50, 50 + len(dates)),
            "CAC40": range(7000, 7000 + len(dates)),
        },
        index=dates,
        dtype=float,
    )


@pytest.mark.parametrize("months", [3, 6, 12])
def test_period_starts_at_the_right_date(prices, months):
    """Test that the period starts the right number of months before the end."""
    period = filter_period(prices, months)
    start = prices.index[-1] - pd.DateOffset(months=months)

    assert period.index[0] >= start
    assert period.index[-1] == prices.index[-1]


def test_shorter_period_has_fewer_dates(prices):
    """Test that 3 months keeps fewer dates than 6 months."""
    assert len(filter_period(prices, 3)) < len(filter_period(prices, 6))


def test_base_100_restarts_on_the_period(prices):
    """Test that the base 100 starts again at the first date of the period."""
    figure = build_figure(filter_period(prices, 3))

    for trace in figure.data:
        assert trace.y[0] == pytest.approx(100)


def test_period_without_enough_data():
    """Test that a period with a single date raises an error."""
    prices = pd.DataFrame(
        {"BNP": [100.0], "SG": [50.0], "CAC40": [7000.0]},
        index=pd.to_datetime(["2026-12-31"]),
    )

    with pytest.raises(ValueError):
        filter_period(prices, 3)
