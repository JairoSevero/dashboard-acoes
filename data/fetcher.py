import yfinance as yf
import pandas as pd
import os
import json
from datetime import datetime

TICKERS = {
    "Petrobras": "PETR4.SA",
    "Itaú": "ITUB4.SA",
    "Vale": "VALE3.SA",
}

START = "2025-01-01"
END = datetime.today().strftime("%Y-%m-%d")
CACHE_FILE = os.path.join(os.path.dirname(__file__), "cache.pkl")


def fetch_data(force_refresh=False):
    if not force_refresh and os.path.exists(CACHE_FILE):
        cached = pd.read_pickle(CACHE_FILE)
        # Reusa cache se foi gerado hoje
        if cached.attrs.get("date") == datetime.today().strftime("%Y-%m-%d"):
            return cached

    frames = {}
    for name, ticker in TICKERS.items():
        df = yf.download(ticker, start=START, end=END, auto_adjust=True, progress=False)
        if df.empty:
            continue
        # yfinance retorna MultiIndex (Price, Ticker) nas colunas
        close = df[("Close", ticker)] if ("Close", ticker) in df.columns else df["Close"]
        if isinstance(close, pd.DataFrame):
            close = close.iloc[:, 0]
        frames[name] = close

    data = pd.DataFrame(frames).dropna(how="all")
    data.attrs["date"] = datetime.today().strftime("%Y-%m-%d")
    data.to_pickle(CACHE_FILE)
    return data
