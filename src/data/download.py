import pandas as pd
import yfinance as yf

TICKERS = {
    "BNP": "BNP.PA",
    "SG": "GLE.PA",
    "CAC40": "^FCHI",
}


def download_prices(period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """Download closing prices for the two banks and the CAC 40.

    Prices are adjusted for stock splits but not for dividends,
    because the CAC 40 index does not include dividends either.

    Args:
        period: Length of the history, in Yahoo Finance format.
        interval: Time between two prices, in Yahoo Finance format.

    Returns:
        DataFrame with one row per date and one column per instrument.

    Raises:
        RuntimeError: If Yahoo Finance cannot be reached, returns no data
            or if one of the three series is missing.
    """
    try:
        data = yf.download(
            list(TICKERS.values()),
            period=period,
            interval=interval,
            auto_adjust=False,
            progress=False,
        )
    except Exception as error:
        raise RuntimeError(f"Yahoo Finance is unavailable: {error}") from error

    if data is None or data.empty:
        raise RuntimeError("Yahoo Finance returned no data.")

    names = {symbol: name for name, symbol in TICKERS.items()}
    prices = data["Close"].rename(columns=names)

    missing = [
        name for name in TICKERS if name not in prices or prices[name].isna().all()
    ]
    if missing:
        raise RuntimeError(f"No data available for: {', '.join(missing)}")

    return prices[list(TICKERS)]
