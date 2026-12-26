# E3 (b), (c), (d): cold-start SKUs (SKU031 to SKU033)
import numpy as np
import pandas as pd
from forecast import festive_multipliers, load_weekly
from backtest import ape

w = load_weekly()
sku = pd.read_csv("data/sku_master.csv")[["sku_id", "category"]]
cal = pd.read_csv("data/calendar.csv")
cold = pd.read_csv("data/cold_start_list.csv").sku_id.tolist()
mult = festive_multipliers(144, w)

# (b) own baseline from own non-festive weeks (weeks 133-144)
h = w[(w.sku_id.isin(cold)) & (w.week_no.between(133, 144))
      & (w.is_festive_week == 0) & w.weekly_units.notna()]
g = h.groupby("sku_id").weekly_units.agg(["mean", "std", "count"])
g.columns = ["baseline_units", "sd", "n_weeks"]

weeks = (cal[cal.week_no.between(145, 148)]
         [["week_no", "festival_label"]].drop_duplicates())
price = w.groupby("sku_id").price_inr.last()

out = (g.reset_index().merge(sku, on="sku_id")
        .merge(weeks, how="cross"))
out = out.merge(mult, on=["category", "festival_label"], how="left")
out["multiplier"] = out["multiplier"].fillna(1.0)
out["forecast_units"] = out.baseline_units * out.multiplier
out["price_inr"] = out.sku_id.map(price)
out["value_inr"] = out.forecast_units * out.price_inr
cols = ["sku_id", "week_no", "festival_label", "n_weeks", "baseline_units",
        "multiplier", "forecast_units", "price_inr", "value_inr"]
out[cols].sort_values(["sku_id", "week_no"]).to_csv(
    "outputs/forecast_cold_start.csv", index=False)
print("E3(b) rows:", len(out), " INR total:", round(out.value_inr.sum()))

# (c) reality check on Navratri weeks 143 and 144
chk = w[(w.sku_id.isin(cold)) & (w.week_no.isin([143, 144]))].merge(sku, on="sku_id")
chk = chk.merge(g.reset_index()[["sku_id", "baseline_units"]], on="sku_id")
chk = chk.merge(mult[mult.festival_label == "Navratri"], on="category")
chk["predicted"] = chk.baseline_units * chk.multiplier
chk["ape"] = ape(chk.weekly_units, chk.predicted)
print("\nE3(c)")
print(chk[["sku_id", "week_no", "weekly_units", "predicted", "ape"]].round(1))

# (d) interval = baseline +/- 1.96 * SD / sqrt(n)
g["lower"] = g.baseline_units - 1.96 * g.sd / np.sqrt(g.n_weeks)
g["upper"] = g.baseline_units + 1.96 * g.sd / np.sqrt(g.n_weeks)
print("\nE3(d)")
print(g.round(2))
