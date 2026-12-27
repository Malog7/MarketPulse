import pandas as pd


def calculate_relative_performance(
    cumulative_returns: pd.DataFrame,
    benchmark: str,
) -> pd.DataFrame:
    """Calculate performance differences against a benchmark.

    Args:
        cumulative_returns: DataFrame containing cumulative returns
            expressed as decimals.
        benchmark: Column name of the reference index.

    Returns:
        DataFrame containing performance differences
        expressed as decimals, excluding the benchmark.

    Raises:
        ValueError: If data is empty, the benchmark is missing
            or no financial instrument is available.
    """
    if cumulative_returns.empty:
        raise ValueError("Returns data cannot be empty.")

    if benchmark not in cumulative_returns.columns:
        raise ValueError("Benchmark not found.")

    if len(cumulative_returns.columns) < 2:
        raise ValueError("At least one instrument is required.")

    assets = cumulative_returns.drop(columns=[benchmark])

    return assets.sub(cumulative_returns[benchmark], axis=0)
