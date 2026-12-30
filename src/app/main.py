from dash import Dash

from src.app.callbacks import register_callbacks
from src.app.layout import build_error_layout, build_layout
from src.data.clean import clean_prices
from src.data.download import download_prices

app = Dash(__name__, title="MarketPulse")
server = app.server

try:
    prices = clean_prices(download_prices())
except (RuntimeError, ValueError) as error:
    app.layout = build_error_layout(f"Données indisponibles : {error}")
else:
    app.layout = build_layout(prices)
    register_callbacks(app, prices)


if __name__ == "__main__":
    app.run(debug=False)
