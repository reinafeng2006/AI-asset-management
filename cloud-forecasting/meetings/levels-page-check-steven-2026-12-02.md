# Levels page (real data) and meter fix: Steven's check, 2 Dec 2026

Checked: `25740a3` ("F1: levels page on real data") and `02b02a8` (David's meter fix), both on `claude/epic-curie-tkkfp5`. This check was done after the first look (`4ed2f8e`), so values were read.

## Carbon half of the levels page: passes

1. **Data.** `python checks/export_levels_page.py` prints "50 runs recomputed, all equal to the committed rows". Its JSON equals the `DATA` embedded in `meetings/levels-real-2026-12-03.html`.
2. **Hourly intensity (`ciUTC`).** I built it independently from `data/carbon/profiles.csv`: weekday profile, local hour = UTC − 5 for ERCOT and UTC − 4 for PJM. It equals the page's on all 24 hours for both grids.
   - Both test days start at 00:00 UTC.
   - The local days they touch (14–16 May 2024) are all weekdays, so the weekday profile is the right one.
3. **Hourly kWh and kg per run.**
   - The page's `hour_kwh` equals `results/runs_shaped_hourly.csv` (main runs) or `results/runs_hourly.csv` (single-margin check) for all 50 runs.
   - The page's kg equals both my own join and `f1_analysis.run_carbon` on 100 of 100 run × grid values. Differences are at most 0.005 kg (rounding to 2 decimals).
4. **Dirtiest 6 hours.** There is no tie at the 6th hour on either grid, so the page's top-6 rule and the analysis's tie-splitting rule pick the same hours.
   - ERCOT: UTC 0–3 and 11–12 (local 19:00–22:00 and 06:00–07:00).
   - PJM: UTC 21–23 and 0–2 (local 17:00–22:00).
5. **Headline share.** I recomputed the page's share for every step it can show and compared it with the committed `dirtiest_share_azure_chat_c0.1.csv` rows. 24 of 24 agree in `f1_shaped` and `f1`, worst difference 0.00 points.
   - 15 May, LightGBM, follows the day, 95→99%, ERCOT: **41.8 kg, 28%**, as quoted.
   - Copy-yesterday gives 54.0 kg / 27%, and Chronos-2 gives 44.0 kg / 28%.
6. **Drawing.** The right axis (260–380 kg/MWh) holds every intensity: ERCOT 270–364, PJM 331–368.
   - No step has an hour where idle kWh falls, so no negative extra carbon is hidden by the bars.
   - Two steps have no extra kWh at all. The page then shows its "no more idle electricity" sentence, which is correct.

## Meter fix `02b02a8` (non-author check, D95 #22): passes

- `Meter.__exit__` now catches both failure modes:
  - a `stop()` that leaves no `final_emissions_data` (CodeCarbon's `@suppress`)
  - a `stop()` that raises
- In both cases CPU/RAM stay `None` and a warning with the reason is added. `energy_rows` then stops with `MissingEnergy` (R27, R34). Nothing is invented or retried.
- `test_runner`: 30 of 30 pass here (Python 3.13). With the old `runner.py`, 2 of the 3 new `MeterStopTests` error, so the tests catch the bug.
- Minor, no change needed: if a real `stop()` raised, CodeCarbon's sampling thread might keep running until the process ends. In practice `@suppress` means it does not raise; the run stops anyway.

## AI-79 (single runs on top, result in the grid)

Agree. Two presentation suggestions:

1. **Label the carbon headline as one run.** For example: "one run: 15 May, LightGBM". Then give the result next to it, from the like days in `f1_shaped`.
   - On ERCOT, the 90→95% and 95→99% steps (the measurable ones in the main result) put 27–29% of the extra carbon in the 6 dirtiest hours. That is barely above the 25% even-spread share, so the 28% headline is typical.
   - On PJM the share is 19–23%, below 25%. Say this rather than letting the ERCOT example stand for both grids.
2. **Show local time on the carbon panel's axis, or say it aloud.** On the UTC clock, the dirtiest hours look like "midnight to 3 a.m.", but they are the 7–10 p.m. local evening peak.
