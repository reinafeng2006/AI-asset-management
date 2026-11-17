> **What this file is for:** the working schedule from the final proposal (v1.3) to the final report: the few truly hard deadlines, what each block delivers, and how three people split each block without overlap. **New (v3, 7 Nov 2026):** people are assigned (David: shared code and ML models; Steven: parameters, statistical models and sensitivity; Reina: method documents, Chronos-2 and extensions), and every hand-off between people is listed with a fallback. A meeting on each hard-deadline date aligns everyone's level of detail. The plan is cut down to hard deadlines fixed only by run order and compute time (three before the 19 Nov check-in), four blocks, one module per person per block, and the hard-deadline meetings. It assumes everyone works with AI and can finish several tasks in one sitting. **10 Nov:** the Interfaces section now points to interfaces.md, which supersedes it. The 19 Nov check-in, per the course announcement, needs team, idea, plan, status and contributions rather than results, so it no longer depends on H3 (plan in checkin-2026-11-19.md). Draft; not yet approved by the team.

# Schedule: proposal → final report

## Hard deadlines

"Hard" means the date is set by run order or compute time, not by preference. Everything else is a target.

| # | Date | Hard because | Must exist by then |
| --- | --- | --- | --- |
| **H1** | **10 Nov** | No run can start before inputs and rules are fixed; changing them later invalidates every result | Data archived (sha256), ServeGen commit and Chronos-2 revision pinned, library versions pinned; every external parameter sourced; protocol and Step 2–3 contract approved; interfaces frozen; simulator runs copy-yesterday end to end on chat |
| **H2** | **14 Nov** | Chronos-2 and the neural network are the slowest jobs, and their energy has to be measured over repeated runs; starting later leaves no time before H3 | Statistical and ML models done on chat (all 4 folds, both goals, no-AI control); all long jobs **started** |
| **H3** | **18 Nov (moved, D80/D82: new date set after the first Phase B fold timings; H4 and H5 may slip a few days too, D82)** | The check-in is on 19 Nov, and the stop rule needs Stage 2 finished to decide on Stage 3 | Stages 1–2 complete: full ladder on chat, energy for every model, headroom; check-in slides |
| — | 19 Nov | Course check-in: 10-min talk plus feedback, all three present; results not required ([checkin-2026-11-19.md](checkin-2026-11-19.md)) | Team, idea, plan, status, each person's contribution |
| **H4** | **23 Nov** | Stop rule: extensions start only if Stage 3 is done, and they need a week of runs | All 30 core configurations, including sharing on 15–16 May |
| **H5** | **30 Nov** | Results must be frozen before slides and report are written, or numbers will drift | Tag `results-frozen`; anything unfinished is dropped and reported |
| — | 3 Dec | Course presentation | — |
| — | 10 Dec | Course final report | Report submitted; code and commit archived |

**If time runs short, cut in this order** (fixed now, not after seeing results): extensions → variations → neural network → fold 1 (the main result then uses the remaining folds, as pre-declared in D36).

## Who does what

The work is split by strength. **David** (CS) builds the shared code and the ML models. **Steven** (economics) owns external numbers, statistical models and sensitivity analysis. **Reina** owns the method documents, Chronos-2 and the extensions. Each person writes only their own files (see "Code and file owners" below), uses others' outputs only through the interfaces, and reports bugs to the file's owner instead of editing it. Every deliverable is checked by someone other than its author.

| Block | David | Steven | Reina |
| --- | --- | --- | --- |
| **1 Set up** (7–10 Nov) → H1 | **Data, simulator, environment:** archived data; token series (chat, coding, pool; 1 and 5 min; UTC); `folds.csv`; `requirements.txt`; `src/simulator.py` with tests; copy-yesterday run on chat fold 1 | **Parameters and accounting rules:** `params.yaml` (capacity, w, idle power, each with source and range); Colab measurement check; `notes/energy-accounting.md`; evidence for B3 and C3 | **Interfaces, protocol, contract:** `interfaces.md` (day 1); open decisions settled; `protocol.md`; new Step 2–3 contract; **Chronos-2 trial** (run time, memory, energy) |
| **2 Core experiments on chat** (11–18 Nov) → H2, H3 | **ML models:** LightGBM and neural network, exact and 99% goals; **runner** (`src/runner.py`) that runs any model × series × fold, needed for Block 3 | **Statistical models:** copy yesterday, exponential smoothing, ARIMA, no-AI control (hour-of-day margin) | **Chronos-2:** exact and 99%; **`src/headroom.py`**; Stage 1–2 summary; assembles the check-in deck (each person writes their own slides by 16 Nov; [checkin-2026-11-19.md](checkin-2026-11-19.md)) |
| **3 Full grid and extensions** (19–30 Nov) → H4, H5 | **Full grid and sharing:** all 10 versions on coding and the pool; sharing on 15–16 May; 30-configuration table; Fig. 4 | **Variations:** capacity ½/2×, weighted tokens, lead time 5/15 min, fleet size (subsampling, fixed seed), AI 2×/10× more efficient; Fig. 3 | **Extensions** (only if H4 is met): Alibaba token conversion and runs, BurstGPT, demand-structure metrics, Fig. 5; **management method** (a supervisor model or manager guidance). If H4 is missed: fixes and the fold-1 check |
| **4 Deliver** (1–10 Dec) | Slides and report sections on the problem, data, simulation and sharing | Slides and report sections on the model ladder, accuracy vs waste, sensitivity and results for RQ1–RQ2 | Slides and report sections on headroom, demand structure and the management method, plus discussion and conclusion; assembles the deck |

