import yfinance as yf

START = "2021-07-05"
END = "2026-07-04"

maruti = yf.download("MARUTI.NS", start=START, end=END, interval="1d")
maruti.to_csv("data/maruti_5y.csv")
print(f"Maruti rows: {len(maruti)}")

nifty_auto = yf.download("^CNXAUTO", start=START, end=END, interval="1d")
nifty_auto.to_csv("data/nifty_auto_5y.csv")
print(f"Nifty Auto rows: {len(nifty_auto)}")

if len(nifty_auto) == 0:
    print("WARNING: ^CNXAUTO failed. Verify ticker on finance.yahoo.com.")