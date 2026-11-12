> **What this file is for:** the executable research protocol (Step 2) for the cloud study. It fixes, before any test-day result is seen, what we run, in what order, under which time rules, and how results may be read. **New:** draft v0.2 (10 Nov 2026, Reina, M3). It fixes four blocking gaps found by the independent H1 walkthrough (`notes/h1-protocol-walkthrough.md`): a pre-set rule for deciding which option wins (§5), "fit once, then filter forward" for every model (T2, T4), a fully specified margin search (§3.5 → interfaces §6), and the split of the contract into a validation batch followed by formal runs. v0.1 (7 Nov) corrected the forecast horizon to 3 steps for a 10-minute lead. The new rules are proposals for team approval at H1.

# Research protocol — cloud forecasting (Step 2)

**Status:** draft, ready for team review (David, Steven) · **Version:** 0.2 · **Question:** proposal v1.3 (D41–D42), RQ1–RQ3 · **Interfaces:** `interfaces.md` v0.6 (draft) · **Contract:** `project/stages/step-2-3-contract.yaml` v0.2 (draft)

## Decision summary

**Approach.** We simulate a provider that, every 5 minutes, decides how many GPU servers to run 10 minutes later. It uses each forecasting version plus a tuned margin, on real Azure demand. Options are compared at comparable reliability: margins are tuned toward ≤1% short minutes on a separate day. The outcome is spare server-hours, which equal idle electricity only under the switch-off assumption (D31). For a bigger model, headroom = extra idle electricity saved ÷ extra forecasting electricity, both measured against copy-yesterday.

**Alternatives set aside**, each with its reason:
- A reactive scaling baseline (A3): proposed to leave out and name as a limitation.
- Tuning hyperparameters: fixed defaults instead, to protect the test days.
- Refitting models between the tune day and the test day: rejected, because the margin would no longer match the model.
- BurstGPT as training data: rejected in D29.

**Key assumptions:**
- Spare servers can be switched off.
- Every server has the same capacity (one sourced tokens/s value).
- Demand is measured in tokens (A1).
- Redeploying a model takes 10 minutes [SageServe], and every model uses the same lead time.
- Energy is measured on one Colab GPU type (D49).

**Needs human approval at H1:** the proposed decisions in "Outstanding choices" below, the decision rule and the result-viewing rule (§5), the margin search (interfaces §6), and the contract.

## Full executable protocol

### 1. Intended conclusions and prohibited interpretations

**We may conclude:**
- for traffic like the series we test, which option uses the fewest spare server-hours at comparable reliability, and whether the options add up;
- each model's headroom across fleet size and AI efficiency;
- as an extension, whether the winner changes across demand structures.

**We may not claim:**
- Microsoft's or Alibaba's actual waste or savings;
- that spare server-hours are saved electricity when servers would be lent to other work;
- any result that relies on placeholder parameters (`params_status = placeholder`);
- the energy of forecasters on hardware other than the one we measured.

### 2. Data and inputs

| Input | Version / evidence | Owner |
| --- | --- | --- |
| Azure LLM Inference Trace 2024, chat and coding | sha256 in `data/README.md`; checked twice (D27, checklist item 7) | David |
| Demand series, fold calendar | `data/processed/`, `folds.csv` (interfaces.md §1–2) | David |
| Capacity, w, idle power | `params.yaml` with source, range and status (interfaces.md §3) | Steven |
| Chronos-2 | `amazon/chronos-2`, revision `29ec3766d36d6f73f0696f85560a422f50e8498c` | Reina |
| Libraries | `requirements.txt`, exact versions | David |
| Alibaba ServeGen, BurstGPT (extensions only) | Commit and sha256 pinned in `data/README.md` | David (archive), Reina (use) |

### 3. Procedure

1. **Series:** chat, coding and pool (12–16 May). Demand is in tokens per `demand_measure`. Decisions are made on 5-minute intervals and shortage is checked on 1-minute intervals.
2. **Folds (D36):** train on days 1…k, tune on day k+1, test on day k+2. Test days are chat 15–18 May, coding 13–16 May and pool 15–16 May. The **main result uses all folds**. A **pre-declared check** drops fold 1 (2 training days); if the ranking changes, we report it.
3. **Versions (10), the same for every series:**
   - exact goal: `naive_yday`, `ets`, `arima`, `lgbm`, `nn`, `chronos2`;
   - 99% goal: `lgbm_q99`, `nn_q99`, `chronos2_q99`;
   - no-AI control: `control_hod`.
