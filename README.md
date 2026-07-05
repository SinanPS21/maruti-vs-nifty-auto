# Maruti Suzuki vs Nifty Auto — Stock Performance & Drawdown Analysis

> **Data current as of July 4, 2026.** All figures, charts, and conclusions
> below reflect the price history and news context available as of that date.
> Maruti's stock may have moved significantly since — check current price
> action before treating any finding here as still accurate.

Analysis of Maruti Suzuki (MARUTI.NS) benchmarked against the Nifty Auto
sector index (^CNXAUTO), July 2021–July 2026, investigating a period of
significant company-specific underperformance in early 2026.

## Data
- Source: Yahoo Finance via `yfinance`, daily OHLCV
- Tickers: `MARUTI.NS`, `^CNXAUTO`
- Raw exports had stale zero-volume rows (removed) and mismatched row
  counts (1233 vs 1221) — aligned via inner join on date

## Method
1. Daily returns, 50/200-day moving averages, 21-day rolling volatility
2. Indexed comparison (base 100)
3. Drawdown from rolling peak
4. Beta/alpha decomposition during the Jan–Mar 2026 drawdown, validated
   with a split-window robustness check

## Key findings
Maruti underperformed Nifty Auto by ~11 points during a Jan 6–Mar 30, 2026
drawdown (Maruti -28.8% vs Nifty Auto -17.8%). Beta during the window was
0.87 — below 1 — meaning the larger decline wasn't explained by higher
sector sensitivity. The gap is explained by a persistent negative daily
idiosyncratic return of -0.27%, confirmed via split-window check (negative
in both halves independently: -0.32% and -0.23%).

![Maruti vs Nifty Auto indexed comparison](charts/chart2_indexed_comparison.png)

![Drawdown comparison](charts/chart4_drawdown.png)

Contributing context (reported, not proven causal): cautious Q4 FY26
guidance, a rating downgrade in early March 2026, delayed EV launch,
SUV market share loss. Note: the April 2026 US tariff announcement postdates
this drawdown and does not explain it.

## Charts
![Price with moving averages](charts/chart1_price_ma.png)
![Rolling volatility](charts/chart3_volatility.png)

Indexed comparison and drawdown charts are shown above alongside the findings they support.

## How to run
```bash
   pip install yfinance pandas numpy matplotlib
   python pull_data.py
   python analysis.py
   python make_charts.py
```
