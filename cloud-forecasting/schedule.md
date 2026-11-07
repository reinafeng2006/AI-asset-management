> **What this file is for:** the working schedule from the final proposal (v1.3) to the final report. It lists every hard deadline and what must be delivered at each milestone, how three people split each block into independent modules with clear boundaries, and when the team meets to keep everyone's work at the same level of detail. **New (draft, 6 Nov 2026):** work runs in five large blocks; each block is split into three modules that interact only through interfaces frozen on 10 Nov; and every module is reviewed by someone else. Not yet approved by the team. The run-time-based dates are estimates until the hardware is chosen and Chronos-2 has been test-run.

# Schedule: proposal → final report

## 0. Ground rules

- **Data do not expire.** The Azure, BurstGPT and Alibaba traces are historical, so the number of test days is fixed by the data: 4 folds per 7-day series, 2 for the shared pool. What can run out is **compute time** and **calendar time**. Hence the "latest start" dates below.
- **Modules, not people.** Each block has three modules (M1, M2, M3). Assign one person per module at the start of each block; people may rotate between blocks.
- **Independence.** A module writes only its own files. It reads other modules' outputs only through the interfaces in §4, never by editing their code. Bugs in someone else's code are reported to the owner, not fixed directly.
- **Review.** Every module's deliverable is checked by another module's owner, as listed in §3. Nobody approves their own work (AGENTS.md).
- **Daily async update.** On each working day, every person writes three lines in `cloud-forecasting/status.md` (done / next / blocked). Meetings are listed in §5.

## 1. Hard deadlines

| Date | Deadline | Deliverable at that point | Type |
| --- | --- | --- | --- |
| **8 Nov** | External resources frozen | Raw data archived with sha256; ServeGen commit pinned; Chronos-2 revision pinned; `requirements.txt` with exact versions | Internal, hard |
| **10 Nov** | Block 1 gate | Protocol and Step 2–3 contract approved; interfaces frozen; simulator working; copy-yesterday runs end to end on chat fold 1 | Internal, hard (proposal milestone "models running") |
| **11 Nov** | Latest start of Stage 1 runs | — | Latest start |
| **13 Nov** | Stage 1 complete (**minimum deliverable**) | Chat, 4 folds: statistical + ML models, both goals, no-AI control; results table | Internal, hard |
| **14 Nov** | Latest start of Chronos-2 runs | — | Latest start (re-estimate after the Chronos-2 trial run) |
| **18 Nov** | Stage 2 complete | Chronos-2 results, energy logs for every model, headroom; check-in slides | Internal, hard (**stop rule:** Stage 3 only if met) |
| **19 Nov** | Course check-in | 5–7 slides on Stages 1–2 | **Course** |
| **20 Nov** | Latest start of Stage 3 | — | Latest start |
| **23 Nov** | Stage 3 complete | All 30 core configurations, sharing comparison | Internal, hard (**stop rule:** extensions only if met) |
| **24 Nov** | Latest start of extensions | — | Latest start |
| **30 Nov** | **Results frozen** | Tagged commit `results-frozen`; nothing new after this; unfinished work dropped and reported | Internal, hard |
| **1 Dec** | Figures final | Figs. 1–5 and Table 1 as files | Internal, hard |
| **3 Dec** | Course presentation | 15 min (~12 + 3), every member presents | **Course** |
| **7 Dec** | Full report draft | Complete ACM draft, all sections | Internal, hard |
| **10 Dec** | Final report | Submitted report; code, data pointers and the commit hash archived | **Course** |

**Cut order if time runs short** (decided in advance, not after seeing results):
1. extensions (Alibaba, BurstGPT);
2. variations (keep only the 10-min lead time and one fleet size);
3. the neural network (proposal backup);
4. last, fold 1. The main result then uses the remaining folds, which is the pre-declared check (D36).

## 2. Blocks, milestones and task order

### Block 1 — Protocol and setup (7–10 Nov)

**Goal:** everything needed so that three people can run experiments in parallel from 11 Nov.

