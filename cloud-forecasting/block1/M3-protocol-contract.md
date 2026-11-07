> **What this file is for:** start-up instructions for Block 1 role M3 (Reina: interfaces, protocol, contract and the Chronos-2 trial), to give to your AI along with block1/README.md. **Goal:** by 10 Nov, frozen interfaces, every open method decision settled, the protocol and Step 2–3 contract ready for approval, and Chronos-2's real run time known.

# M3 (Reina) — Interfaces, protocol, contract, Chronos-2 trial

**You own:**
- `cloud-forecasting/interfaces.md` and `protocol.md`;
- `project/stages/step-2-3-contract.yaml` (new; the bread-era draft is in `archive/` and is not reused);
- decision entries in `definitions.md`, and collecting approved decisions into `project/decisions.md`;
- `src/models/chronos.py` (from the trial onward);
- `notes/block1-reina.md`.

## You need

| What | From | When |
| --- | --- | --- |
| `chat_5min.csv` + `folds.csv` | David | 8 Nov |
| `requirements.txt` | David | 8 Nov |
| `notes/energy-accounting.md` | Steven | 8 Nov |
| `params.yaml` + B3/C3 evidence | Steven | 9 Nov |
| Machine choice | team | 7 Nov |

## Others need from you

| What | Who | When |
| --- | --- | --- |
| `interfaces.md` | David, Steven | **7 Nov evening** |
| A1 decision | David | 9 Nov |
| `protocol.md` draft for review | David, Steven | 9 Nov |
| Chronos-2 run-time estimate | contract, H2 check | 9 Nov |

## Tasks, in order

1. **`interfaces.md`** (7 Nov, first). Expand the Interfaces section of `schedule.md`: exact columns and types, file names, the `forecast(series, fold, lead_min)` signature, the energy-log format, and the `runs.csv` columns.
2. **Settle open decisions with the team** and record them in `definitions.md`:
   - A1 tokens: recommended input main, output as a check;
   - A3 reactive baseline: recommended leave out, named as a limitation;
   - A4: whether to add a second no-AI control;
   - B2: server defaults;
   - B3: PUE (Steven's evidence);
   - C1: "add up" = saving(A+B) − saving(A) − saving(B);
   - C3: efficiency scaling (Steven's evidence);
   - C4: whether to include a CO₂ line;
   - refit between tune and test: recommended no;
   - hyperparameters: recommended fixed defaults;
   - Alibaba token conversion.
3. **Chronos-2 trial** (after kickoff approval).
   - Install Chronos-2 with the pinned revision.
   - Forecast one chat fold at 5-min steps, 10 min ahead, both point and 0.99 quantile.
   - Log time, memory and energy by Steven's rules.
   - Estimate the full Block 2 run time. Flag it if starting on 14 Nov would not finish by 18 Nov.
4. **`protocol.md`** from `workflow.md`, adding:
   - time rules: only data up to decision time; test days never used for choices; scaling fitted on training days; fixed subsampling seed;
   - the stop rule and cut order;
   - a no-peeking rule: nobody looks at test results before all choices are fixed.
5. **Contract.** Write a new `step-2-3-contract.yaml` from `templates/stage-contract.yaml`, with scope (Block 2), time and compute budgets (using the trial's run time), acceptance checks and stop conditions.
6. **Review.** David and Steven read `protocol.md`; fix what they find.

## Done when

At H1, the team approves the protocol and contract. Then add the approved decisions to `project/decisions.md` and merge the three branches.
