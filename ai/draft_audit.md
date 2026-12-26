# D2: Audit of the AI draft

Draft run on raw tables (file: sql/draft_original.sql). Corrected query: sql/draft_corrected.sql.

## Defects found

| # | Defect | Proof | Fix |
|---|--------|-------|-----|
| 1 | Wrong week: uses week_no 95, which is "Diwali run-up". Diwali 2024 is week 96 (28 Oct 2024) | calendar.csv: week 95 = 2024-10-21 "Diwali run-up", week 96 = 2024-10-28 "Diwali" | WHERE week_no = 96 |
| 2 | Festive weeks in the base: weeks 83-94 include festive weeks 86, 88, 92, 93 | calendar.csv labels for weeks 86 (Raksha Bandhan), 88 (Ganesh Chaturthi), 92 and 93 (Navratri) | Keep only is_festive_week = 0 in the base |
| 3 | sku_id mismatch on raw table: INNER JOIN silently drops rows | 2,149 raw rows have sku_id not in sku_master (lower case or trailing space) | Use cleaned table (weekly_demand) |
| 4 | Duplicates in raw table are counted twice | raw 30,374 rows vs clean 30,324 rows (50 duplicates) | Use cleaned table |
| 5 | Entry error (units_sold > 1000) inside the base | 12 raw rows above 1,000; one (SKU012, 4,347 units, week 91) lies in the draft base weeks 83-94 | Blank it (cleaning rule 4) |

Note: the draft's 12-week window should be the 12 weeks before Diwali (weeks 84-95), not 83-94. Fixed in the corrected query.

Note on blanks: raw has 242 blank units_sold. SUM over days treats a blank day as missing sales, so category totals are understated. weekly_demand uses R1 (7 x average of non-blank days).

## Choice made by me (not asked in the brief)

The corrected query keeps only SKUs launched on 2023-01-02, so the three SKUs launched on 8 Sep 2025 do not change the category totals. Assumption: this is the cleaner comparison for 2024.

## Before and after (uplift by category)

| category | draft (raw) | corrected (clean) |
|---|---|---|
| Beverages | 1.12 | 1.17 |
| Diyas & Decor | 1.49 | 3.22 |
| Dry Fruits | 1.64 | 2.27 |
| Snacks | 1.36 | 1.85 |
| Staples | 1.02 | 1.27 |
| Sweets | 1.48 | 2.46 |

## Why the values differ

The
