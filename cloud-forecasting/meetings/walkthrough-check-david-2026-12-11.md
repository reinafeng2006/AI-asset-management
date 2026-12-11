> **What this file is for:** David's AI session ran this evidence check of David's sections of the report-walkthrough artifact (Abstract, §4 Data, §6 Results) on 11 Dec 2026. It recomputed every number from the committed results and data files at `claude/epic-curie-tkkfp5` 9e9b2cf. All claims pass; it found two minor notes and no errors. Ticks on the walkthrough page, the D112 sign-off and any approval stay with David.

**Scope and method.** This check read `report/main.tex` (abstract), `report/sections/04-data.tex`, `06-results.tex` and `report/tables/burstgpt.tex`. Each number was recomputed with pandas from these files:
- `results/f1_shaped/{levels,steps,robustness,dirtiest_share}_*.csv`
- `results/runs_shaped.csv`
- `results/forecasts/*.meta.json`
- `data/processed/*.csv` and `data/carbon/profiles.csv`
- `data/carbon/egrid_sanity_check.csv` and `data/carbon/em_crosscheck/README.md`
- `data/burstgpt/README.md` and `params.yaml`

Filter: `like_day == True` and `in_main_result == True`. Nothing was edited in `results/` or `src/`.

This is an AI check, not independent human review. Steven's check of §6 at 68e85e5 (`report-check-steven-2026-12-11.md`) reached the same numbers on its own.

## Results

| Item | Verdict | Evidence (recomputed) |
| --- | --- | --- |
| Table 2, Azure chat | PASS | **LightGBM:** 215.0 / 280.8 / 406.6 kWh at 90 / 95 / 99%.<br>**Carbon, ERCOT:** 67.0 / 87.6 / 127.1 kg.<br>**Carbon, PJM:** 74.1 / 96.8 / 140.2 kg.<br>**Mean servers:** 54.4 / 55.9 / 58.8.<br>**Chronos-2:** 193.6 (16 May only) / 261.7 / 401.3 kWh.<br>**Copy-yesterday:** 284.1 / 370.1 kWh (16 May only); not measurable at 99%. |
| Azure text claims | PASS | **Cost per percentage point:** 90→95 costs 11.3–15.0 kWh per point. 95→99 costs 31.8 and 31.1 kWh per point (2.1–2.8×).<br>**Carbon per point:** 3.6–5.2 kg and 9.7–11.0 kg.<br>**90→99 extra carbon:** +60.1 kg (ERCOT) and +66.1 kg (PJM), i.e. 21.9–24.1 t a year.<br>**Copy-yesterday:** 1.37× and 1.31×.<br>**PJM vs ERCOT:** PJM is 1.10× ERCOT.<br>**Fig. 1:** 144 and 8 short minutes. |
| Table 3, BurstGPT | PASS | **LightGBM:** 2564 / 3582 / 5666 / 8589 / 10063 kWh.<br>**Chronos-2:** 2580 / 3606 / 5670 / 8490 / 10079 kWh.<br>**Days read:** 3 / 4 / 4 / 3 / 3.<br>**Copy-yesterday at 99%:** 6120 kWh.<br>**Energy per point:** 182–277, 480–603 and 1609–4519 kWh.<br>**Carbon per point:** ERCOT 57–88, 151–190 and 506–1422 kg; PJM 63–91, 163–209 and 557–1564 kg. |
| b47 robustness | CONFIRMED | **LightGBM 95→99:** holds on both chatbots (share 1.0 Azure, 0.75 BurstGPT).<br>**LightGBM 99→99.9:** holds on BurstGPT (0.75).<br>**Chronos-2 95→99:** holds on BurstGPT (0.75).<br>**Everything else:** inconclusive or too few minutes. The ERCOT and PJM carbon rows give the same verdicts. |
| Dirtiest-hour shares | PASS | **Azure chat, LightGBM:** ERCOT 0.270–0.277, PJM 0.215–0.232.<br>**BurstGPT, LightGBM:** ERCOT 0.238–0.279, PJM 0.262–0.335.<br>**Flat benchmark:** 0.278 (ERCOT) and 0.263 (PJM), from `profiles.csv`. |
| Side tests (§6) | PASS | **Single margin:** 391 kWh.<br>**Comparison:** 28,704 vs 5,666 kWh (5.07×); Chronos-2 8.48×.<br>**Copy-yesterday, 15 May:** 606–1,125 kWh.<br>**Idle-power check:** 2.7 / 1.86 = 1.45. |
| b35 Chronos-2 BurstGPT runs complete | PASS | **Run count:** 20 runs (folds 4, 8, 13, 16 × 5 targets), the same as LightGBM and copy-yesterday; no duplicate run_id.<br>**Per-run records:** every run has code_commit 6bdd064, approval D97, margin mode hod and params_status estimate.<br>**Forecast files:** each fold's forecast file has a SHA-256 equal to its meta.json and to the run rows, with debug False. |
| §4 Azure chat | PASS | **Requests:** 27,303,999 (27.3 M). `chat_1min.csv` spans 12 May 00:00 to 18 May 23:59 UTC.<br>**Parameters:** 0.47, 9,000 tok/s, 1.86 / 2.7 kW and lead 10 min match `params.yaml`. |
| §4 BurstGPT | PASS | **Length:** 121 days.<br>**All requests:** 5,288,173 (5.29 M), from `data/burstgpt/README.md`.<br>**Conversation log:** 235,279 requests (sum of `burstgpt_conv_1min.csv`). |
| §4 carbon | PASS | **Emission factors:** 1,048 / 435 / 1,116 (`data/carbon/README.md` and EIA FAQ 74, as recorded there).<br>**Weekday ranges:** ERCOT 270.3–364.4 (cleanest at 10 h; dirtiest hours 6, 7 and 19–22). PJM 330.5–368.3 (cleanest at 3 h).<br>**eGRID:** both grids pass ±30%; ERCOT is −9.6%.<br>**Electricity Maps:** 5.2–8.5% lower, so ours are about 6% higher. ERCOT shape r = 1.000; 5 of 6 PJM dirtiest hours agree; PJM is best at a +1 h lag (unresolved). |

## Minor notes (no change needed unless Reina wants one)

1. **The abstract's "two to three times".** It holds on both Azure days and for the BurstGPT means. On one BurstGPT day (2001-02-04), the per-point cost of 95→99 is 1.8× the cost of 90→95 (498.7 / 277.5). Because the claim is about the means, it stands.
2. **Stale line in the walkthrough evidence.** In `report/walkthrough/evidence.py`, the line "no carbon robustness test run" is out of date: `robustness_*.csv` has ERCOT and PJM carbon rows. This does not affect the report text.

## Not checked

- **Simulator runs:** none were re-run. The levels files were checked against the committed runs, not regenerated.
- **Outside sources:** the full texts behind the citations (EIA, eGRID PDF, Electricity Maps, papers) were not re-read in this session. Their numbers were checked only against the repo's own records of them.
- **§3, §8, §10:** these are Steven's sections and were not checked here.
