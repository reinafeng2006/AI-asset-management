> **What this file is for:** the rules and the shared issue list for the H1 meeting's round-robin review, where David's, Steven's and Reina's AIs take turns to check and fix every file that needs approval until nothing blocks Block 2. **New (12 Nov 2026):** created with the open pre-Block-2 items from the board (T31–T38, D-IN5) as the first entries. The team chose the round-robin format; the rules below are proposals for the team to confirm at the start of the meeting.

# Pre-Block-2 review rounds (H1 meeting)

## Files in scope

Only these files are reviewed. Anything else found goes to the backlog.

| File | Owner (whose AI applies fixes) |
| --- | --- |
| `cloud-forecasting/interfaces.md` | Reina |
| `cloud-forecasting/protocol.md` | Reina |
| `project/stages/step-2-3-contract.yaml`, `step-2-3-checks.yaml` | Reina |
| `cloud-forecasting/params.yaml`, `notes/energy-accounting.md` | Steven |
| `cloud-forecasting/src/simulator.py`, `data/`, `requirements.txt` | David |
| `cloud-forecasting/src/headroom.py`, `src/common.py`, `src/models/chronos.py`, `src/trials/` | Reina |

## Rules for every round

**Branch:** all rounds happen on the shared branch `h1-review`. It was created on 12 Nov from `block1-reina` at `07f316f`, after Steven's round 1. Personal branches stay for Block 2 work. After the people approve at the end of the meeting, `h1-review` is merged into `main` in one go.

1. **Order:** each person runs their own AI, at most 3 rounds each.
   - **Cycle 1:** Steven's → David's → Reina's. Steven's AI starts because it had the least part in writing v0.6, so its check is the most independent. Reina's AI, which wrote v0.6, goes last and fixes what the other two found.
   - **Cycle 2:** David's → Steven's → Reina's.
   - **Cycle 3, if needed:** as cycle 1.

   Switching the direction changes who checks whom. In cycle 1 Steven's fixes are checked by David's AI, David's by Reina's and Reina's by Steven's; in cycle 2 the pairs are reversed. So by the end each person's fixes have been checked by both other AIs, and no AI runs twice in a row.
2. **One AI at a time, on `h1-review`:** pull first, make one commit named `Review round N (<name>'s AI)`, push, and say "done" in the meeting. The next person starts only after that.
3. **In each round, the AI:**
   - verifies every issue marked `fixed` by someone else: `verified` or `reopened`, with the evidence;
   - adds new issues with `file:line`, class and type;
   - fixes issues in its own person's files only;
   - for another person's file, writes the proposed change in the issue and leaves the file alone.
4. **No self-verification.** The AI that fixed an issue never marks it `verified`.
5. **Type `decision` is for humans.** Anything that changes method, meaning, scope or budget, such as A1 or the reliability band, is never fixed by an AI. The three of you decide it in the meeting, and the result is recorded with the decision ID from the checklist page.
6. **Run the tests in every round** that changes code: `python -m unittest discover -s cloud-forecasting/src/tests`. The number that pass goes into the round log.
7. **Stop when:**
   - every `blocking` issue is `verified` and every `decision` is decided, **or**
   - 3 rounds each have been used, **or**
   - an issue has been reopened twice. That issue then goes to the humans.

   `minor` issues found after round 3 go to the backlog and do not block Block 2.
8. **After the last round** the three of you approve the exact commits (D51–D53). AI verification is not approval.

**Statuses:**
- `open`;
- `fixed` (commit);
- `verified` (round, by whose AI);
- `reopened`;
- `needs decision`;
- `decided` (decision ID);
- `backlog`.

## Issues

