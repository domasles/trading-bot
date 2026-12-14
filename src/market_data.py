from functools import lru_cache

import yfinance as yf
import pandas as pd


@lru_cache(maxsize=128)
def resolve_ticker(query: str) -> str:
    cleaned = query.strip()

    if not cleaned:
        raise ValueError("Query cannot be empty")

    results = yf.Search(cleaned, max_results=5).quotes

    if not results:
        raise ValueError(f"No ticker match found for '{query}'")

    for item in results:
        symbol = item.get("symbol")

        if symbol and item.get("quoteType") in {"EQUITY", "ETF"}:
            return symbol

    if results[0].get("symbol"):
        return results[0]["symbol"]

    raise ValueError(f"Search returned no symbol for '{query}'")


def fetch_ohlcv(ticker: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
    symbol = resolve_ticker(ticker)
    df = yf.download(symbol, period=period, interval=interval, auto_adjust=True, progress=False)

    if df.empty:
        raise ValueError(f"No data returned for {symbol} (input: '{ticker}')")

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df = df.rename(columns=str.lower)
    df = df[["open", "high", "low", "close", "volume"]].dropna()

    df.index = pd.to_datetime(df.index)

    return df.sort_index()
