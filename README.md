# Zepto SKU-level demand forecast (Diwali 2025)

All sales data is synthetic, produced by generate_data.py. It is not Zepto data. Money is in INR.

## Run order
1. python generate_data.py
2. python clean_data.py
3. python run_sql.py sql/01_weekly_demand.sql data/weekly_demand.csv
4. python -c "from forecast import make_forecast; make_forecast(144).to_csv('outputs/forecast_next4w.csv', index=False)"
5. python backtest.py
6. python run_sql.py sql/03_cold_start.sql data/cold_start_list.csv
7. python cold_start.py
8. python run_sql.py sql/02_rank_forecast.sql data/rank_forecast.csv
9. python analysis_c.py

## A3: Data-quality log
Pasted output of clean_data.py:

| Rule | Rows after | Distinct sku_id | Rows affected | Check that proves the fix |
|---|---|---|---|---|
| Start | 30,374 | 96 | - | - |
| 1 Drop exact duplicates | 30,324 | 96 | 50 removed | 30,374 - 30,324 = 50 |
| 2 Strip and uppercase sku_id | 30,324 | 33 | sku_id values changed | distinct sku_id 96 to 33 |
| 3 selling_price text to price_inr | 30,324 | 33 | all rows | column is whole numbers, no text |
| 4 units_sold above 1,000 set blank | 30,324 | 33 | 12 blanked | script printed 12 |
| 5 other blanks stay blank | 30,324 | 33 | 0 changed | total blank units_sold = 254 |

weekly_demand.csv has 4,332 rows.

Blank units_sold:
- Do I need this column? Yes, it is the demand being forecast.
- What does a blank mean? Sales were not recorded. It is not zero.
- Would filling it invent information? Yes. Filling with 0 would invent sales of zero, so blanks stay blank and R1 averages only non-blank days.

## B2: Forecast at origin 144
outputs/forecast_next4w.csv has 120 rows (30 SKUs x 4 weeks). Week 147 is labelled Diwali. Cold-start SKUs left out: SKU031, SKU032, SKU033.

| week_no | festival_label | units | INR |
|---|---|---|---|
| 145 | none | 17,604 | 6,908,891 |
| 146 | Diwali run-up | 23,751 | 9,592,995 |
| 147 | Diwali | 29,852 | 12,222,899 |
| 148 | Post-Diwali | 16,501 | 6,245,979 |

4-week total: 87,707 units, INR 34,970,763.

Note: lower_units and upper_units in forecast_next4w.csv were added by a notebook cell (C3), not by a script in this repo. Assumption: the band formula in C3 below reproduces them.

## B3: Top 3 SKUs per category by 4-week INR (sql/02_rank_forecast.sql)

| category | rank | sku_id | sku_name | value_inr | share_pct |
|---|---|---|---|---|---|
| Beverages | 1 | SKU025 | Rose Sharbat 750ml | 1,009,205 | 30.5 |
| Beverages | 2 | SKU024 | Coconut Water 200ml | 860,389 | 26.0 |
| Beverages | 3 | SKU022 | Filter Coffee 250g | 760,681 | 23.0 |
| Diyas & Decor | 1 | SKU012 | Rangoli Colour Set | 1,070,670 | 37.1 |
| Diyas & Decor | 2 | SKU011 | Clay Diya Pack of 12 | 878,183 | 30.4 |
| Diyas & Decor | 3 | SKU015 | Torana Door Hanging | 363,876 | 12.6 |
| Dry Fruits | 1 | SKU006 | Almonds 500g | 1,938,768 | 24.5 |
| Dry Fruits | 2 | SKU007 | Cashews 500g | 1,894,293 | 23.9 |
| Dry Fruits | 3 | SKU008 | Raisins 500g | 1,609,152 | 20.3 |
| Snacks | 1 | SKU016 | Namkeen Mix 400g | 1,119,986 | 36.6 |
| Snacks | 2 | SKU020 | Masala Peanuts 200g | 591,581 | 19.4 |
| Snacks | 3 | SKU018 | Chakli 250g | 475,725 | 15.6 |
| Staples | 1 | SKU029 | Sugar 1kg | 3,449,487 | 28.4 |
| Staples | 2 | SKU026 | Sunflower Oil 1L | 2,982,038 | 24.6 |
| Staples | 3 | SKU030 | Ghee 500ml | 2,794,611 | 23.0 |
| Sweets | 1 | SKU005 | Rasgulla Tin 1kg | 1,582,579 | 27.9 |
| Sweets | 2 | SKU004 | Motichoor Ladoo 500g | 1,273,620 | 22.5 |
| Sweets | 3 | SKU002 | Soan Papdi 500g | 1,254,076 | 22.1 |

## C2: Accuracy tables (MAPE, %)
Overall: model 8.81, no-uplift 16.22. The uplift roughly halves the error.

| weeks | model | no-uplift |
|---|---|---|
| festive | 10.39 | 28.17 |
| non-festive | 7.69 | 7.69 |

In festive weeks the model cuts error from 28.17% to 10.39%; in non-festive weeks the two are equal because the multiplier is 1.

| category | model | no-uplift |
|---|---|---|
| Beverages | 7.93 | 11.05 |
| Diyas & Decor | 10.07 | 20.11 |
| Dry Fruits | 10.10 | 18.59 |
| Snacks | 8.70 | 16.27 |
| Staples | 8.17 | 9.21 |
| Sweets | 7.92 | 22.10 |

