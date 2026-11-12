> **What this file is for:** the board's task tables for Block 1, Block 2 and the interface fixes (T01–T46) and the pointer to open walkthrough findings, kept verbatim with their statuses as of 12 Nov 2026 so task IDs cited elsewhere (e.g. T34, T40 in the protocol and interfaces) can still be looked up. **New (12 Nov 2026):** moved from `project/board.md` in the repo restructure (D57). Statuses were not updated before the move and are stale: open work now lives in the [issue register](../cloud-forecasting/meetings/pre-block2-review.md) and [decisions-waiting.md](../project/automation/decisions-waiting.md); T12 is decisions-waiting #12.

# Board task tables T01–T46 (archived)

Live board: [project/board.md](../project/board.md). Task IDs are never reused.

## Block 1 (7–10 Nov) → H1

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T01 | `interfaces.md` | Reina | H+AI | A to freeze | submitted (v0.3, `c1dc30d`) | — | 10 Nov | re-check of changed parts: not assigned | — | – |
| T02 | `protocol.md` | Reina | H+AI | A to approve | submitted (v0.2, `c1dc30d`) | T05, T06, T07 | 10 Nov | re-check of changed parts: not assigned | walkthrough `notes/h1-protocol-walkthrough.md` | – |
| T03 | Step 2–3 contract and check registry | Reina | H+AI | A to approve (Phase A only) | submitted (v0.2, `c1dc30d`) | T05, T06 | 10 Nov | re-check: not assigned | — | – |
| T04 | Independent walkthrough of T01–T03 (v0.1/v0.2) | Reina (commissioned) | AI (fresh subagent) | B | done (report, cycle 1; 3 of 8 blocking findings spot-checked) | — | 10 Nov | coordinator spot-check | `notes/h1-protocol-walkthrough.md` | m: 182k tokens, 6.1 min (harness) |
| T05 | `params.yaml` (capacity, w, idle power, sources) | Steven | – | C to produce; A for values that change results | submitted (`1412e4e` on `block1-steven`; no placeholders) | — | 9 Nov | Reina | — | – |
| T06 | `notes/energy-accounting.md` (walkthrough B1) | Steven | – | C to produce; A to adopt | submitted (`1412e4e` on `block1-steven`; confirmed on Colab T4) | — | 8 Nov | Reina | — | – |
| T07 | Data, `folds.csv`, simulator, `requirements.txt` (B8) | David | – | C | submitted (`0723488`, merged to `main`; 25 tests pass on re-run) | T05 | 10 Nov | Steven (simulator, CHK-06) | — | – |
| T08 | Chronos-2 trial on Colab GPU | Reina | H (Colab) | A to approve the run | approved (D50, 11 Nov); ready to run on Colab T4 | T06 | 10 Nov | Steven (energy labels) | CPU check done: 23–49 s per fold | – |
| T09 | Decide Outstanding choices (A1, C1, C3, band, decision rule, T2 rule, margin search, Phase A/B) | Team | H | A | todo (H1 meeting; checklist `cloud-forecasting/meetings/h1-2026-11-10.md`) | T02 | 10 Nov | — | — | – |
| T10 | Record whether test-day output was seen before H1 (M4) | Reina | H | A | todo | — | 10 Nov | — | — | – |
| T11 | Merge `claude/great-knuth-vgldxn` → `block1-reina` → `main` | Reina | H | A | todo | T09 | 10 Nov | — | — | – |
| T12 | Decide on the multi-agent proposal and workflow sync (proposal §6) | Team | H | A | todo | — | H1 or H2 | — | `notes/multi-agent-workflow.md` | – |
| T13 | Ask David and Steven for consent to field-log effort entries | Reina | H | A | todo | — | H1 | — | — | – |

## Block 2 (11–18 Nov), first tasks once H1 approves

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T20 | Phase A: chat fold 1, all 10 versions end to end | all | H+AI | C within approved Phase A | todo | T01–T03, T05–T07, T09 | 12 Nov | per contract pairs | — | – |
| T21 | Leakage and schema tests (CHK-02, CHK-07) | David (with Reina) | H+AI, CI | C | todo | T07 | 12 Nov | non-author reads output | — | – |
| T22 | Phase A report and formal-execution proposal | Reina (coordinator) | AI drafts, H approves | B drafts, A decides | todo | T20, T21 | 12 Nov | — | — | – |
| T23 | Phase B decision recorded in `decisions.md` | Team | H | A | todo | T22 | 12 Nov | — | — | – |

## Interface fixes before Block 2 (review of interfaces v0.4, updated 12 Nov after David's v0.5 branch)

David's branch `david/interfaces-v0.5-fixes` (`57b4863`, not merged) already proposes fixes for:
- the test-day bounds;
- 0 vs empty;
- `short_minute_pct` being a fraction;
- the point forecast for q99 versions;
- lead time in energy file names;
- one demand measure per results folder;
- separately timed tune and test passes;
- a margin search that can never fail (AI-20).