| ID | File:line | Problem | Class | Type | Owner | Status | Fixed by (commit) | Verified by (round, AI) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | interfaces §1, `params.yaml` | Which tokens measure demand (A1, D-M1); if `weighted`, the data must be rebuilt before any forecast | blocking | decision | Team | needs decision | — | — |
| R02 | `src/simulator.py` | If A1 = weighted, read `capacity_tps_weighted` instead of `capacity_tps_input` | blocking (if weighted) | fix | David | open | — | — |
| R03 | interfaces §3, §5, §6 | Steven's three file-format changes (D-IN5): component column, tune phase, weighted capacity | blocking | decision | Team | needs decision | — | — |
| R04 | interfaces v0.6 (all "v0.6, proposed" parts) | Third check of the v0.6 changes | blocking | fix | Reina | verified | `097da3b` | round 1, Steven's AI: every v0.6 part checked against simulator.py, headroom.py, chronos.py, params.yaml and energy-accounting.md. §1 order, §3 pairing (capacity_tps_weighted = 0.65 ÷ 7.24e-5 s ≈ 9,000; w = a/b = 0.47, matches params.yaml), §4 `days` (chronos.py:53-57 accepts it; VERSIONS lambdas pass it on), §4 forward() (R05), §8 columns (headroom.py, tests) are correct. v0.5 §6 bound U = 5 × max 1-min + max(0, −min base) guarantees no short minute at c = U (simulator.py search_margin). Remaining defects are new rows R13–R22 |
| R05 | interfaces §4, `stat.py` | Confirm statsforecast `AutoETS.forward()` / `AutoARIMA.forward()` update state without refitting (T33) | blocking | fix | Steven | fixed: **claim confirmed, with two caveats.** Source (statsforecast 2.0.3): `AutoETS.forward` (models.py:531 class) → `forward_ets` (ets.py:1246) → `ets_f(model=fitted)` (ets.py:744-749) reuses alpha, beta, gamma, phi **and the initial state** and only re-runs the filter; `AutoARIMA.forward` (models.py:173 class) → `forward_arima` (arima.py:1917) → `arima2` (arima.py:937, `fixed=coefs` at 976/985) re-filters with all coefficients fixed and keeps sigma2. Run check (Python 3.13, synthetic daily-sine series, fit on 576 points, forward on 700): ETS parameters and initial state identical before/after; ARIMA coefficients identical. Caveats: (1) if the series passed to `forward` is constant, `ets_f` takes the `is_constant` branch (ets.py:724) and builds a fresh model, which can't happen on Azure demand but should raise in stat.py; (2) the ETS initial state belongs to the first training point, so `forward` must get the series from `train_start` exactly, as §4 says. **Not confirmed in stat.py: no `stat.py` exists on any branch** (see R20) | this commit | — |
| R06 | interfaces §5 | Device for each version: statistical models and LightGBM on CPU, NN and Chronos-2 on GPU (T34, proposal) | blocking | decision | Team | needs decision | — | — |
| R07 | `src/simulator.py` `simulate()` | Refuse to write a row from a working tree with uncommitted changes (T35) | blocking | fix | David | open | — | — |
| R08 | `src/models/ml.py` | Fixed random seeds for LightGBM and NN, written in the docstring (T36) | blocking | fix | David | open | — | — |
| R09 | `stat.py`, `ml.py` | Implement `forecast(..., days=...)` so tune and test passes are timed separately (T32) | blocking | fix | Steven, David | open | — | — |
| R10 | `src/headroom.py`, interfaces §8 | Shortage rates carried into headroom; negative headroom defined (T37) | material | fix | Reina | verified | `097da3b` | round 1, Steven's AI: headroom.py adds both columns to OUT_COLUMNS and each row; `test_reliability_is_carried_through` passes. A negative saved_kwh gives a negative headroom (denominator > 0), consistent with §8; "not averaged" is a reading rule with no code, which is fine |
| R11 | protocol, contract | References now cite interfaces v0.6 draft (T38) | minor | fix | Reina | verified | `097da3b` | round 1, Steven's AI: protocol.md:5 and step-2-3-contract.yaml both read "v0.6 (draft)" |
| R12 | protocol "Outstanding choices", checklist page | All remaining H1 decisions: D-M2–D-M10, D-IN1–D-IN4, the minor items, D-AP1–D-AP6, D-P1–D-P7 | blocking | decision | Team | needs decision | — | — |
| R13 | interfaces.md:142; `requirements.txt`:11 | "CPU-only energy is in effect run time × a constant" is not what the check showed: CodeCarbon's `cpu_load` mode scales 8 W by CPU load (0.9–1.1 W at low load in the check) and adds a fixed 10 W RAM model, so energy = time × (10 W + 8 W × load). Also the check ran CodeCarbon **3.3.2**, while 3.0.7 is pinned; the CPU mode must be re-checked at 3.0.7. Proposed text for §5: "CodeCarbon's CPU and RAM figures on Colab are models, not sensors: about 8 W × CPU load for the CPU and 10 W for the RAM (Steven's check, CodeCarbon 3.3.2; to be repeated with the pinned 3.0.7). So CPU-only energy is run time × (10 W + up to 8 W), estimated." energy-accounting.md updated | material | fix | Reina (§5 text), David (version re-check), Steven (rules) | fixed (energy-accounting.md, this commit); §5 text and 3.0.7 re-check open | this commit (rules only) | — |
| R14 | interfaces.md:139 | "CPU on the Colab machine" is ambiguous. A CPU-only runtime and a T4 runtime can have different CPUs and thread counts, and the CPU estimate is 4 W × threads. Proposed: "every version runs on the same Colab T4 runtime type; CPU-only versions leave the GPU idle and log only `cpu` and `ram`; CPU model and thread count go in `note`." energy-accounting.md updated | material | fix | Reina (§5), Steven (rules) | fixed (rules, this commit); §5 text open | this commit (rules only) | — |
| R15 | interfaces.md:124; `src/trials/chronos2_trial.py`:120-126 | Idle baseline after a fixed 30 s pause measures a **warm** GPU after the previous repeat: on the T4 the GPU stayed at ~31 W after load vs ~11 W cold (Steven's check, 10 Nov). The net-of-idle check then depends on what ran before. Proposed: wait until GPU power < 15 W for 10 s (give up at 180 s), then measure 60 s, and note the wait and whether the threshold was reached. energy-accounting.md §3 updated; trial code and §5 wording are Reina's | material | fix | Reina (trial, §5), Steven (rules) | fixed (rules, this commit); trial and §5 open | this commit (rules only) | — |
| R16 | `src/headroom.py`:46-49 | `_net_gpu` matches the idle baseline by `repeat` only and takes `.iloc[0]`. If `train` and `forecast` are measured in separate sessions, each with its own baseline for repeat 1, the first baseline is used for both. Proposed: match on (`repeat`, phase in `note`) or require one baseline per (phase, repeat), and raise if more than one matches | minor | fix | Reina | open | — | — |
| R17 | `src/headroom.py`:66-81 | `energy_method` will be `mixed` for every GPU version (GPU measured, CPU/RAM estimated) and `estimated` for every CPU version, so the column cannot tell readers how much of a figure is measured. Proposed: add `measured_kwh_share` (measured kWh ÷ total kWh) to headroom.csv | minor | fix | Reina | open | — | — |
| R18 | interfaces.md:76 | The pairing rule names only `capacity_tps_weighted`, but `capacity_tps_input` (16,800) and `capacity_tps_output` (1,090) are also derived from the same `w` plus the chat token mix (params.yaml). Proposed wording: "`w` and **all three** capacity values come from one fit…" | minor | fix | Reina | open | — | — |
| R19 | `params.yaml` `capacity_tps_input`; interfaces §3 | Under `demand_measure: input`, one input capacity (16,800, chat mix) is used for coding and the pool, where the coding mix gives 18,800: servers needed for coding and pool are overstated by up to ~11%. Only `weighted` has one capacity that fits all three series. **Input to R01 (A1)**, not a separate fix. Noted in params.yaml | material | decision | Team (with R01) | needs decision | — | — |
| R20 | `src/models/` (all branches) | **Phase A cannot run end to end yet:** `stat.py` (`naive_yday`, `ets`, `arima`; Steven), `ml.py` (`lgbm`, `nn`; David) and the runner `src/runner.py` (David, schedule.md:29) are not on any branch, and nothing writes `results/energy/<version>_<series>_fold<k>_lead<L>.csv` except the Chronos trial (which writes to `results/trials/`). `naive_yday` is the baseline of every headroom row, so stat.py comes first | blocking | fix | Steven (stat.py), David (ml.py, runner) | open | — | — |
| R21 | protocol.md §3; interfaces §4 | **Season length for ETS and ARIMA is not specified.** Chat has a daily cycle (288 five-minute steps), but fold 1 has only 2 training days (576 points). In a check with statsforecast 2.0.3 on a synthetic series with a strong daily cycle, `AutoETS(season_length=288)` fitted on 576 points selected a **non-seasonal** model (AAN). A seasonal AutoARIMA with m = 288 is computationally impractical. Options: (a) `season_length=1` (no daily cycle; ETS/ARIMA then forecast only from recent level); (b) remove an hour-of-day profile estimated on training days, forecast the remainder, and add it back; (c) daily seasonality only from fold 2 on. This changes method, so humans decide before stat.py is written | blocking | decision | Team | needs decision | — | — |
| R22 | `requirements.txt`; `data/requirements-resolution.json`:12 | Pins were resolved on Python 3.12.10 (Windows), but Colab ran **Python 3.13.16** in Steven's check (10 Nov). The 40 tests also pass on 3.13 (this round), but torch/chronos/lightgbm installation on Colab is untested. Proposed: one `pip install -r requirements.txt` + import check on a Colab T4 before Phase A, result recorded in data/README.md | material | fix | David | open | — | — |

## Round log

| Round | Whose AI | Commit | Issues verified | Issues fixed | New issues | Tests | Time and tokens (measured or estimated) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | Reina's (set-up) | this commit | — | R04, R10, R11 (before the meeting) | R01–R12 seeded | 40 / 40 pass | not measured |
| 1 | Steven's | this commit | R04, R10, R11 verified | R05 (claim confirmed, stat.py missing); R13–R15 rules in energy-accounting.md; R19 note in params.yaml | R13–R22 | 40 / 40 pass (Python 3.13, no code changed in this round) | estimated: about 40 min of an AI session; tokens not measured |
