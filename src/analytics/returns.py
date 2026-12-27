import pandas as pd


def calculate_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate daily simple returns from historical prices.

    Args:
        prices: DataFrame containing historical prices.

    Returns:
        DataFrame containing daily simple returns.
        The first observation is NaN.

    Raises:
        ValueError: If the input DataFrame is empty
            or contains zero prices.
    """
    if prices.empty:
        raise ValueError("Price data cannot be empty.")

    if (prices == 0).any().any():
        raise ValueError("Prices cannot contain zero values.")

    return prices.pct_change(fill_method=None)