4. **Forecast:** for every 5-minute interval of the tune day and the test day, the decision time is `t = target_start − lead`. The last known interval is `[t−5, t)`, so the target is **lead/5 + 1 steps** ahead: 3 steps at 10 min, 2 at 5 min and 4 at 15 min. *(Correction: workflow.md and earlier notes said 2 steps for 10 min.)*
5. **Margin:** tuned on the tune day to the smallest value with at most 14 of 1,440 short minutes (1%), by bisection on one scalar. It may be negative. The full algorithm is in interfaces.md §6, "Margin search". The modes are: constant for exact versions; hour-of-day for `control_hod`, where the shape comes from the training days' copy-yesterday errors and only the level is tuned; and an additive correction for `*_q99`.
6. **Test:** apply the tuned margin on the test day and write one `runs.csv` row per run.
7. **Energy:** log train and forecast energy on the Colab GPU with 3 repeats and use the median. GPU energy is measured with NVML; CPU and RAM are estimated by CodeCarbon. What counts follows `notes/energy-accounting.md`.
8. **Headroom:** run `src/headroom.py` (interfaces.md §8).
9. **Variations (Block 3):**
   - re-simulate only: capacity ×½ and ×2, and weighted tokens;
   - re-forecast: lead time 5 and 15 min;
   - fleet size: requests subsampled at fixed seeds before any split;
   - AI efficiency ×2 and ×10: rescale.
10. **Extensions (only if H4 is met):** Alibaba m-large (10-minute steps, so a 10-min lead time is 2 steps by the same rule) and BurstGPT, using the same pipeline with only training and tuning redone. Any adjustment the data force is written here before the first extension run.

**Reproducibility:** every `runs.csv` row records `code_commit` and `params_status`. Forecast and energy files follow interfaces.md. Results can be rebuilt from a clean checkout with `requirements.txt`.

### 4. Time rules (no look-ahead)

| # | Rule |
| --- | --- |
| T1 | A forecast for a target interval uses only intervals with `interval_start < decision_time`, where `decision_time = target_start − lead` |
| T2 | **Fit once, then filter forward.** Model parameters are estimated on training days only and never re-estimated. At each decision time any model may take in observations before that time as inputs (ETS/ARIMA state, lag features, Chronos-2 context) without changing parameters (interfaces §4) |
| T3 | Hyperparameters are fixed in the code before any run; they are never chosen using the tune day or the test day |
| T4 | Scaling constants that are part of a fitted model are fitted on training days only. Normalisation computed only from the input window before the decision time (Chronos-2) is allowed |
| T5 | Margins are tuned on the tune day only. The test day never influences any choice |
| T6 | The shortage target and its checks on the test day use only that day's minutes |
| T7 | Shared and separate servers are compared on the same test days (15–16 May), each using only earlier data |
| T8 | Subsampling uses fixed seeds and is applied once to the whole series before splitting |
| T9 | Days are UTC calendar days |

### 5. Evaluation and reading results

- **Primary outcome:** spare server-hours (and idle kWh under the switch-off assumption) on the test day, at the shortage rate actually reached.
- **Secondary outcomes:** forecast WAPE, model energy, and headroom.

**Decision rule (fixed before any post-H1 viewing; proposed for H1 approval).** With 4 test days per series (2 for the pool) we make no significance claims. All statements are descriptive, and each is read from a rule set in advance:

1. **Main statistic** per version and series: the *total* spare server-hours over all of that series' test days (folds), together with the *pooled* short-minute share over all test-day minutes. Per-fold values are always reported alongside.
2. **Comparable reliability.** A version enters a ranking claim only if its pooled short-minute share lies in the approved band (proposed 0.5%–2%). Versions outside the band are reported in every table with a flag and are excluded from "wins" claims.
3. **A beats B** (*positive*) if, with both in the band, A has lower total spare server-hours **and** lower spare server-hours in at least 3 of 4 folds (2 of 2 for the pool). **B beats A** (*negative*) by the same rule reversed. Anything else is *inconclusive* and is reported as such, with the size of the difference.
4. **The three options** are each measured as a saving against `naive_yday` on separate servers. Bigger forecaster = `chronos2` (the largest model, declared now so the choice does not depend on test results) versus `naive_yday`; every other exact-goal model is also reported against `naive_yday`. Smarter goal = `*_q99` versus its exact twin. Sharing = pooled versus separate servers on 15–16 May only, both with the same version. The "most savings" option is the one that beats the other two under rule 3 on the series where all three are measured. If no option beats both, the answer is "no single winner" (inconclusive).
5. **Headroom > 1** (*positive*) if the median headroom across folds is above 1 and headroom is above 1 in at least 3 of 4 folds. Below 1 by the same rule is *negative*; anything else is *inconclusive*. A claim needs measured energy for both versions; with estimated energy it is labelled "estimated".
6. **Robustness:** the pre-declared drop-fold-1 check (§3.2) applies rules 1–5 to folds 2–4 (requiring 2 of 3 folds). If a conclusion changes, both are reported, and the main result stays the all-fold one.
- **Result-viewing rule:** before the protocol and contract are approved at H1, nobody looks at test-day results except the two approved Block 1 checks. After H1, results may be read as they arrive, but methods, margins, criteria and stop rules do not change because of them. Any change is a versioned amendment (§10), and all affected runs are redone.