Done together: rehearsal, the abstract and the final read-through. Block 1 start-up docs for each person are in [block1/](../archive/cloud-block1/start-up/README.md).

## Code and file owners

| Owner | Files |
| --- | --- |
| David | `data/` (processing, `processed/`, `folds.csv`), `requirements.txt`, `src/simulator.py`, `src/runner.py`, `src/tests/`, `src/models/ml.py` |
| Steven | `params.yaml`, `notes/energy-accounting.md`, `src/models/stat.py`, `src/variations.py` |
| Reina | `interfaces.md`, `protocol.md`, `definitions.md`, `project/stages/step-2-3-contract.yaml`, `project/decisions.md`, `src/models/chronos.py`, `src/headroom.py`, `src/extensions/` |
| Shared, append-only | `results/runs.csv`, `results/energy/`, `results/forecasts/` (each person writes only rows or files for their own models) |

## Hand-offs between blocks

Block 1 hand-offs (with fallbacks) are in [block1/README.md](../archive/cloud-block1/start-up/README.md). Later ones:

| What | From → To | Needed by | If late |
| --- | --- | --- | --- |
| Simulator + `params.yaml` + interfaces | David, Steven, Reina → all | H1, 10 Nov | Block 2 cannot start; this is why H1 is hard |
| Copy-yesterday results on chat (the baseline) | Steven → Reina (headroom) | 13 Nov | Reina builds headroom on David's fold-1 baseline row and reruns it when Steven's rows arrive |
| Energy logs for every model | everyone → Reina (headroom) | 16 Nov | Headroom is shown for the models that have logs; the rest are marked "pending" |
| `forecast()` packaged for every model | Steven (stat), David (ML), Reina (Chronos) → David (runner) | 18 Nov | Runner cannot run that model in Block 3; its owner runs it by hand on coding and the pool |
| Runner | David → Steven (variations), Reina (extensions) | 20 Nov | Steven re-simulates with saved forecasts (no runner needed for capacity and efficiency); Reina waits for the H4 decision anyway |
| Own check-in slides and contribution line | David, Steven → Reina | 16 Nov | Reina drafts the slide from the files and the owner corrects it at the 18 Nov rehearsal |
| 30-configuration table | David → Steven, Reina | 23 Nov (H4) | Extensions do not start (stop rule) |

## Interfaces (frozen at H1)

**[interfaces.md](interfaces.md) is the only interface specification and supersedes the short list that used to be here** (demand, folds, parameters, `forecast()`, energy logs, simulator, `runs.csv`, headroom). Where an older note or chat message disagrees with interfaces.md, interfaces.md wins. Changes after H1 follow its §9.

## Meetings

A meeting is held on **every hard-deadline date** to check that everyone's work matches in level of detail before the next block builds on it. Each one runs through the same short check and then decides go / no-go.

**Standard check (every hard-deadline meeting):**
1. **Same units and definitions:** tokens, 5-min decisions, 1-min shortage, UTC days, kWh; "spare" and "short" computed the same way.
2. **Same format:** each module's files match the interfaces below; open one sample file per module together.
3. **Same depth:** each module shows one fold end to end, from data through forecast and simulator to results row, so no part is much rougher or more polished than the others.
4. **Go / no-go:** is the hard deadline met? If not, apply the cut order and record the decision in `project/decisions.md`.

| When | Meeting | Specific focus |
| --- | --- | --- |
| 7 Nov | Kickoff | Approve this plan and the two small runs, agree the interface draft (machine already decided: Colab) |
| **10 Nov** | **H1 alignment** | Protocol and contract approved; everyone runs the simulator once on the same fold and gets the same result |
| **14 Nov** | **H2 alignment** | Statistical and ML results on chat compared side by side; all long jobs confirmed running; energy logs labelled measured or estimated in the same way |
| **18 Nov** | **H3 alignment** | Headroom computed the same way for every model; check-in slides reviewed together |
| **23 Nov** | **H4 alignment** | `runs.csv` complete for 30 configurations; sharing compared on the same test days; go / no-go on extensions |
| **30 Nov** | **H5 alignment** | Every figure traces to `runs.csv`; freeze results; agree the story for slides and report |
| 2 Dec | Presentation rehearsal | — |
| 9 Dec | Report sign-off | Exact version approved |

Between meetings, post short written updates in the team chat. Call an extra meeting only when an interface or a hard deadline is at risk.

## Still open

- Machine decided: Google Colab with a GPU for every energy-measured run (D49). Whether H2's "start long jobs by 14 Nov" is early enough is re-checked after the Chronos-2 trial in Block 1.
