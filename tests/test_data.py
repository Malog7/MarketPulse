import numpy as np
import pandas as pd
import pytest

from src.data.clean import clean_prices, find_missing_values


def make_prices(dates, bnp, sg, cac):
    """Build a small price table indexed by date."""
    return pd.DataFrame(
        {"BNP": bnp, "SG": sg, "CAC40": cac},
        index=pd.to_datetime(dates),
    )


def test_find_missing_values():
    """Test that missing prices are counted per instrument."""
    prices = make_prices(
        ["2026-01-05", "2026-01-06", "2026-01-07"],
        [100, np.nan, 102],
        [50, 51, 52],
        [7000, np.nan, np.nan],
    )

    result = find_missing_values(prices)

    assert result["BNP"] == 1
    assert result["SG"] == 0
    assert result["CAC40"] == 2


def test_keep_common_dates():
    """Test that a date missing for one instrument is dropped."""
    prices = make_prices(
        ["2026-01-05", "2026-01-06", "2026-01-07"],
        [100, 101, 102],
        [50, np.nan, 52],
        [7000, 7010, 7020],
    )

    result = clean_prices(prices)

    assert list(result.index) == list(pd.to_datetime(["2026-01-05", "2026-01-07"]))
    assert result.isna().sum().sum() == 0


def test_sort_dates():
    """Test that dates are put back in chronological order."""
    prices = make_prices(
        ["2026-01-07", "2026-01-05", "2026-01-06"],
        [102, 100, 101],
        [52, 50, 51],
        [7020, 7000, 7010],
    )

    result = clean_prices(prices)

    assert result.index.is_monotonic_increasing
    assert result["BNP"].iloc[0] == 100


def test_remove_duplicates():
    """Test that a duplicated date keeps only its last price."""
    prices = make_prices(
        ["2026-01-05", "2026-01-06", "2026-01-06"],
        [100, 101, 999],
        [50, 51, 52],
        [7000, 7010, 7020],
    )

    result = clean_prices(prices)

    assert len(result) == 2
    assert result.loc["2026-01-06", "BNP"] == 999


def test_unsorted_dates_with_duplicates():
    """Test that duplicates keep the last price even when dates are unsorted."""
    prices = make_prices(
        ["2026-01-07", "2026-01-05", "2026-01-07", "2026-01-06", "2026-01-05"],
        [102, 100, 202, 101, 200],
        [52, 50, 62, 51, 60],
        [7020, 7000, 7120, 7010, 7100],
    )

    result = clean_prices(prices)

    assert list(result.index) == list(
        pd.to_datetime(["2026-01-05", "2026-01-06", "2026-01-07"])
    )
    assert list(result["BNP"]) == [200, 101, 202]
    assert list(result["CAC40"]) == [7100, 7010, 7120]


def test_empty_prices():
    """Test that empty data raises an error."""
    with pytest.raises(ValueError):
        clean_prices(pd.DataFrame())


def test_no_common_dates():
    """Test that an error is raised when no date is common to all."""
    prices = make_prices(
        ["2026-01-05", "2026-01-06"],
        [100, np.nan],
        [np.nan, 51],
        [7000, 7010],
    )

    with pytest.raises(ValueError, match="No common dates"):
        clean_prices(prices)
