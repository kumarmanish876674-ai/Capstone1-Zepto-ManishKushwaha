# C2 and C3: accuracy tables and accuracy band (read only, prints results)
import pandas as pd

bt = pd.read_csv("outputs/backtest.csv")

print("C2 overall MAPE")
print(bt[["ape_model", "ape_noupl"]].mean().round(2))

print("\nC2 festive (1) vs non-festive (0)")
print(bt.groupby("is_festive")[["ape_model", "ape_noupl"]].mean().round(2))

print("\nC2 by category")
print(bt.groupby("category")[["ape_model", "ape_noupl"]].mean().round(2))

e = (bt.actual_units - bt.forecast_units) / bt.forecast_units
mu, s = e.mean(), e.std()
print("\nC3 mu =", round(mu, 4), " s =", round(s, 4))
print("within mu +/- 1s:", round(((e >= mu - s) & (e <= mu + s)).mean() * 100, 1), "% (rule 68%)")
print("within mu +/- 2s:", round(((e >= mu - 2 * s) & (e <= mu + 2 * s)).mean() * 100, 1), "% (rule 95%)")
lo = bt.forecast_units * (1 + mu - 1.96 * s)
hi = bt.forecast_units * (1 + mu + 1.96 * s)
print("actuals inside band:", round(((bt.actual_units >= lo) & (bt.actual_units <= hi)).mean() * 100, 1), "%")

f = pd.read_csv("outputs/forecast_next4w.csv")
print("\nforecast_next4w columns:", list(f.columns), " rows:", len(f))
