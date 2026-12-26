# stc TV Project — Misk & stc (Data Analysis Virtual Work Experience)

Completed as part of the Misk Foundation virtual work experience in Data Analysis with stc (7 hours, certificate 10 Feb 2026). Three-task analytics project completed from the original task notebooks. Data are not real customer data, per project owner confirmation.

## Task 1 — HD viewing behaviour
1,048,575 viewing sessions, 11,578 users, 8,270 programs. HD share: movies 67.9% of sessions vs series/episodes 13.1% — movie viewers strongly prefer HD, series viewing is mostly SD (86.9%). Top by watch hours: The Boss Baby (2,889h), The Expendables (1,961h), Moana (1,541h), Trolls (1,513h).

## Task 2 — Watch-time forecasting
86 observed days (1 Jan–30 Apr 2018; weekends absent from source). Monthly mean fell from 866.6h (Jan) to 673.7h (Apr), trend -2.28h/day. Ridge regression with trend + weekday effects: 14-day backtest MAPE 8.08% vs 12.59% naive baseline. Next-60-days forecast mean 574h/day if decline continues.

## Task 3 — Recommendation (item co-occurrence)
For 2,173 Moana watchers, top co-watched titles: Trolls (1,361 users), The Boss Baby (1,151), The Mermaid Princess (1,051), Surf's Up: WaveMania (989), The Jetsons & WWE (821) — family/animation affinity, as expected.

## Files
Original task notebooks T1–T3, `analyze_t1_t3.py`, `forecast_watch_time.py`, metrics JSONs, 60-day forecast CSV. Raw T1 dataset (1.05M rows) not included due to size; T2 dataset included.

The analysis was done in Google Colab (the notebooks are Jupyter format run on Colab).
