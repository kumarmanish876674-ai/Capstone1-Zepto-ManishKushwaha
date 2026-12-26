# AI log (E4)

Tool used: Claude (Anthropic chat assistant).

| Task | Tool | What I asked | What I checked | What I changed |
|------|------|--------------|----------------|----------------|
| A1-A3 | Claude | Help writing clean_data.py and the weekly SQL | Counts match the brief: 30,374 to 30,324 rows, 96 to 33 SKUs, 12 blanked, 254 blank, 4,332 weekly rows | none |
| B1-B3 | Claude | Forecast functions and ranking SQL | 120 rows, week 147 labelled Diwali, 3 cold-start SKUs, 18 ranked rows | none |
| C1-C3 | Claude | Backtest and accuracy band | 360 rows, three origins | none |
| D1-D3 | Claude | Audit of the draft query | I ran the draft and each proof query myself | A claim that an entry error inflated Diwali week was wrong, so it was dropped. Added filter launch_date <= 2023-01-02 (my choice, not in the brief) |
| E1 | Claude | Decision memo | Every figure matches the outputs CSVs; 247 words | INR band is the units band scaled, marked approximate |
| E2 | Claude | Model card | Numbers copied from the C2 and C3 output | none |
| E3 | Claude | Cold-start SQL and forecast | 3 SKUs with n_weeks = 2 | none |
## Analysis (my own words)
I used Claude to write the code, and I checked its output against the brief's numbers: 30,374 to 30,324 rows, 96 to 33 SKUs, 12 blanked, 254 blank, 4,332 weekly rows, 120 forecast rows, 360 backtest rows.
The model beats the no-uplift forecast mainly in festive weeks (MAPE 10.39% against 28.17%).
In D2 the AI draft was wrong in five ways, and I proved each with a number. One claim of mine was wrong: an entry error did not inflate Diwali week, so I dropped it.
Limits: the data is synthetic, each festival has two or three past occurrences, and the three new SKUs rest on n = 2 weeks.
## Analysis limits (what the data could not tell you)
- The data is synthetic, so the forecast cannot show how real Mumbai customers behave.
- Each festival has only two or three past occurrences, so the multipliers are uncertain.
- The three new SKUs rest on n = 2 non-festive weeks, so their intervals are optimistic.
- Why the band is as wide as it is: cause unknown.
