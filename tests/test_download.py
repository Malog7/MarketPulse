import pandas as pd
import pytest

from src.data import download


def fake_yahoo_data(symbols):
    """Build a small table with the same layout as yfinance."""
    dates = pd.to_datetime(["2026-01-05", "2026-01-06"])
    columns = pd.MultiIndex.from_product([["Close", "Volume"], symbols])
    return pd.DataFrame(100.0, index=dates, columns=columns)


def test_download_returns_three_series(monkeypatch):
    """Test that the three instruments are returned with short names."""
    received = {}

    def fake_download(symbols, **options):
        received.update(options)
        return fake_yahoo_data(symbols)

    monkeypatch.setattr(download.yf, "download", fake_download)

    prices = download.download_prices()

    assert list(prices.columns) == ["BNP", "SG", "CAC40"]
    assert len(prices) == 2
    assert received["period"] == "1y"
    assert received["interval"] == "1d"


def test_download_without_data(monkeypatch):
    """Test that an empty answer raises an error."""
    monkeypatch.setattr(
        download.yf, "download", lambda *args, **options: pd.DataFrame()
    )

    with pytest.raises(RuntimeError, match="no data"):
        download.download_prices()


def test_download_with_missing_series(monkeypatch):
    """Test that the name of the missing instrument is given."""
    data = fake_yahoo_data(["BNP.PA", "GLE.PA", "^FCHI"])
    data[("Close", "GLE.PA")] = float("nan")
    monkeypatch.setattr(download.yf, "download", lambda *args, **options: data)

    with pytest.raises(RuntimeError, match="SG"):
        download.download_prices()