The uplift helps most in Sweets and Diyas & Decor, and least in Staples, which have little festive swing.

## C3: Accuracy band
Relative error e = (actual - forecast) / forecast over 360 rows: mean mu = 0.0192, s = 0.1115.
- Within mu +/- 1 s: 66.9% (empirical rule 68%)
- Within mu +/- 2 s: 96.9% (empirical rule 95%)
- Actuals inside the band: 96.7%

Verdict: the errors are close to the empirical rule, and the band covers about 97% of backtest actuals, so it can be used for ordering.

Assumption: the three backtest origins are representative of the Diwali weeks, which are rarer.

## E2: Model card

**What is forecast.** Weekly units and INR value for 30 core SKUs of one Mumbai dark-store cluster, weeks 145 to 148 (6 Oct to 2 Nov 2025), origin 144.

**Data.** Synthetic daily sales, 2 Jan 2023 to 5 Oct 2025 (144 weeks). Not Zepto data.

**Method.**
1. Clean daily data (A1), build weekly units (R1).
2. Baseline = mean of non-festive weeks in the last 12 weeks, at least 4 weeks needed (R2).
3. Multiplier = mean festive ratio by category and festival, using weeks up to the origin only (R3, R4).
4. Forecast = baseline x multiplier, INR = units x price (R5).
5. Band from backtest errors at origins 94, 113 and 134.

**Accuracy (C2, C3).** MAPE: model 8.81%, no-uplift 16.22%. Festive weeks: 10.39% vs 28.17%. Non-festive weeks: 7.69% for both. Relative error mean 0.0192, s 0.1115. Within 1 s: 66.9% (rule 68%); within 2 s: 96.9% (rule 95%). Actuals inside the band: 96.7%.

**Drift risks.**
1. Base level shifts. Watch: latest 4 weeks average ape. Re-fit if above 13.2% (1.5 x 8.81%).
2. Festival response changes. Watch: festive-week ape. Re-fit if above 15.6% (1.5 x 10.39%).
3. Band stops covering. Watch: share of actuals inside the band over the last 12 weeks. Re-fit if below 90%.

**Limitations.**
1. Data is synthetic.
2. Each festival has only two or three past occurrences, so multipliers are uncertain.
3. Three new SKUs are forecast separately from only 2 non-festive weeks; their intervals are optimistic.

## E3: Cold-start SKUs (SKU031 to SKU033)
(a) sql/03_cold_start.sql lists the three SKUs, each with n_weeks = 2.
(b) outputs/forecast_cold_start.csv has 12 rows. INR total: 4,043,766 (kept separate from the cluster figure).

(c) Navratri check, weeks 143 and 144 (ape %):

| sku_id | week 143 | week 144 |
|---|---|---|
| SKU031 | 13.7 | 6.5 |
| SKU032 | 21.6 | 20.3 |
| SKU033 | 17.5 | 8.8 |

The Navratri multipliers already include these two weeks, so this check is easy and not a true out-of-sample test.

(d) Intervals, baseline +/- 1.96 x SD / sqrt(n):
- SKU031: 530.68 to 695.32
- SKU032: 388.88 to 622.12
- SKU033: 244.72 to 364.28

SKU031 to SKU033 each rest on n = 2 non-festive weeks, against up to 12 for the 30 main SKUs, so trust them much less. With n = 2, a t-multiplier (12.71 rather than 1.96) would make each interval about 6.5 times wider, so these intervals are optimistic.

## Repository files
**Code**
- generate_data.py: supplied script, writes the raw CSVs in data/ (unchanged)
- run_sql.py: supplied script, runs a .sql file on the CSVs in SQLite (unchanged)
- clean_data.py: A1, applies the five cleaning rules, writes data/clean_daily_sales.csv
- forecast.py: B1, baseline, festive_multipliers and make_forecast
- backtest.py: C1, runs the forecast at origins 94, 113, 134, writes outputs/backtest.csv
- cold_start.py: E3, forecast, Navratri check and intervals for SKU031 to SKU033
- analysis_c.py: C2 and C3, prints accuracy tables and the band

**SQL (sql/)**
- 01_weekly_demand.sql: A2, weekly units per SKU
- 02_rank_forecast.sql: B3, top 3 SKUs per category
- 03_cold_start.sql: E3a, SKUs with fewer than 4 non-festive weeks
- draft_original.sql, draft_corrected.sql: D2, the AI draft and my corrected query

**Data (data/)**
- raw_daily_sales.csv, sku_master.csv, calendar.csv: made by generate_data.py
- clean_daily_sales.csv: after A1
- weekly_demand.csv: after A2 (4,332 rows)
- cold_start_list.csv, rank_forecast.csv: results of the E3a and B3 queries

**Outputs (outputs/)**
- forecast_next4w.csv: B2, 120 rows, with lower_units and upper_units (C3)
- backtest.csv: C1, 360 rows
- forecast_cold_start.csv: E3b, 12 rows

**Text**
- docs/decision_memo.md: E1
- ai/prompt_library.md: D1 and D3
- ai/draft_audit.md: D2
- AI_LOG.md: E4
