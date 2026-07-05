"""
Generates the four charts used in this analysis.
Run analysis.py first to produce data/merged_data.csv.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

df = pd.read_csv('data/merged_data.csv', parse_dates=['Date'])

plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'
plt.rcParams['font.size'] = 10

DD_START, DD_END = pd.Timestamp('2026-01-01'), pd.Timestamp('2026-03-30')

# Chart 1: Price with moving averages
fig, ax = plt.subplots(figsize=(11, 5.5))
ax.plot(df['Date'], df['Maruti'], color='#1a1a1a', linewidth=1.1, label='Maruti Close')
ax.plot(df['Date'], df['Maruti_MA50'], color='#d62728', linewidth=1, label='50-day MA')
ax.plot(df['Date'], df['Maruti_MA200'], color='#1f77b4', linewidth=1, label='200-day MA')
ax.axvspan(DD_START, DD_END, color='red', alpha=0.08, label='Jan-Mar 2026 drawdown')
ax.set_title('Maruti Suzuki (MARUTI.NS) - Price & Moving Averages, 2021-2026')
ax.set_ylabel('Price (Rs)')
ax.legend(loc='upper left', fontsize=8)
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
plt.tight_layout()
plt.savefig('charts/chart1_price_ma.png', dpi=150)
plt.close()

# Chart 2: Indexed comparison
fig, ax = plt.subplots(figsize=(11, 5.5))
ax.plot(df['Date'], df['Maruti_idx'], color='#1a1a1a', linewidth=1.1, label='Maruti (indexed)')
ax.plot(df['Date'], df['NiftyAuto_idx'], color='#ff7f0e', linewidth=1.1, label='Nifty Auto (indexed)')
ax.axvspan(DD_START, DD_END, color='red', alpha=0.08)
ax.set_title('Maruti vs Nifty Auto - Indexed to 100 (base: 2021-07-06)')
ax.set_ylabel('Indexed value (base = 100)')
ax.legend(loc='upper left', fontsize=8)
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
plt.tight_layout()
plt.savefig('charts/chart2_indexed_comparison.png', dpi=150)
plt.close()

# Chart 3: Rolling volatility
fig, ax = plt.subplots(figsize=(11, 5))
ax.plot(df['Date'], df['Maruti_vol21'], color='#1a1a1a', linewidth=1, label='Maruti volatility (21d, annualized)')
ax.plot(df['Date'], df['NiftyAuto_vol21'], color='#ff7f0e', linewidth=1, label='Nifty Auto volatility (21d, annualized)')
ax.axvspan(DD_START, DD_END, color='red', alpha=0.08)
ax.set_title('Rolling 21-Day Annualized Volatility')
ax.set_ylabel('Annualized volatility (%)')
ax.legend(loc='upper left', fontsize=8)
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
plt.tight_layout()
plt.savefig('charts/chart3_volatility.png', dpi=150)
plt.close()

# Chart 4: Drawdown comparison (recent window)
recent = df[df['Date'] >= '2025-06-01']
fig, ax = plt.subplots(figsize=(11, 5))
ax.fill_between(recent['Date'], recent['Maruti_drawdown'], 0, color='#d62728', alpha=0.3, label='Maruti drawdown')
ax.plot(recent['Date'], recent['Maruti_drawdown'], color='#d62728', linewidth=1)
ax.fill_between(recent['Date'], recent['NiftyAuto_drawdown'], 0, color='#1f77b4', alpha=0.25, label='Nifty Auto drawdown')
ax.plot(recent['Date'], recent['NiftyAuto_drawdown'], color='#1f77b4', linewidth=1)
ax.set_title('Drawdown from Rolling Peak - Maruti vs Nifty Auto (Jun 2025-Jul 2026)')
ax.set_ylabel('Drawdown from peak (%)')
ax.legend(loc='lower left', fontsize=8)
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('charts/chart4_drawdown.png', dpi=150)
plt.close()

print("Charts saved to charts/")