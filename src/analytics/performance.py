import pandas as pd


def calculate_cumulative_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Calculate cumulative returns from initial prices.

    Args:
        prices: DataFrame containing historical prices.

    Returns:
        DataFrame containing cumulative returns.

    Raises:
        ValueError: If prices are empty or initial prices
            are zero or missing.
    """
    if prices.empty:
        raise ValueError("Price data cannot be empty.")

    if prices.iloc[0].isna().any():
        raise ValueError("Initial prices cannot be missing.")

    if (prices.iloc[0] == 0).any():
        raise ValueError("Initial prices cannot be zero.")

    return prices / prices.iloc[0] - 1


def calculate_base_100(prices: pd.DataFrame) -> pd.DataFrame:
    """Normalize historical prices to a base of 100.

    Args:
        prices: DataFrame containing historical prices.

    Returns:
        DataFrame containing normalized prices.
    """
    cumulative_returns = calculate_cumulative_returns(prices)

    return (1 + cumulative_returns) * 100
