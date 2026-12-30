import pandas as pd
from dash import Dash, Input, Output

from src.app.layout import PERIODS, build_context, build_figure, build_indicators


def filter_period(prices: pd.DataFrame, months: int) -> pd.DataFrame:
    """Keep only the last months of prices.

    Args:
        prices: Clean prices indexed by date.
        months: Number of months to keep, counted back from the last date.

    Returns:
        Prices from the start of the period to the last date.

    Raises:
        ValueError: If fewer than two dates remain in the period.
    """
    start = prices.index[-1] - pd.DateOffset(months=months)
    period = prices[prices.index >= start]

    if len(period) < 2:
        raise ValueError("Not enough data for the selected period.")

    return period


def register_callbacks(app: Dash, prices: pd.DataFrame) -> None:
    """Update the page each time the user picks a period."""

    @app.callback(
        Output("context", "children"),
        Output("indicators", "children"),
        Output("base-100-chart", "figure"),
        Input("period-selector", "value"),
    )
    def update_period(label):
        period = filter_period(prices, PERIODS[label])
        return build_context(period), build_indicators(period), build_figure(period)
