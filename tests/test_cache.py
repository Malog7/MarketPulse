import importlib

import pandas as pd
import pytest

from src.data import cache, download


@pytest.fixture
def prices():
    """Small price table indexed by date."""
    return pd.DataFrame(
        {"BNP": [100.0, 101.0], "SG": [50.0, 51.0], "CAC40": [7000.0, 7010.0]},
        index=pd.to_datetime(["2026-12-29", "2026-12-30"]),
    )


def test_save_and_load(tmp_path, prices):
    """Test that saved prices are read back identical."""
    path = tmp_path / "prices.csv"

    cache.save_cache(prices, path)
    result = cache.load_cache(path)

    pd.testing.assert_frame_equal(result, prices, check_freq=False, check_names=False)


def test_missing_cache(tmp_path):
    """Test that a missing cache file raises a clear error."""
    with pytest.raises(RuntimeError, match="No cached data"):
        cache.load_cache(tmp_path / "absent.csv")


def test_app_uses_cache_when_yahoo_is_down(tmp_path, monkeypatch, prices):
    """Test that the app shows the cached prices with a warning."""
    path = tmp_path / "prices.csv"
    cache.save_cache(prices, path)

    def no_data(*args, **options):
        raise RuntimeError("Yahoo Finance is unavailable.")

    monkeypatch.setattr(download, "download_prices", no_data)
    monkeypatch.setattr(cache, "CACHE_FILE", path)

    from src.app import main

    main = importlib.reload(main)
    text = str(main.app.layout)

    assert "données en cache jusqu'au 30/12/2026" in text
