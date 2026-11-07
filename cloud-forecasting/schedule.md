> **What this file is for:** the working schedule from the final proposal (v1.3) to the final report: the few truly hard deadlines, what each block delivers, and how three people split each block without overlap. **New (v2.1, 6 Nov 2026):** a meeting on each hard-deadline date aligns everyone's level of detail. The plan is cut down to hard deadlines fixed only by run order and compute time (three before the 19 Nov check-in), four blocks, one module per person per block, and the hard-deadline meetings. It assumes everyone works with AI and can finish several tasks in one sitting. Draft; not yet approved by the team.

# Schedule: proposal → final report

## Hard deadlines

"Hard" means the date is set by run order or compute time, not by preference. Everything else is a target.

| # | Date | Hard because | Must exist by then |
| --- | --- | --- | --- |
| **H1** | **10 Nov** | No run can start before inputs and rules are fixed; changing them later invalidates every result | Data archived (sha256), ServeGen commit and Chronos-2 revision pinned, library versions pinned; every external parameter sourced; protocol and Step 2–3 contract approved; interfaces frozen; simulator runs copy-yesterday end to end on chat |
| **H2** | **14 Nov** | Chronos-2 and the neural network are the slowest jobs, and their energy has to be measured over repeated runs; starting later leaves no time before H3 | Statistical and ML models done on chat (all 4 folds, both goals, no-AI control); all long jobs **started** |
| **H3** | **18 Nov** | The check-in is on 19 Nov, and the stop rule needs Stage 2 finished to decide on Stage 3 | Stages 1–2 complete: full ladder on chat, energy for every model, headroom; check-in slides |
| — | 19 Nov | Course check-in | — |
| **H4** | **23 Nov** | Stop rule: extensions start only if Stage 3 is done, and they need a week of runs | All 30 core configurations, including sharing on 15–16 May |
| **H5** | **30 Nov** | Results must be frozen before slides and report are written, or numbers will drift | Tag `results-frozen`; anything unfinished is dropped and reported |
| — | 3 Dec | Course presentation | — |
| — | 10 Dec | Course final report | Report submitted; code and commit archived |

**If time runs short, cut in this order** (fixed now, not after seeing results): extensions → variations → neural network → fold 1 (the main result then uses the remaining folds, as pre-declared in D36).

## Blocks and modules

One person per module per block; people may switch modules between blocks. A module writes only its own files. It uses other modules' outputs only through the interfaces below and reports bugs to the owner instead of editing their code. Each deliverable is checked by a different person, since nobody approves their own work.

### Block 1 — Set up (7–10 Nov) → H1

| Module | Topic | Delivers |
| --- | --- | --- |
| M1 | **Data and simulator** | Archived raw data; token series at 1 min and 5 min (chat, coding, pool, UTC); fold calendar; `src/simulator.py` (servers on, shortage minutes, spare servers, margin tuning); copy-yesterday run on chat fold 1 |
| M2 | **Parameters and measurement** | `params.yaml` (each value with unit, source and range: capacity, w, idle power); a machine chosen and a tested way to measure energy (`notes/energy-measurement.md`); Chronos-2 trial run giving its run time; pinned `requirements.txt` |
| M3 | **Protocol and contract** | `interfaces.md` (on day 1); remaining decisions settled in `definitions.md`; `protocol.md` (from `workflow.md`, with time rules, stop rules and cut order); redrafted Step 2–3 contract |

### Block 2 — Core experiments on chat (11–18 Nov) → H2, H3

| Module | Topic | Delivers |
| --- | --- | --- |
| M1 | **Statistical models** | Copy yesterday, exponential smoothing, ARIMA, no-AI control: forecasts, energy logs and results rows |
| M2 | **ML models** | LightGBM and neural network, exact and 99% goals: forecasts, energy logs and results rows |
| M3 | **Chronos-2 and headroom** | Chronos-2 exact and 99%: forecasts and energy logs; `src/headroom.py`; Stage 1–2 summary and check-in slides |

