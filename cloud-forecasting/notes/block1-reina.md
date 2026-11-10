> **What this file is for:** Reina's Block 1 (M3) working notes: status of each deliverable, how to run the Chronos-2 trial on Colab, findings so far, and decisions proposed for the H1 meeting. **New (7 Nov):** Chronos-2 code works; one full fold takes 23–49 s on a 4-core CPU, so compute is not a bottleneck. The forecast horizon is corrected to 3 steps for a 10-minute lead.

# Block 1 — Reina (M3) notes

## Status (7 Nov)

| Deliverable | Status |
| --- | --- |
| `interfaces.md` | Draft v0.2: send to David and Steven today. v0.2 corrects `horizon_steps` |
| `protocol.md` | Draft v0.1: David and Steven review by 9 Nov |
| `project/stages/step-2-3-contract.yaml` | Draft v0.1: approve at H1; budget fields are estimates |
| Open decisions | Proposed answers are in protocol.md, "Outstanding choices"; the team decides at H1 |
| Chronos-2 trial | Code ready and tested on CPU (`src/models/chronos.py`, `src/trials/chronos2_trial.py`). **Colab GPU run pending**: needs kickoff approval, plus Steven's energy-accounting rules for labelling |

## Findings

1. **Horizon correction.** At decision time t the last complete interval is [t−5, t), so a target starting at t+10 is **3 steps** ahead, not 2. The fix is in interfaces.md v0.2, protocol.md §3.4 and workflow.md step 5; David's simulator and every model must use `horizon_steps = lead_min // 5 + 1`.
2. **Chronos-2 speed.** One full chat fold (576 forecasts covering the tune and test day, batch 64) took **22.9 s (fold 1) and 48.8 s (fold 4)** on a 4-core CPU in Claude's sandbox. Fold 4 has a longer context, hence the longer time. These are CPU wall times only; there was no energy measurement on that machine. On Colab GPU, Block 2's Chronos-2 runs (4 folds × 3 repeats) should take minutes, so H2's "start long jobs by 14 Nov" is not at risk for Chronos-2. The neural network is still unknown.
3. **Pinned model:** `amazon/chronos-2` revision `29ec3766d36d6f73f0696f85560a422f50e8498c` (last modified 2026-06-05), run with chronos-forecasting 2.3.2. Send the versions to David for `requirements.txt`.
4. **Point forecast** for Chronos-2 = the median (0.5 quantile); the 99% goal uses the 0.99 quantile. One call gives both, so both versions share the same energy log.

## Running the Chronos-2 trial on Colab (after kickoff approval)

1. Open Colab → Runtime → Change runtime type → **GPU**.
2. In a cell, clone the repo, switch to the `block1-reina` branch, and install:
   ```
   !git clone https://github.com/reinafeng2006/AI-asset-management.git && cd AI-asset-management && git checkout block1-reina
   %cd AI-asset-management/cloud-forecasting
   !pip -q install "chronos-forecasting==2.3.2" pynvml codecarbon pandas
   ```
3. Run: `!python -m src.trials.chronos2_trial --series chat --fold 1 --repeats 3`
4. The run writes `results/trials/chronos2_trial_chat_fold1.md` (GPU type, time, memory, NVML energy, CodeCarbon estimate, Block 2–3 time estimate), forecasts in `results/forecasts/`, and an energy log in `results/energy/`.
5. Commit the trial note and the energy log to `block1-reina`. The forecasts are feasibility output, not results (protocol §6).

## Proposed decisions (for H1)

See the table "Outstanding choices" in `protocol.md`. Once the team approves them, record them in `definitions.md` and `project/decisions.md`.

## Sent to others

- **Steven:** my Chronos-2 trial needs `notes/energy-accounting.md` (labelling rules).
- **David:** please add `chronos-forecasting==2.3.2` and the pinned model revision to `requirements.txt`; the simulator should use `horizon_steps = lead//5 + 1`.

## Session handoff (10 Nov 2026, H1 day)

For the next Claude session working on this repo.

**Where things are:**
- **Proposal:** final, v1.3 (D42).
- **Schedule:** v3, with roles David M1, Steven M2, Reina M3 (D48). Machine: Colab GPU (D49).
- **Reina's Block 1 work** is on branch `block1-reina`, not yet merged: interfaces v0.2, protocol v0.1, contract v0.1, the Chronos-2 module and trial script.
- **Other branches** seen on origin: `david/capacity-energy-issue` and `david/simple-workflow-diagram`. Check what they contain. No `block1-david` or `block1-steven` branch was visible on 10 Nov.

**Open at H1:**
- Team decisions on the protocol's "Outstanding choices"; the most important are A1, C1, C3 and the reliability band.
- Approval of the protocol and contract (fill `freeze_record` and `human_authorization`).
- Kickoff approval of the two small runs.
- Steven's `params.yaml` and `notes/energy-accounting.md`.
- David's data, simulator and `requirements.txt`. The simulator must use `horizon_steps = lead//5 + 1`.
- Whether `src/common.py` stays with Reina or merges into David's code.

**Not done here:** the Chronos-2 trial on a Colab GPU (needs Reina on Colab), and an independent protocol walkthrough (suggested: a fresh subagent before or at H1).

**Next actions:** (1) hold the H1 meeting; (2) record the approved decisions in `definitions.md` and `project/decisions.md`; (3) merge the three branches into `main`; (4) start Block 2 on 11 Nov.