### 6. Pilot evidence

The A1 token check (`checks/token_check.py`) is reused, as are Steven's data checks (checklist items 1, 3, 6, 7, 15) and the Block 1 Chronos-2 trial (`src/trials/chronos2_trial.py`). The trial is a feasibility check of time, memory and energy method. **Its forecasts are not results** and are regenerated in Block 2.

### 7. Stop rules, budget and checkpoints

Hard deadlines and gates are in `schedule.md`:
- H1 10 Nov: inputs and protocol frozen;
- H2 14 Nov: long jobs started;
- H3 18 Nov: Stages 1–2 done;
- H4 23 Nov: 30 configurations done;
- H5 30 Nov: results frozen.

**Stop rules:** Stage 3 runs only if Stage 2 is done by 18 Nov; extensions run only if Stage 3 is done by 23 Nov; anything unfinished on 30 Nov is dropped and reported. The compute budget is in the contract.

### 8. Pre-approved fallbacks

**Cut order when time is short:** extensions → variations → the neural network → fold 1. Each cut is logged in `project/decisions.md` at the next gate meeting.

**Other fallbacks:**
- If Chronos-2 cannot be run or measured, use Chronos-Bolt (0.9 output plus margin).
- If `params.yaml` still has placeholders at H1, Block 2 may run, but those rows are marked placeholder and must be re-simulated once values are sourced. Forecasts do not change, so only the simulator reruns.

### 9. Pause rules

Pause and ask the team before continuing if:
- a time rule (§4) was broken;
- an interface (interfaces.md) has to change after H1;
- a source used for a parameter turns out wrong;
- the reached shortage rate is far from 1% for most runs, so comparisons would not be at comparable reliability.

### 10. Amendments

Each change gets a new protocol version, an entry in `project/decisions.md`, and a list of affected runs, which are then redone.

## Outstanding choices (proposed answers; team decides at H1)

| Issue | Material? | Proposed answer | Owner |
| --- | --- | --- | --- |
| A1 which tokens | Material | `input` in the main analysis; `output` as a check (evidence: `definitions.md` A1, coding output median 8 tokens) | Team |
| A3 reactive baseline | Minor | Leave out; named as a limitation in the proposal and report | Team |
| A4 second no-AI control (percentage of recent load) | Minor | Leave out unless time allows; `control_hod` is the control | Team |
| B2 server defaults | Minor | Off = 0 W; switching costs excluded; 1.86 kW from a training node (Steven to confirm); sharing assumes the same model on both services | Steven → Team |
| B3 PUE | Minor | Exclude and state it (Steven's evidence) | Steven → Team |
| C1 "add up / overlap" | Material | Interaction = saving(A+B) − saving(A) − saving(B), on the same test days | Team |
| C3 "AI more efficient" | Material | Report both: forecaster energy only ÷2/÷10, and idle power ÷2/÷10 as well | Steven → Team |
| C4 CO₂ line | Minor | One line with a stated grid factor, report only | Team |
| Comparable-reliability band | Material | Treat runs as comparable when the reached shortage rate is between 0.5% and 2%; report all runs either way | Team |
| Decision rule for "which option wins" (§5) | Material | Totals over folds, in-band only, win = lower total and lower in ≥3 of 4 folds, otherwise inconclusive | Team |
| Using new observations (T2, T4) | Material | "Fit once, then filter forward" for every model; same 3-step horizon for all | Team; Steven and David confirm feasibility for ETS/ARIMA and LightGBM/NN |
| Margin search and `control_hod` shape (interfaces §6) | Material | Bisection on one scalar, negative allowed, 1/100 server resolution; `control_hod` = training-day 99th-percentile hourly error shape + tuned level | Team; David implements |
| Validation batch before formal runs (contract v0.2) | Material | Chat fold 1, all 10 versions end to end, by 12 Nov; formal-execution decision recorded 12 Nov | Team |
| Point forecast for Chronos-2 | Minor | Median (0.5 quantile) | Reina |
| Alibaba token conversion | Minor (extension) | Rate × mean input tokens per request from `chunk-i-dataset.json`, per window | Reina |
| Capacity value | Material | Pending Steven's source (`params.yaml`) | Steven |

## Independent review

**Reviewers:** David and Steven read this protocol by 10 Nov. Both took part in parts of the design, so this is not a fully independent walkthrough; we state that, and the H1 meeting acts as the challenge step.

**Findings:** *(to fill)*

## Final human decision

**Protocol approval, version, date:** *(H1 meeting)*

**Implementation scope and budget:** covered only if the contract is approved at the same meeting.
