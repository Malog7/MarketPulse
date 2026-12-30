from pathlib import Path

import pandas as pd

CACHE_FILE = Path("data/cache/prices.csv")


def save_cache(prices: pd.DataFrame, path: Path | None = None) -> None:
    """Save the last downloaded prices on disk.

    The file is written under a temporary name first, then renamed,
    so a crash never leaves a half-written cache.
    """
    path = path or CACHE_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    prices.to_csv(temporary)
    temporary.replace(path)


def load_cache(path: Path | None = None) -> pd.DataFrame:
    """Read the prices saved by the last successful download.

    Raises:
        RuntimeError: If no cache file exists yet.
    """
    path = path or CACHE_FILE
    if not path.exists():
        raise RuntimeError("No cached data available.")

    return pd.read_csv(path, index_col=0, parse_dates=True)
