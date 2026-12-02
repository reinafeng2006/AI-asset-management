> **What this file is for:** the second check of D4 (hourly output and integrity of the Azure runs), done 2 Dec by Steven's AI standing in for Reina's AI (Reina busy; Steven asked his AI to lead). Verdict: **passes**. Counts and equalities only; no energy, carbon, savings or reliability value was printed or viewed.

# D4 re-check (2 Dec 2026, 04:45 CST)

After merging `david/sprint` (`8dd697a`) into `claude/epic-curie-tkkfp5` (clean merge):

| Check | Result |
| --- | --- |
| Runs in `results/runs_hourly.csv` | 140 (chat 80: 40 at scale 0.1, 40 at scale 1; coding 60: 30 + 30) |
| Every run found once in `results/runs.csv`; no duplicate run_ids | 140 of 140; 0 duplicates |
| 24 hourly rows per run | all 140 |
| Σ hourly `idle_kwh` = daily `idle_kwh` (rtol 1e-9) | 140 of 140 |
| Σ hourly `spare_server_hours` = daily | 140 of 140 |
| Σ hourly `short_minutes` = `short_minute_pct` (a fraction) × 1,440 | 140 of 140 |
| Approvals of the 140 runs (`resimulations.csv`) | D91 64, D92 54, reused 22 (D72 8; 14 original runs not re-simulated, as R3 and D6 state) |

Gate 2 conditions: D4 checked (this file), S2 and D1 signed off by David (2 Dec, `8dd697a`). **Gate 2 is open: R4 may run.** Outputs are written unopened; the first look is all three together (time set by the team, proposed Wed 20:00).

Checker: Steven's AI (not the author of D4). Time about 15 minutes.
