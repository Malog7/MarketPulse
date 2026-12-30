from dash import Dash, html

from src.app.callbacks import register_callbacks
from src.app.layout import build_error_layout, build_error_message, build_layout
from src.data.cache import load_cache, save_cache
from src.data.clean import clean_prices
from src.data.download import download_prices


def load_prices():
    """Download fresh prices, or fall back to the last saved ones.

    Returns:
        The clean prices and a warning to show, or None if the data is fresh.
    """
    try:
        prices = download_prices()
        save_cache(prices)
        return clean_prices(prices), None
    except RuntimeError:
        prices = clean_prices(load_cache())
        last_date = prices.index[-1].strftime("%d/%m/%Y")
        return (
            prices,
            f"Yahoo Finance est indisponible : données en cache jusqu'au {last_date}.",
        )


app = Dash(__name__, title="MarketPulse")
server = app.server

try:
    prices, warning = load_prices()
except (RuntimeError, ValueError) as error:
    app.layout = build_error_layout(f"Données indisponibles : {error}")
else:
    page = build_layout(prices)
    if warning:
        page = html.Div([build_error_message(warning), page])
    app.layout = page
    register_callbacks(app, prices)


if __name__ == "__main__":
    app.run(debug=False)
