import importlib

import pandas as pd
import pytest

from src.app.callbacks import update_page
from src.data import download
from src.data.clean import clean_prices


def test_yahoo_unavailable(monkeypatch):
    """Test that a network failure becomes a clear error."""

    def broken_download(*args, **options):
        raise ConnectionError("no internet")

    monkeypatch.setattr(download.yf, "download", broken_download)

    with pytest.raises(RuntimeError, match="unavailable"):
        download.download_prices()


def test_empty_series():
    """Test that empty data is refused by the cleaning step."""
    with pytest.raises(ValueError):
        clean_prices(pd.DataFrame())


def test_period_without_common_dates():
    """Test that the page shows a message instead of crashing."""
    prices = pd.DataFrame(
        {"BNP": [100.0], "SG": [50.0], "CAC40": [7000.0]},
        index=pd.to_datetime(["2026-12-31"]),
    )

    context, indicators, figure = update_page(prices, "3 mois")

    assert "Pas assez de données" in context.children
    assert indicators is None
    assert len(figure.data) == 0


def test_app_starts_without_data(tmp_path, monkeypatch):
    """Test that the app shows an error page when Yahoo is down and no cache exists."""

    def no_data(*args, **options):
        raise RuntimeError("Yahoo Finance returned no data.")

    monkeypatch.setattr(download, "download_prices", no_data)

    from src.app import main

    main = importlib.reload(main)
    text = str(main.app.layout)

    assert "Données indisponibles" in text
