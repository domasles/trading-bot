from indicators import add_indicators
from market_data import fetch_ohlcv
from signals import latest_signal


def run_bot(tickers: list[str]) -> None:
    for ticker in tickers:
        raw = fetch_ohlcv(ticker)
        enriched = add_indicators(raw)
        action, reason = latest_signal(enriched)

        print(f"{ticker}: {action} - {reason}")


if __name__ == "__main__":
    run_bot(["Apple", "Microsoft", "Alphabet", "Nvidia", "Tesla", "Shopify"])
