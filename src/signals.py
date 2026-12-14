import pandas as pd


def latest_signal(df: pd.DataFrame) -> tuple[str, str]:
    if len(df) < 2:
        return "HOLD", "Not enough bars to evaluate crossover"

    prev = df.iloc[-2]
    curr = df.iloc[-1]

    bullish_cross = prev["ema_20"] <= prev["ema_50"] and curr["ema_20"] > curr["ema_50"]
    bearish_cross = prev["ema_20"] >= prev["ema_50"] and curr["ema_20"] < curr["ema_50"]

    if bullish_cross and curr["rsi_14"] < 70:
        return "BUY", f"EMA20 crossed above EMA50 with RSI={curr['rsi_14']:.1f}"

    if bearish_cross or curr["rsi_14"] > 75:
        return "SELL", f"Bearish EMA cross or overbought RSI={curr['rsi_14']:.1f}"

    return "HOLD", f"No trigger (EMA20={curr['ema_20']:.2f}, EMA50={curr['ema_50']:.2f}, RSI={curr['rsi_14']:.1f})"
