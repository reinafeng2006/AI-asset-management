> **What this file is for:** the only list the people need to read between meetings: every open choice that can change a result (how models are built, parameter values and sources, how data is obtained, how results are measured, scope and budget), plus any AI fix that moved numbers. Each has plain-language options, evidence and a recommendation. **New (12 Nov 2026):** seeded from the review register and Steven's round 1; the relay keeps it current.

# Decisions waiting for the people

The full H1 list, 41 items, is on the [checklist page](https://claude.ai/artifact/S9KGvD9GMLGEoCDKok4Gsy). This file holds the ones the review rounds have raised so far, most urgent first.

| # | Decision | Why it matters for results | Options | AI recommendation | Register |
| --- | --- | --- | --- | --- | --- |
| 1 | **When and how Phase A runs, now that `stat.py`, `ml.py` and the runner do not exist yet** | Without them no forecast or result row can be produced. The 12 Nov target for the test batch cannot be met | (a) New date for the full test batch. (b) A first test batch with the models that exist (copy-yesterday + Chronos-2) as soon as the simulator path is checked, the rest after. (c) Keep 12 Nov and cut models | (b): it tests the whole pipeline early without waiting for every model. Set a date for (a) at the same time | R20 |
| 2 | **Which tokens measure demand** (A1) | It changes every demand number, the capacity used and therefore every server count | Input / output / weighted (0.47 × input + output) | Weighted: one capacity fits chat, coding and the pool; this also removes R19 (input capacity overstates coding by up to about 11%) | R01, R19 |
| 3 | **Season length for ETS and ARIMA** | It decides what the statistical models can learn. Chat has a daily cycle (288 five-minute steps), but fold 1 has only 2 training days | Steven's round 1 gives the evidence; the options are to be written by the next relay leg | — (to be written) | R21 |
| 4 | **Steven's three file-format changes** (D-IN5) | Without them measured and estimated energy cannot be kept apart, and weighted demand would use the wrong capacity | Accept all three / some / none | Accept all three | R03 |
| 5 | **Device for each version** | Energy depends heavily on the device | Proposed: statistical models and LightGBM on CPU, NN and Chronos-2 on GPU, all on the same Colab T4 runtime (Steven's R14) | Accept the proposal | R06, R14 |
| 6 | **Adopt the automated relay** (this process) and let fixers fix `auto` issues in anyone's file | Saves the people's time; changes the file-ownership rule | Adopt / adopt with ownership kept / keep the hand-run rounds | Adopt; owners see every change in the run log | board AI-26 |

**Fixes that moved numbers (`notify`):** none yet.
