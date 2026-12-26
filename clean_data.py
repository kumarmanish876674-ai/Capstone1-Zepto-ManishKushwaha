import pandas as pd

df = pd.read_csv("data/raw_daily_sales.csv")

def show(step):
    print(f"{step}: rows={len(df)}, distinct sku_id={df.sku_id.nunique()}")

show("Start")

df = df.drop_duplicates()
show("Rule 1 (drop duplicates)")

df["sku_id"] = df["sku_id"].str.strip().str.upper()
show("Rule 2 (clean sku_id)")

df["price_inr"] = (
    df["selling_price"].astype(str)
    .str.replace(r"[^0-9]", "", regex=True)
    .astype(int)
)
df = df.drop(columns="selling_price")
show("Rule 3 (price_inr)")

bad = df["units_sold"] > 1000
print("Blanked by rule 4:", bad.sum())
df.loc[bad, "units_sold"] = float("nan")
show("Rule 4 (entry errors)")

print("Total blank units_sold:", df["units_sold"].isna().sum())
show("Rule 5 (blanks kept)")

df[["sale_date", "sku_id", "units_sold", "price_inr"]].to_csv(
    "data/clean_daily_sales.csv", index=False)
