import pandas as pd

def load_weekly(path="data/weekly_demand.csv"):
    """Weekly demand table made in Part A (R1)."""
    return pd.read_csv(path)

def baseline(w, origin, week):
    """R2: mean weekly_units of non-festive weeks among
    weeks (week-12) to (week-1), only weeks <= origin.
    A SKU qualifies only if it has at least 4 such weeks.
    Returns a Series: sku_id -> baseline (qualifying SKUs only)."""
    last = min(week - 1, origin)
    h = w[(w.week_no >= week - 12) & (w.week_no <= last)
          & (w.is_festive_week == 0) & w.weekly_units.notna()]
    g = h.groupby("sku_id").weekly_units.agg(["mean", "count"])
    return g[g["count"] >= 4]["mean"]

def festive_multipliers(origin, w=None):
    """R3 + R4: for each (category, festival_label), the mean
    festive ratio over qualifying SKUs and festive weeks
    with week_no <= origin. Nothing after origin is used."""
    if w is None:
        w = load_weekly()
    sku = pd.read_csv("data/sku_master.csv")[["sku_id", "category"]]
    fest = w[(w.is_festive_week == 1) & (w.week_no <= origin)
             & w.weekly_units.notna()]
    rows = []
    for wk, g in fest.groupby("week_no"):
        b = baseline(w, origin, wk)
        g = g[g.sku_id.isin(b.index)].copy()
        g["ratio"] = g.weekly_units.values / b.loc[g.sku_id].values
        rows.append(g)
    r = pd.concat(rows).merge(sku, on="sku_id")
    return (r.groupby(["category", "festival_label"]).ratio
             .mean().rename("multiplier").reset_index())

def make_forecast(origin, w=None):
    """R5: for weeks origin+1 .. origin+4:
    forecast = baseline(for week origin+1) x multiplier
    (x 1 if no festival label). INR = units x price_inr."""
    if w is None:
        w = load_weekly()
    sku = pd.read_csv("data/sku_master.csv")[["sku_id", "category"]]
    cal = pd.read_csv("data/calendar.csv")
    weeks = (cal[cal.week_no.between(origin + 1, origin + 4)]
             [["week_no", "week_start", "festival_label"]]
             .drop_duplicates())
    b = baseline(w, origin, origin + 1).rename("baseline_units")
    price = (w[w.week_no <= origin].sort_values("week_no")
             .groupby("sku_id").price_inr.last())
    m = festive_multipliers(origin, w)
    out = (b.reset_index().merge(sku, on="sku_id")
            .merge(weeks, how="cross"))
    out = out.merge(m, on=["category", "festival_label"], how="left")
    out["multiplier"] = out["multiplier"].fillna(1.0)
    out["forecast_units"] = out.baseline_units * out.multiplier
    out["price_inr"] = out.sku_id.map(price)
    out["value_inr"] = out.forecast_units * out.price_inr
    cols = ["sku_id", "week_no", "week_start", "festival_label",
            "baseline_units", "multiplier", "forecast_units",
            "price_inr", "value_inr"]
    return out[cols].sort_values(["sku_id", "week_no"]).reset_index(drop=True)
