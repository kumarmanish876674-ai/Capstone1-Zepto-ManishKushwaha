
## Analysis (my own words)
I used Claude to write the code, and I checked its output against the brief's numbers: 30,374 to 30,324 rows, 96 to 33 SKUs, 12 blanked, 254 blank, 4,332 weekly rows, 120 forecast rows, 360 backtest rows.
The model beats the no-uplift forecast mainly in festive weeks (MAPE 10.39% against 28.17%).
In D2 the AI draft was wrong in five ways, and I proved each with a number. One claim of mine was wrong: an entry error did not inflate Diwali week, so I dropped it.
Limits: the data is synthetic, each festival has two or three past occurrences, and the three new SKUs rest on n = 2 weeks.