Reina's AI session re-ran all 39 tests on that branch (pass) and checked the new search on 3,000 random cases with bursts and negative forecasts (no failure; result is always the smallest feasible grid value). It is still a proposal pending agreement of all three, and Steven remains the assigned simulator reviewer.

**Must be done before Phase A** (chat fold 1, lead 10, capacity ×1):

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T30 | Agree interfaces v0.5 and D-IN5, then merge David's branch | Team, then Reina merges | H | A | todo | H1 | before T20 | non-author for each changed file | `david/interfaces-v0.5-fixes` | – |
| T31 | Decide A1; if weighted, switch the simulator to `capacity_tps_weighted`, rebuild `data/processed` with w = 0.47 and record the commit. No forecast may run before this | Team (A1); David (code, data) | H+AI | A, then C | todo | H1 D-M1 | before T20 | Steven | — | – |
| T32 | Add a `days` argument to the §4 `forecast()` signature (v0.5 has the rule but not the signature) and implement it in every module | Reina (wording); each module owner | H+AI | C | signature drafted in interfaces v0.6 (Reina); modules still to implement | T30 | before T20 | non-author per module | `chronos.py` already has it | – |
| T33 | Name the statsforecast method that updates ETS/ARIMA state without refitting; §4 still cites statsmodels, which is not installed | Steven | H+AI | C | drafted in v0.6: statsforecast `AutoETS.forward()` / `AutoARIMA.forward()`, checked in the 2.0.3 source; Steven confirms in `stat.py` | — | before T20 | Reina | `requirements.txt` pins statsforecast only | – |
| T34 | Fix the device of every version (CPU or GPU) in §5. State that CPU energy is a time-based CodeCarbon estimate (fixed wattage × run time) | Steven proposes; team decides | H | A | proposal in v0.6 §5 (statistical models and LightGBM on CPU; NN and Chronos-2 on GPU); team decides | — | before T20 | — | `notes/energy-accounting.md` §2 | – |
| T35 | `simulate()` refuses to write a row, or flags it, when the working tree has uncommitted changes (today it records only the commit hash) | David | H+AI | C | rule written in v0.6 §7; simulator change pending (David) | T30 | before T20 | Steven | `src/simulator.py` `code_commit` | – |
| T36 | Fixed random seeds for LightGBM and the neural network, stated in §4 (needed for contract check C7) | David; Reina adds wording | H+AI | C | rule written in v0.6 §4; seeds in `ml.py` pending (David) | — | before T20 | Reina | — | – |
| T37 | `headroom.csv` carries the shortage rate or an in-band flag, so out-of-band headroom is not read as valid; define what negative headroom means | Reina | H+AI | C | submitted: v0.6 §8 + `headroom.py` carry both shortage rates; negative headroom defined; test added (40/40 pass) | T30 | before T20 | David | `src/headroom.py` | – |
| T38 | Update stale references: protocol and contract cite interfaces v0.3; the header still says "frozen 10 Nov" | Reina | AI | C | submitted: protocol and contract now cite interfaces v0.6 draft | T30 | before T20 | — | contract line 43, protocol header | – |

**Before Block 3 or H3** (variations and sharing):

| ID | Task | Owner | Executor | Authority | Status | Depends on | Due | Verifier | Evidence | Effort |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T40 | Margins under capacity variations (v0.5 §6 step 8): re-tune per capacity scale (add `capacity_scale` to `tune_margin`) or report the drift. AI recommends re-tuning (AI-22) | Team; David implements | H+AI | A, then C | todo | — | before capacity runs | Steven | — | – |
| T41 | Pool versus coding training-window confound in the sharing comparison (walkthrough M1) | David | H+AI | C, A if the design changes | todo | — | H3 | Reina | `folds.csv` | – |
| T42 | Define "short" for the separate-server arm of the sharing comparison (walkthrough M8) | David | H+AI | A | todo | — | H3 | Steven | — | – |
| T43 | `run_id` keys for variations: w and capacity setup scenarios, output check, capacity grid (walkthrough M6) | Reina, David | H+AI | C | todo | D-M11 if adopted | before Block 3 | Steven | — | – |
| T44 | Write into §3 that w and capacity always change together; list Steven's extra `params.yaml` keys; say that input capacity assumes chat's output mix | Reina, Steven | AI | C | todo | — | before Block 3 | Steven | — | – |
| T45 | Make the step length a parameter in §0 and §4 (Alibaba data uses 10-minute steps) | Reina | AI | C | todo | — | before extensions | — | `src/common.py` already has it | – |
| T46 | Wording: one interval can be both short (per minute) and spare (5-minute average); forecaster energy is measured on a T4, idle power is an H100 node's | Reina | AI | C | todo | — | anytime | — | — | – |

## Open walkthrough findings not yet assigned to tasks

M1–M10 and the minor items in `notes/h1-protocol-walkthrough.md` §6 each have a suggested owner there. Turn them into board tasks at H1.