### Block 3 — Full grid and extensions (19–30 Nov) → H4, H5

| Module | Topic | Delivers |
| --- | --- | --- |
| M1 | **Full grid and sharing** | All 10 versions on coding and the pool; sharing comparison on 15–16 May; the 30-configuration table; Fig. 4 |
| M2 | **Variations** | Capacity ½/2× and weighted tokens; lead time 5/15 min; fleet size by subsampling (fixed seed); AI 2×/10× more efficient; Fig. 3 |
| M3 | **Extensions** (only if H4 is met) | Alibaba and BurstGPT runs; demand-structure metrics; Fig. 5; a draft forecast-management method. If H4 is missed: fixes, the fold-1 check and the management-method draft |

### Block 4 — Deliver (1–10 Dec)

| Module | Presentation (3 Dec) | Report (10 Dec, ACM) |
| --- | --- | --- |
| M1 | Problem, data, simulation, sharing | Introduction, related work, data, method |
| M2 | Model ladder, accuracy vs waste, sensitivity | Results for RQ1–RQ2 |
| M3 | Headroom, demand structure, management method; assembles the deck | RQ3, management method, discussion, conclusion |

Done together: rehearsal, the abstract, and the final read-through.

## Interfaces (frozen at H1)

- **Demand:** `data/processed/<series>_<1min|5min>.csv` with columns `interval_start_utc, requests, input_tokens, output_tokens, demand_tokens`.
- **Forecasts:** every model module provides `forecast(series, fold, lead_min)`, which returns `decision_time_utc, target_start_utc, point_tokens, q99_tokens`.
- **Energy:** `results/energy/*.csv` with columns `version, series, fold, phase, seconds, kwh, method (measured/estimated), hardware`.
- **Results:** one row per run in `results/runs.csv`, with columns `series, version, goal, fold, lead_min, capacity_scale, fleet_scale, margin, short_minute_pct, spare_server_hours, idle_kwh, forecast_wape, train_kwh, forecast_kwh, energy_method, code_commit`.

## Meetings

A meeting is held on **every hard-deadline date** to check that everyone's work matches in level of detail before the next block builds on it. Each one runs through the same short check and then decides go / no-go.

**Standard check (every hard-deadline meeting):**
1. **Same units and definitions:** tokens, 5-min decisions, 1-min shortage, UTC days, kWh; "spare" and "short" computed the same way.
2. **Same format:** each module's files match the interfaces below; open one sample file per module together.
3. **Same depth:** each module shows one fold end to end, from data through forecast and simulator to results row, so no part is much rougher or more polished than the others.
4. **Go / no-go:** is the hard deadline met? If not, apply the cut order and record the decision in `project/decisions.md`.

| When | Meeting | Specific focus |
| --- | --- | --- |
| 7 Nov | Kickoff | Approve this plan, assign modules, choose the machine, agree the interface draft |
| **10 Nov** | **H1 alignment** | Protocol and contract approved; everyone runs the simulator once on the same fold and gets the same result |
| **14 Nov** | **H2 alignment** | Statistical and ML results on chat compared side by side; all long jobs confirmed running; energy logs labelled measured or estimated in the same way |
| **18 Nov** | **H3 alignment** | Headroom computed the same way for every model; check-in slides reviewed together |
| **23 Nov** | **H4 alignment** | `runs.csv` complete for 30 configurations; sharing compared on the same test days; go / no-go on extensions |
| **30 Nov** | **H5 alignment** | Every figure traces to `runs.csv`; freeze results; agree the story for slides and report |
| 2 Dec | Presentation rehearsal | — |
| 9 Dec | Report sign-off | Exact version approved |

Between meetings, post short written updates in the team chat. Call an extra meeting only when an interface or a hard deadline is at risk.

## Still open

- Which machine runs the models. This decides whether H2's "start long jobs by 14 Nov" is early enough; re-check after the Chronos-2 trial in Block 1.
- Team approval of this plan and of the module split. Once approved, it replaces the "everything together" preference in AGENTS.md for execution work.
