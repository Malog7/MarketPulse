from dash import Dash

from src.app.callbacks import register_callbacks
from src.app.layout import build_layout
from src.data.clean import clean_prices
from src.data.download import download_prices

prices = clean_prices(download_prices())

app = Dash(__name__, title="MarketPulse")
app.layout = build_layout(prices)
register_callbacks(app, prices)
server = app.server


if __name__ == "__main__":
    app.run(debug=False)
