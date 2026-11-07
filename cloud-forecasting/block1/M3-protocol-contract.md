> **What this file is for:** the start-up instructions for the Block 1 role M3 (interfaces, protocol and contract), to hand to your AI along with block1/README.md. **Goal:** by 10 Nov, the interfaces are frozen, every open method decision is settled, and the protocol and Step 2–3 contract are ready for team approval.

# M3 — Interfaces, protocol and contract

**You own:** `cloud-forecasting/interfaces.md`, `cloud-forecasting/protocol.md`, `project/stages/step-2-3-contract.yaml`, the decision entries in `definitions.md`, and collecting approved decisions into `project/decisions.md`.
**You do not write:** code or data (M1), or parameter values (M2).
**Also read:** `definitions.md` (open decisions), `workflow.md`, `docs/step-2.md`, `docs/step-3.md`, `templates/stage-contract.yaml`, `templates/research-protocol.md`.

## Tasks, in order

1. **Interfaces (7 Nov, first).** Expand the interface section of `schedule.md` into `interfaces.md`: exact columns, types, file names, and the `forecast(series, fold, lead_min)` signature. Send it to M1 and M2 the same day; freeze it at H1.
2. **Settle open decisions.** Propose an answer for each; the team decides; record the result in `definitions.md`.
   - A1 tokens (recommended: input in the main analysis, output as a check).
   - A3 reactive baseline (recommended: leave out, named as a limitation).
   - A4: is there a second no-AI control?
   - B2 server defaults.
   - B3 PUE (recommended: exclude and state it).
   - C1: definition of "add up / overlap" (recommended: saving(A+B) − saving(A) − saving(B)).
   - C3 efficiency scaling (recommended: report both "forecaster only" and "idle power too").
   - C4 CO₂ line.
   - Refit rule (recommended: no refit between tune and test day).
   - Hyperparameters (recommended: fixed defaults).
   - Alibaba token conversion.
3. **`protocol.md`.** Turn `workflow.md` into the protocol, adding:
   - the time rules (only data ≤ decision time; test day never used for any choice; scaling fitted on training days only; fixed subsampling seed);
   - the stop rule and cut order from `schedule.md`;
   - a rule that nobody looks at test-day results before all choices are fixed.
4. **Contract.** Write a new `project/stages/step-2-3-contract.yaml` from `templates/stage-contract.yaml` for the cloud study (the bread-era draft is in `archive/bread-albert-heijn/stages/`; do not reuse it). It must give scope (Block 2 runs), time and compute budgets (use M2's run-time estimate), measurable acceptance checks and stop conditions.
5. **Review.** Send `protocol.md` to M1 and M2 to read; fix what they find.

## Deliverables

- **7 Nov:** `interfaces.md`.
- **By 10 Nov:**
  - `definitions.md` with every open box ticked or marked "deferred, with reason";
  - `protocol.md`;
  - `step-2-3-contract.yaml`;
  - a list of decisions for the H1 meeting to approve.

## Done when

At the H1 meeting, the team approves the protocol and the contract. You then add the approved decisions to `project/decisions.md` and merge the three branches.
