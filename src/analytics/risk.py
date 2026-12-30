import numpy as np
import pandas as pd

from src.analytics.returns import calculate_returns


def calculate_risk_metrics(
    prices: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return risk metrics as decimals and a daily return correlation matrix."""

    if prices.empty or len(prices) < 3:
        raise ValueError("At least three common price dates are required.")

    if not prices.index.is_monotonic_increasing or prices.index.has_duplicates:
        raise ValueError("Dates must be sorted and unique.")

    if not np.isfinite(prices.to_numpy(dtype=float)).all() or (prices <= 0).any().any():
        raise ValueError("Prices must be finite and positive.")

    returns = calculate_returns(prices).iloc[1:]

    drawdowns = prices / prices.cummax() - 1

    metrics = pd.DataFrame(
        {
            "annualized_volatility": returns.std(ddof=1) * np.sqrt(252),
            "max_drawdown": drawdowns.min(),
        }
    )

    return metrics, returns.corr()
