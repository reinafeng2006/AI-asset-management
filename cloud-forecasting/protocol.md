> **What this file is for:** the executable research protocol (Step 2) for the cloud study. It fixes, before any test-day result is seen, what we run, in what order, under which time rules, and how results may be read. **New:** draft v0.1 (7 Nov 2026, Reina, M3), built from workflow.md, D26–D49 and interfaces.md v0.1. It corrects the forecast horizon to 3 steps for a 10-minute lead time, and proposes answers to the open decisions for team approval at H1.

# Research protocol — cloud forecasting (Step 2)

**Status:** draft, ready for team review (David, Steven) · **Version:** 0.1 · **Question:** proposal v1.3 (D41–D42), RQ1–RQ3 · **Contract:** `project/stages/step-2-3-contract.yaml` v0.1 (draft)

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

**Needs human approval at H1:** the proposed decisions in "Outstanding choices" below, the contract, and the result-viewing rule (§5).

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
5. **Margin:** tuned on the tune day to the smallest value with ≤1% short minutes (interfaces.md §6). The modes are: constant for exact versions, hour-of-day for `control_hod`, and an additive correction for `*_q99`.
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
| T2 | Models are fitted on training days only. They are not refitted between the tune day and the test day |
| T3 | Hyperparameters are fixed in the code before any run; they are never chosen using the tune day or the test day |
| T4 | Any scaling or normalisation is fitted on training days only |
| T5 | Margins are tuned on the tune day only. The test day never influences any choice |
| T6 | The shortage target and its checks on the test day use only that day's minutes |
| T7 | Shared and separate servers are compared on the same test days (15–16 May), each using only earlier data |
| T8 | Subsampling uses fixed seeds and is applied once to the whole series before splitting |
| T9 | Days are UTC calendar days |

### 5. Evaluation and reading results

- **Primary outcome:** spare server-hours (and idle kWh under the switch-off assumption) on the test day, at the shortage rate actually reached. Comparisons are valid only between runs whose reached shortage rate is within the same band; the band is set in "Outstanding choices".
- **Secondary outcomes:** forecast WAPE, model energy, and headroom.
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
| Point forecast for Chronos-2 | Minor | Median (0.5 quantile) | Reina |
| Alibaba token conversion | Minor (extension) | Rate × mean input tokens per request from `chunk-i-dataset.json`, per window | Reina |
| Capacity value | Material | Pending Steven's source (`params.yaml`) | Steven |

## Independent review

**Reviewers:** David and Steven read this protocol by 10 Nov. Both took part in parts of the design, so this is not a fully independent walkthrough; we state that, and the H1 meeting acts as the challenge step.

**Findings:** *(to fill)*

## Final human decision

**Protocol approval, version, date:** *(H1 meeting)*

**Implementation scope and budget:** covered only if the contract is approved at the same meeting.