| Module | Topic | Task order | Deliverable (content · format · location) | Done when |
| --- | --- | --- | --- | --- |
| **M1** | Data and simulator | 1. Archive raw files and check sha256 (Azure, BurstGPT); pin the ServeGen commit. 2. Build token demand series at 1-min and 5-min resolution (chat, coding, pool) in UTC. 3. Write the fold calendar. 4. Write the simulator: servers on, minute-level shortage, spare servers, margin tuning (constant, hour-of-day, small correction for 99% models). 5. Unit tests on a toy series. 6. Step 3 small run: copy yesterday on chat fold 1 | Series as CSV in `cloud-forecasting/data/processed/` (§4.1); `folds.csv`; `cloud-forecasting/src/simulator.py` + tests; a one-page `notes/block1-m1.md` | Copy-yesterday fold-1 result reproduces from a clean checkout |
| **M2** | External parameters and measurement | 1. Choose the machine(s). 2. Source capacity (tokens/s per server) and w for the same hardware as idle power (checklist items 8–9). 3. Check whether idle power applies to inference (item 10). 4. Energy measurement test: what is measured and what is estimated on our machine (item 11). 5. Chronos-2 trial on one fold: run time, memory, energy. 6. Pin library versions and the Chronos-2 revision | `cloud-forecasting/params.yaml` (value, unit, source, range for each parameter); checklist items 8–12 filled; `notes/energy-measurement.md` (how to measure, step by step); `requirements.txt`; Chronos-2 run-time estimate | Every external number has a source; latest-start dates in §1 re-estimated from measured run times |
| **M3** | Protocol and contract | 1. Draft the interface spec (§4) on day 1 so that M1 and M2 can start. 2. Settle the remaining decisions (A1, A3, B2, B3, C1–C4, refit rule, hyperparameters, Alibaba token conversion) in `definitions.md`. 3. Write `protocol.md` from `workflow.md`, adding the time rules, stop rules and cut order. 4. Redraft `project/stages/step-2-3-contract.yaml` (scope, budgets, stop conditions) | `cloud-forecasting/interfaces.md`; `protocol.md`; contract YAML; all `definitions.md` boxes ticked | Protocol reviewed by M1 and M2 (who did not write it); team approves the contract on 10 Nov |

**Milestone 10 Nov:** protocol and contract approved · interfaces frozen · simulator and data ready · fold-1 small run done.

### Block 2 — Core experiments, Stages 1–2 (11–18 Nov)

**Goal:** the model ladder on chat (4 folds), energy for every model, and headroom.

| Module | Topic | Task order | Deliverable | Done when |
| --- | --- | --- | --- | --- |
| **M1** | Statistical forecasters | 1. Copy yesterday, exponential smoothing, ARIMA (exact + fixed margin). 2. No-AI control (hour-of-day margin, through the simulator). 3. Energy logs. 4. Run the simulator on all four folds | Forecast files + energy logs (§4.2–4.3); results rows (§4.4); `src/models/stat.py` | Stage 1 rows for these 4 versions by **13 Nov** |
| **M2** | Machine-learning forecasters | 1. LightGBM and the neural network with fixed hyperparameters (exact). 2. Quantile versions (99% goal). 3. Energy logs. 4. Run the simulator on all four folds | Same formats; `src/models/ml.py` | Stage 1 rows for these 4 versions by **13 Nov** |
| **M3** | Chronos-2, headroom, check-in | 1. Chronos-2 exact and 99% on chat (start by 14 Nov at the latest). 2. Energy logs. 3. Headroom script (incremental vs baseline, per test day). 4. Stage 1–2 summary and check-in slides | Forecast files + energy logs; `src/headroom.py`; `results/stage2-summary.md`; slides (PDF) | Stage 2 rows and headroom by **18 Nov** |

**Cross-review (by 18 Nov):** each reviewer reruns one fold of the reviewed module from a clean checkout and checks it against the protocol. M1 reviews M2, M2 reviews M3, M3 reviews M1.

**Milestones:** 13 Nov Stage 1 · 18 Nov Stage 2 + slides · 19 Nov check-in.

### Block 3 — Full grid, variations, extensions (19–30 Nov)

**Goal:** answer RQ1–RQ2 completely, and RQ3 if the stop rule allows. Before the block starts, the three model modules are packaged behind one function (§4.2), so any module can run any model.

| Module | Topic | Task order | Deliverable | Done when |
| --- | --- | --- | --- | --- |
| **M1** | Full grid and sharing | 1. Run all 10 versions on coding and on the pool. 2. Compare shared with separate servers on 15–16 May (prior data only). 3. Fig. 4 and the 30-configuration table | Results rows; `results/fig4-sharing.png`; `results/table1.csv` | All 30 core configurations by **23 Nov** |
| **M2** | Variations | 1. Capacity ½/2× and weighted tokens (re-simulate only). 2. Lead time 5 and 15 min (re-forecast, chat). 3. Fleet size by subsampling requests (fixed seed). 4. AI 2×/10× more efficient (rescale). 5. Fig. 3 and sensitivity table | Results rows tagged by variation; `results/fig3-headroom.png`; `results/sensitivity.csv` | By **30 Nov** |
| **M3** | Extensions, or buffer | If Stage 3 is done by 23 Nov: 1. Alibaba token conversion and runs. 2. BurstGPT runs. 3. Demand-structure metrics and Fig. 5. Otherwise: fix bugs, run the fold-1 check, and draft the forecast-management method | Results rows; `results/fig5-structure.png`; `results/structure-metrics.csv`; or `notes/management-method.md` | By **30 Nov** |

**Milestones:** 23 Nov Stage 3 (decides extensions) · 26 Nov Thanksgiving, no meeting · **30 Nov results frozen** · 1 Dec figures final.

### Block 4 — Presentation (1–3 Dec)

Every member presents. Each person makes the slides for one block-3 topic.

