# Prompt library

## D1: Prompt for the multiplier step (R2, R3, R4)

**Task**
Write pandas code that computes the festive multiplier of each (category, festival_label) pair for a given forecast origin O.

**Context**
Table weekly_demand (data/weekly_demand.csv):
- sku_id (text), week_no (integer), week_start (text, YYYY-MM-DD), is_festive_week (integer, 0 or 1), festival_label (text, NULL when non-festive), weekly_units (real, may be NULL), price_inr (integer)

Table sku_master (data/sku_master.csv):
- sku_id (text), sku_name (text), category (text), launch_date (text, YYYY-MM-DD)

**Constraints**
- R2 baseline of a SKU for week W: mean weekly_units of its non-festive weeks (is_festive_week = 0) among weeks W-12 to W-1. The SKU qualifies only if it has at least 4 such weeks; otherwise leave it out.
- R3 festive ratio: for a festive week W of a qualifying SKU, weekly_units of W divided by the baseline for W.
- R4 multiplier: mean R3 ratio over all qualifying SKUs of the category and all festive weeks with that label and week_no <= O. Use nothing after O.
- Filter non-festive weeks with is_festive_week = 0, never with festival_label = ''.
- Do not fill blank weekly_units with 0.
- Use only the columns listed. List assumptions instead of guessing.

**Format**
Return one Python function festive_multipliers(origin) that returns a table with columns category, festival_label, multiplier. After the code, list your assumptions as a numbered list.

---

## D3: Library entry

**Name:** Festive uplift SQL check

**Use When:** You ask an AI assistant for an uplift query (festival week units divided by a non-festive baseline) by category or SKU.

**Inputs:** {festival_label}, {year}, {baseline_weeks}, {table_names}

**Prompt:**
Write SQL that gives, for each category, the uplift of the {festival_label} week of {year}: that week's units divided by the average weekly units of the
