import pandas as pd


def find_missing_values(prices: pd.DataFrame) -> pd.Series:
    """Count the missing prices of each instrument.

    Args:
        prices: DataFrame with one column per instrument.

    Returns:
        Number of missing prices per column.
    """
    return prices.isna().sum()


def clean_prices(prices: pd.DataFrame) -> pd.DataFrame:
    """Make the price series comparable.

    The steps are:
    - sort the dates in chronological order;
    - keep only the last price when a date appears twice;
    - drop every date where at least one instrument has no price.

    No price is ever invented: a missing value removes the whole date.

    Args:
        prices: DataFrame with one row per date
            and one column per instrument.

    Returns:
        DataFrame containing only the dates common to all instruments.

    Raises:
        ValueError: If the data is empty or if no common date remains.
    """
    if prices.empty:
        raise ValueError("Price data cannot be empty.")

    cleaned = prices.sort_index()
    cleaned = cleaned[~cleaned.index.duplicated(keep="last")]
    cleaned = cleaned.dropna(how="any")

    if cleaned.empty:
        raise ValueError("No common dates between the instruments.")

    return cleaned
