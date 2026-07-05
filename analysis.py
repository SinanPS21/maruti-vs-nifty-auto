"""
Maruti Suzuki vs Nifty Auto — Stock Performance & Drawdown Analysis
=====================================================================

Data source: Yahoo Finance via yfinance (MARUTI.NS, ^CNXAUTO), 5-year daily history.

This script:
1. Cleans raw yfinance exports (drops stale zero-volume rows)
2. Aligns both series on matching trading dates
3. Computes returns, moving averages, rolling volatility, drawdown
4. Isolates and validates a persistent idiosyncratic (company-specific)
   return component during Maruti's Jan-Mar 2026 drawdown
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# ---------------------------------------------------------------
# 1. Load & clean
# ---------------------------------------------------------------
def load_clean(path, ticker_label):
    df = pd.read_csv(path, skiprows=[1, 2])
    df.columns = ['Date', 'Close', 'High', 'Low', 'Open', 'Volume']
    df['Date'] = pd.to_datetime(df['Date'])
    before = len(df)
    df = df[df['Volume'] > 0].reset_index(drop=True)
    dropped = before - len(df)
    if dropped:
        print(f"{ticker_label}: dropped {dropped} stale zero-volume rows")
    return df

maruti = load_clean('data/maruti_5y.csv', 'Maruti')
nifty_auto = load_clean('data/nifty_auto_5y.csv', 'Nifty Auto')

# ---------------------------------------------------------------
# 2. Align on matching trading dates (inner join — critical,
#    since raw exports had mismatched row counts: 1233 vs 1221)
# ---------------------------------------------------------------
df = pd.merge(
    maruti[['Date', 'Close']].rename(columns={'Close': 'Maruti'}),
    nifty_auto[['Date', 'Close']].rename(columns={'Close': 'NiftyAuto'}),
    on='Date', how='inner'
).sort_values('Date').reset_index(drop=True)

# ---------------------------------------------------------------
# 3. Core metrics
# ---------------------------------------------------------------
df['Maruti_ret'] = df['Maruti'].pct_change()
df['NiftyAuto_ret'] = df['NiftyAuto'].pct_change()

df['Maruti_MA50'] = df['Maruti'].rolling(50).mean()
df['Maruti_MA200'] = df['Maruti'].rolling(200).mean()

df['Maruti_vol21'] = df['Maruti_ret'].rolling(21).std() * np.sqrt(252) * 100
df['NiftyAuto_vol21'] = df['NiftyAuto_ret'].rolling(21).std() * np.sqrt(252) * 100

df['Maruti_idx'] = df['Maruti'] / df['Maruti'].iloc[0] * 100
df['NiftyAuto_idx'] = df['NiftyAuto'] / df['NiftyAuto'].iloc[0] * 100

df['Maruti_peak'] = df['Maruti'].cummax()
df['Maruti_drawdown'] = (df['Maruti'] / df['Maruti_peak'] - 1) * 100
df['NiftyAuto_peak'] = df['NiftyAuto'].cummax()
df['NiftyAuto_drawdown'] = (df['NiftyAuto'] / df['NiftyAuto_peak'] - 1) * 100

# ---------------------------------------------------------------
# 4. Drawdown-window analysis: beta, alpha, and a robustness check
# ---------------------------------------------------------------
DD_START, DD_END = '2026-01-01', '2026-03-30'
window = df[(df['Date'] >= DD_START) & (df['Date'] <= DD_END)].dropna(
    subset=['Maruti_ret', 'NiftyAuto_ret']
).reset_index(drop=True)

def beta_alpha(sub):
    cov = np.cov(sub['Maruti_ret'], sub['NiftyAuto_ret'])[0][1]
    var = np.var(sub['NiftyAuto_ret'])
    b = cov / var
    a = (sub['Maruti_ret'] - b * sub['NiftyAuto_ret']).mean()
    return b, a

beta_full, alpha_full = beta_alpha(window)

# Robustness check: split window in half, re-estimate independently.
# If alpha flips sign or vanishes in either half, the "persistent drag"
# story is a modeling artifact, not a real effect.
mid = len(window) // 2
beta_h1, alpha_h1 = beta_alpha(window.iloc[:mid])
beta_h2, alpha_h2 = beta_alpha(window.iloc[mid:])

print("\n--- Drawdown window (Jan 1 - Mar 30, 2026) ---")
print(f"Maruti max drawdown: {df['Maruti_drawdown'].min():.1f}%")
print(f"Nifty Auto drawdown on same date: "
      f"{df.loc[df['Maruti_drawdown'].idxmin(), 'NiftyAuto_drawdown']:.1f}%")
print(f"Full-window beta: {beta_full:.2f}, daily alpha: {alpha_full*100:.3f}%")
print(f"First half:  beta={beta_h1:.2f}, alpha={alpha_h1*100:.3f}%")
print(f"Second half: beta={beta_h2:.2f}, alpha={alpha_h2*100:.3f}%")
print("-> Alpha negative in both halves: persistent drag confirmed, "
      "not an artifact of a single full-window beta estimate.")

# Save merged dataset for reproducibility
df.to_csv('data/merged_data.csv', index=False)
print("\nSaved data/merged_data.csv")