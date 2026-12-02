> **What this file is for:** the independent verification record of sprint task D1 (`src/hourly.py` with tests, David's AI, branch `david/hourly` at `ff2ca34`), run by a fresh verifier started by Reina's AI on 30 Nov 2026; newly records that D1 passes for Azure, so gate 1 opens for R3, and that it is reopened for BurstGPT only because of one format mismatch with `src/f1_analysis.py`.

# D1 verification (30 Nov 2026)

**Verdict: verified for Azure (chat and coding), so gate 1 (R3) may run. Reopened for BurstGPT only (N1).** David still signs off. Checked against protocol v0.6 §5.3 and §8 (D91). No result file was opened, and all values used were made-up test data.

| Check | Result |
| --- | --- |
| `src/simulator.py`, `params.yaml`, `data/processed` unchanged (the re-simulation guard, R103) | verified: empty diff 28855d2..ff2ca34; the commit adds only `src/hourly.py`, `src/tests/test_hourly.py` and one board bullet |
| §5.3 behaviour | verified. It reloads the test day through `simulator._day_inputs` and applies the recorded margin as `simulate()` does (`control_hod` by hour). It calls the unchanged `interval_metrics` and checks 12 intervals per hour. Short minutes and spare intervals must equal the daily row exactly, and kWh within 1e-9 (`math.fsum`), or it stops before writing anything. It adds no randomness and does no re-tuning, and has no look-ahead |
| Output format vs `f1_analysis.py` | verified for Azure (columns, `results/runs_hourly.csv`, `run_id` join, 24 rows, `hour_start` "YYYY-MM-DDTHH:00:00Z", clock `utc`). **Mismatch for BurstGPT (N1)** |
| Tests | 172 run, OK (14 skipped: no LightGBM/torch); `test_hourly` 17/17. Mutations caught: kWh ×1.000001, hour label +1 h, short minutes moved, kWh stop removed. Survived: servers_on_hours ÷6 (N3), control_hod margin shifted one hour (N2) |
| No result data in the commit | verified |

**Issues (owner David unless noted):**
- **N1 (material for BurstGPT/D7 only, level 2, David with Reina, who owns `f1_analysis.py`).** For clock `trace`, `hourly.py`:109 writes ISO times, but `f1_analysis.py` expects `dNNN-HH`. Fed ISO times, `hour_intensity` fails loudly with ValueError rather than giving wrong numbers. Fix one side, e.g. write `f"d{(start.normalize() - day0).days:03d}-{start.hour:02d}"` with day0 taken from the D2 manifest. Add a test that runs `hour_intensity` on a BurstGPT row.
- **N2 (minor, level 1).** Give the `control_hod` test row 24 different margins, so that a one-hour shift fails the test.
- **N3 (minor, level 1).** Check `servers_on_hours` against `interval_metrics["servers_on"].sum()/12` for the day.
- **N4 (minor, level 1).** `clock_of` (`hourly.py`:43-45) assumes BurstGPT series names start with "burstgpt". Align it with D2's series name, or take the clock from the D2 manifest.

Verifier tokens: about 60,000 (estimated by the verifier).

**Sign-off:** D1 (including the N1–N4 repair, `7f8e896`) signed off by David, Wed 2 Dec 2026 00:38 CST (06:38 UTC), in his AI session.