| Module | Slides | Format |
| --- | --- | --- |
| M1 | Problem, data, how the simulation works, sharing result | ~4 slides in the shared deck |
| M2 | Model ladder, accuracy vs waste (Figs. 1–2), sensitivity | ~4 slides |
| M3 | Headroom (Fig. 3), demand structure (Fig. 5), management method, conclusions | ~4 slides; also assembles the deck |

**Milestones:** 2 Dec rehearsal · 3 Dec presentation.

### Block 5 — Report and submission (4–10 Dec)

| Module | Report sections | Format |
| --- | --- | --- |
| M1 | Introduction, related work, data, method | ACM template; LaTeX in `cloud-forecasting/report/` |
| M2 | Results for RQ1–RQ2 (figures and tables from `results/`) | Same file, own sections |
| M3 | RQ3, the management method, discussion, limitations, conclusion | Same file, own sections |

**Task order:** 4 Dec outline locked → 7 Dec full draft → 8 Dec cross-read (each person checks another's section: every number traces to a results file) → 9 Dec revise → 10 Dec submit, tag `final-report`, archive.

**Not split:** the abstract, and the final read-through for consistent wording. Do them together on 9 Dec.

## 3. Who reviews whom

| Block | M1 reviewed by | M2 reviewed by | M3 reviewed by |
| --- | --- | --- | --- |
| 1 | M3 | M1 | M1 and M2 (protocol needs two readers) |
| 2 | M3 | M1 | M2 |
| 3 | M3 | M1 | M2 |
| 5 | M2 | M3 | M1 |

## 4. Interfaces (frozen 10 Nov)

These keep the modules independent. M3 drafts them on 7 Nov; changes after 10 Nov need all three to agree.

1. **Demand series** (`data/processed/<series>_<res>.csv`; series = chat, coding, pool, …; res = 1min or 5min): `interval_start_utc, requests, input_tokens, output_tokens, demand_tokens`. Here `demand_tokens` is the measure chosen for A1.
2. **Forecasts** (`results/forecasts/<version>_<series>_fold<k>.csv`): `decision_time_utc, target_start_utc, horizon_steps, point_tokens, q99_tokens`. `q99_tokens` is empty for exact-number models. Every model module exposes `forecast(series, fold, lead_min) -> DataFrame` with these columns.
3. **Energy logs** (`results/energy/<version>_<series>_fold<k>.csv`): `phase (train/forecast), seconds, kwh, method (measured/estimated), hardware`.
4. **Run results** (one row per run, appended to `results/runs.csv`): `series, version, goal, fold, test_date, lead_min, capacity_scale, fleet_scale, seed, margin, short_minute_pct, spare_server_hours, idle_kwh, forecast_wape, train_kwh, forecast_kwh, energy_method, code_commit`.
5. **Units:** tokens; 5-minute decisions; 1-minute shortage checks; UTC days; kWh.

## 5. Meetings (to align the level of detail)

| When | Length | Purpose | Granularity check |
| --- | --- | --- | --- |
| **7 Nov** | 90 min | Kickoff: approve this schedule, assign modules, choose the machine, review the interface draft | Agree on units and file formats |
| 8 Nov evening | 30 min | Freeze check: data archived? parameters sourced? | One sample row of each interface file |
| **10 Nov** | 60 min | **Block 1 gate:** approve protocol and contract; demo the fold-1 run | Everyone runs the simulator once |
| 13 Nov | 45 min | Stage 1 gate; assign cross-reviews | Compare one fold across modules: same units, same short-minute definition |
| 16 Nov | 30 min | Mid-block check: Chronos-2 progress against the 18 Nov deadline | Energy logs look alike (measured vs estimated labelled) |
| **18 Nov** | 60 min | Stage 2 gate; rehearse the check-in | Headroom computed the same way for every model |
| 20 Nov | 30 min | Block 3 kickoff; fold in feedback from the check-in | Packaged `forecast()` works for every model |
| **23 Nov** | 45 min | Stage 3 gate; go/no-go on extensions | `runs.csv` complete for 30 configurations |
| 27 Nov | async | Thanksgiving week: written updates only | — |
| **30 Nov** | 60 min | Freeze results; outline the story for slides and report | Every figure traces to `runs.csv` |
| **2 Dec** | 90 min | Presentation rehearsal | — |
| 4 Dec | 30 min | Lock the report outline | Section boundaries as in Block 5 |
| **7 Dec** | 60 min | Read the full draft together; assign cross-reading | Numbers match `results/` |
| **9 Dec** | 45 min | Final sign-off on the exact version | — |

Meetings in **bold** are gates: the block does not move on until the gate's deliverables are accepted.

## 6. Open items before this schedule is final

- Which machine runs the models (decides the Chronos-2 dates).
- Team approval of this schedule and of the module division (this replaces the "everything together" preference in AGENTS.md for execution work).
- Re-estimate the latest-start dates after the Chronos-2 trial run (Block 1, M2 task 5).
