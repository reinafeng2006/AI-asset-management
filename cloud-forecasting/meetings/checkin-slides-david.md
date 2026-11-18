> **What this file is for:** David's text for the 19 Nov check-in talk, slide 3 "How we test it: real demand, simulated servers" (2:00) and his line on slide 6, with the file behind every number, so the Canva page can be built and cross-checked (by Reina) from one source. **New (17 Nov 2026, David's AI):** first version; no result numbers (D80); the simulator test count was re-counted (34, not the 25 in `checkin-2026-11-19.md`).

# Check-in slides: David

## Slide 3: How we test it: real demand, simulated servers

- Real demand: Azure's public LLM inference trace, chat and coding, one week each (44.1 million requests)
- Every 5 minutes, a forecaster predicts demand 10 minutes ahead and we switch on enough GPU servers for it, plus a safety margin
- Then real demand arrives, minute by minute: a "short minute" means too few servers; spare servers are wasted energy
- We count both: short minutes (target at most 1%) and spare server-hours
- Each version is trained on earlier days, its margin tuned on the next day, and judged on the day after: 4 test days per service
- My part: data frozen with checksums, simulator (34 tests pass), runner and ML models (LightGBM, small neural net): ran end to end in Phase A

**Diagram (one row, left to right, from `cloud-forecasting/workflow.md` steps ②–⑧):**
`Azure trace (per minute)` → `Forecast 10 min ahead (every 5 min)` → `Servers on = ⌈(forecast + margin) ÷ capacity⌉` → `Real demand arrives` → `Count: short minutes · spare server-hours`. Under the arrows, a small timeline: `train days → tune day (set margin) → test day (judge)`.

Footer: David · 2:00 · page 3

Speaker notes:
Our question needs a fair test, so we use real demand and simulated servers. The demand is Microsoft Azure's public trace of LLM requests: one week of a chat service and one week of a coding service, about 44 million requests in total. We count demand in tokens, weighting input and output tokens by how much work they cost.

The simulator plays the provider. Every five minutes it asks a forecaster: how much demand will there be ten minutes from now? Ten minutes is roughly how long a GPU server takes to start. It then switches on enough servers for that forecast, plus a safety margin. Then the real demand arrives, minute by minute. If the servers are not enough in a minute, that minute is "short": users wait. Every server that was on but not needed is spare, and spare servers still use electricity.

So for every forecaster we count two things: short minutes, and spare server-hours. The margin is tuned so that at most one percent of minutes are short, and it is tuned on a separate day, never on the day we judge. Each version trains on earlier days, sets its margin on the next day, and is judged on the day after that. One week gives four test days per service.

Where my part stands: the data is frozen with checksums, so anyone can rebuild exactly what we used. The simulator has thirty-four passing tests. The runner and my two machine-learning forecasters, LightGBM and a small neural network, ran end to end in Phase A. Next, I run them on the remaining three days.

Sources:
| Number | File |
| --- | --- |
| one week each; chat 12–18 May 2024, coding 10–16 May 2024 | `cloud-forecasting/data/README.md`:20–24 |
| 44.1 million requests (27,303,999 chat + 16,803,695 coding) | `cloud-forecasting/data/README.md`:28 |
| every 5 minutes (decision interval) | `cloud-forecasting/src/simulator.py`:91 (capacity × 300 s per interval); `workflow.md` step ⑤ |
| 10 minutes ahead | `cloud-forecasting/params.yaml`:55 (`lead_min_main: 10`) |
| at most 1% short minutes | `cloud-forecasting/params.yaml`:56 (`shortage_target: 0.01`) |
| short minute = demand above servers × capacity in a minute | `cloud-forecasting/src/simulator.py`:93 |
| 4 test days per service (chat 15–18 May, coding 13–16 May) | `cloud-forecasting/data/README.md`:97 |
| frozen with checksums (sha256) | `cloud-forecasting/data/README.md`:32–48; `cloud-forecasting/data/SHA256SUMS` |
| 34 simulator tests pass | re-counted 17 Nov 2026: `python -m unittest src.tests.test_simulator src.tests.test_independent_simulator` (32 + 2) → "Ran 34 tests … OK" |
| ran end to end in Phase A (status, not a result) | `cloud-forecasting/results/phase-a-note.md` (run facts only) |

No Phase A result value is on this slide or in these notes (D80).

## Slide 6: Who did what (David's line)

David: built the shared code: the demand data and test-day split, the server simulator and margin tuning, the runner, and the LightGBM and neural-network forecasters, with their tests.

Sources: `cloud-forecasting/schedule.md`:24 ("David (CS) builds the shared code and the ML models"); files `data/prepare_demand.py`, `src/simulator.py`, `src/runner.py`, `src/models/ml.py`, `src/tests/`.

## David's answers for the meeting (18 Nov 2026, given by David to his AI)

| Item | Answer |
| --- | --- |
| #3 D52 | Confirm all choices |
| #5 field-log consent (D-P5) | Yes |
| #26, #29, #34 veto windows | Keep all three (no veto) |
| #25 option C band check | (a) combined short-minute share, each fleet's share also reported |
| Class question (page 7) | Candidate 4: "We have four test days per service and make no significance claims; a version wins only if it is better in total and on at least 3 of 4 days. Is that convincing enough?" (`data/README.md`:97; protocol §5 rule 3) |
| Colab env check | pending: David runs `data/colab_env_check.py` on a Colab T4 |
| Canva page 3 | done 18 Nov: page 3 (six lines, diagram, timeline, speaker notes) and David's column on page 6 filled in the shared design; title shrunk to 64 px and footer moved to the bottom to fit, matching page 6's footer style; no other page touched. The .pptx stays as a backup |
| Steven's page 4 and column | built by David's AI on 18 Nov at Steven's request (Steven's OK given to David in chat); text in `checkin-slides-steven.md`. David cannot check his own build, so Reina (or Steven) cross-checks it |
