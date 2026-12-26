import numpy as np
import pandas as pd
from forecast import make_forecast, baseline, load_weekly

def ape(actual, forecast):
    """Absolute percentage error, in percent."""
    return abs(actual - forecast) / actual * 100

def run_backtest(origins=(94, 113, 134)):
    w = load_weekly()
    parts = []
    for o in origins:
        f = make_forecast(o, w)
        # no-uplift forecast = baseline alone
        f["noupl_units"] = f.baseline_units
        act = w[["sku_id", "week_no", "weekly_units"]].rename(
            columns={"weekly_units": "actual_units"})
        f = f.merge(act, on=["sku_id", "week_no"], how="left")
        f.insert(0, "origin", o)
        parts.append(f)
    bt = pd.concat(parts, ignore_index=True)
    sku = pd.read_csv("data/sku_master.csv")[["sku_id", "category"]]
    bt = bt.merge(sku, on="sku_id")
    bt["is_festive"] = bt.festival_label.notna().astype(int)
    bt["ape_model"] = ape(bt.actual_units, bt.forecast_units)
    bt["ape_noupl"] = ape(bt.actual_units, bt.noupl_units)
    return bt

if __name__ == "__main__":
    bt = run_backtest()
    bt.to_csv("outputs/backtest.csv", index=False)
    print("rows:", len(bt))
    print("origins:", sorted(bt.origin.unique()))
