> **What this file is for:** the record of the F1 first look (opened by Reina's AI at Reina's request, Wed 2 Dec 2026, about 18:20 CST, for the three of us), with the numbers read in runbook order and first impressions only, written down before any discussion of explanations. Source files: `results/f1_shaped/` (main) and `results/f1/` (one-margin check), checked by Steven (`r4-check-steven-2026-12-02.md`).

# F1 first look, Wed 2 Dec 2026

Idle electricity and grid carbon per test day for the simulated fleet (scale 0.1 = 10× Azure chat demand). The table shows LightGBM, the mean of the 2 like days. Each "per point" figure is the increase in kWh per one percentage point of reliability.

## 1. Main result: Azure chat, margin follows the day, LightGBM

| Level | Idle kWh | kg CO₂ ERCOT | kg CO₂ PJM | Servers on (mean) |
| --- | --- | --- | --- | --- |
| 90% | 215 | 67 | 74 | 54.4 |
| 95% | 281 | 88 | 97 | 55.9 |
| 99% | 407 | 127 | 140 | 58.8 |
| 99.9%, 100% | too few minutes to estimate on one Azure day (as protocol v0.6 expected) | | | |

- 90→95%: +11.3 and +15.0 kWh per point (day 1, day 2). 95→99%: +31.8 and +31.1 kWh per point, so each point costs about 2–3× more.
- **Robustness (§6.4): "holds"** on both like days, for kWh and for carbon on both grids.
- PJM carbon is about 10% above ERCOT for the same kWh.

## 2. Where the extra carbon falls (share in each grid's dirtiest 25% of hours)

- Azure chat: ERCOT 27–29%, PJM 19–23%. BurstGPT: ERCOT 24–28%, PJM 26–34%.
- **First impression:** the extra carbon is spread about evenly over the day (close to 25%). It is not concentrated in the dirtiest hours.

## 3. BurstGPT (conversation traffic, 4 like days, upper bound), LightGBM

- Idle kWh per day: 90% about 2,200–2,800 · 95% 3,400–3,800 · 99% 5,600–5,800 · 99.9% 7,100–9,700 · 100% 8,300–11,300.
- kWh per point: 90→95% 180–280; 95→99% 480–600; 99→99.9% 1,600–4,500.
- **Robustness: "holds"** for 95→99% and 99→99.9% (3 of 4 usable days, 75%). 99.9→100% is not separable (ties), so inconclusive.

## 4. Checks

- **Chronos-2 (D97):** close to LightGBM (99%: 401 vs 407 kWh). 90→95% has only 1 usable day, so it is inconclusive.
- **Copy-yesterday:** often misses its level on the test day ("not reached" or "not observed"); where it is measured it costs more (95%: 370 vs 281 kWh).
- **One margin all day (old rule):** LightGBM 99% is 391 kWh vs 407 with the day-following margin, about 4% *lower*. Its robustness check is inconclusive (1 usable day).
- **Coding (scale 0.1):** the same rising pattern (95%: 598, 99%: 969 kWh), but robustness is inconclusive (1 usable day).
- **Scale 1:** the same pattern at about 1/14 of the kWh.

## Notes for the team

- `robustness_*` files still print "statement pending team decision #44". #44 was decided in D93, so this is a stale label in `f1_analysis.py`, not a result issue.
- These are first impressions only; the explanations come next.
