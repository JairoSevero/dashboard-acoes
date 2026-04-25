# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the app

Python is installed at `C:\Users\Jairo\AppData\Local\Programs\Python\Python313\python.exe` and is not on PATH. Always use the full path:

```bash
# Install dependencies
C:\Users\Jairo\AppData\Local\Programs\Python\Python313\python.exe -m pip install -r requirements.txt

# Start the development server (runs on http://127.0.0.1:5000)
C:\Users\Jairo\AppData\Local\Programs\Python\Python313\python.exe app.py
```

All commands must be run from `C:\IA\Testes\dashboard-acoes\`.

## Architecture

The app is a Flask server that fetches stock data, computes metrics, and returns Plotly chart JSON to a single-page frontend rendered by `templates/index.html`.

**Request flow:** browser → `GET /api/dados` → `fetch_data()` → `calcular_metricas()` + `normalizar_base100()` → chart builders → JSON response → Plotly rendered client-side via JS.

**Modules:**

- [data/fetcher.py](data/fetcher.py) — Downloads daily close prices via `yfinance` for PETR4.SA, ITUB4.SA, VALE3.SA starting 2025-01-01. Caches results to `data/cache.pkl` (invalidated daily). The `force_refresh=True` flag bypasses cache and is triggered by `GET /api/atualizar`.

- [analysis/metrics.py](analysis/metrics.py) — Computes per-ticker metrics from the prices DataFrame: cumulative return, daily return, annualized volatility (std × √252 × 100), max/min, and monthly returns via `resample("ME")`. Also normalizes prices to base-100 for the performance chart.

- [charts/builder.py](charts/builder.py) — Four Plotly figure builders, each returning a plain `dict` (via `fig.to_json()` → `json.loads`). The frontend calls `Plotly.newPlot()` directly with these dicts. Brand colors per ticker are defined in `CORES`.

- [app.py](app.py) — Two API routes (`/api/dados` and `/api/atualizar`) plus the index route. Both API routes return identical JSON shape: `{ metricas: {...}, graficos: { cotacao, performance, retorno_mensal, volatilidade } }`.

- [templates/index.html](templates/index.html) — Single HTML file. On load, fetches `/api/dados` and renders cards + four Plotly charts. The "Atualizar dados" button calls `/api/atualizar` instead.

## Adding a new ticker

1. Add the entry to `TICKERS` in [data/fetcher.py](data/fetcher.py).
2. Add its brand color to `CORES` in [charts/builder.py](charts/builder.py).
3. Delete `data/cache.pkl` so the next request re-downloads with the new ticker.

## yfinance column format

`yfinance` returns a MultiIndex DataFrame with columns as `(Price, Ticker)` tuples. The fetcher handles this by checking for `("Close", ticker)` before falling back to `df["Close"]`.
