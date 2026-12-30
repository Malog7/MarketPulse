import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output

from src.app.layout import (
    PERIODS,
    build_context,
    build_error_message,
    build_figure,
    build_indicators,
)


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
        return update_page(prices, label)


def update_page(prices: pd.DataFrame, label: str):
    """Build the three parts of the page for one period.

    If the period cannot be analysed, a message replaces the results
    instead of stopping the application.
    """
    try:
        period = filter_period(prices, PERIODS[label])
        return build_context(period), build_indicators(period), build_figure(period)
    except ValueError:
        message = build_error_message(
            f"Pas assez de données communes sur la période « {label} »."
        )
        return message, None, go.Figure()
