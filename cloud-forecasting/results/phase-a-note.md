> **What this file is for:** the run record of Phase A (chat fold 1, approval D70), newly recording how the run was interrupted and resumed, how the first four `runs.csv` rows were written and checked, and the repeat-consistency log lines that were not committed (R106, R107); it holds no energy, spare server-hour, idle kWh, saving or headroom value.

# Phase A run record (chat fold 1)

Written 14 Nov 2026 (relay leg 13, batch 1). Commit hashes below were checked with `git cat-file -t` (both are commits).

## How the run went

- **Code and approval.** Phase A ran at commit `9776dcd` (`9776dcda1f373a502207209b23cc5bc7ac30edee`, the `code_commit` of all 8 rows in `runs.csv`) under approval D70, on a Colab T4 runtime. The results were committed in `a84b04d`.
- **Interruption and resume.** A Colab disconnect interrupted the runner after `nn`. It was resumed once with `--versions nn_q99,chronos2,chronos2_q99,control_hod` (the exact flag as given to the relay; commit `a84b04d` records "resumed once after a Colab disconnect (nn_q99 onward)").
- **The first four rows (R106).** The `runs.csv` rows for `naive_yday`, `lgbm`, `lgbm_q99` and `nn` were written in a notebook cell using the runner's own `tune_margin`/`simulate` calls, not by the runner itself. The independent check of Phase A recomputed them and found them string-identical to what the runner computes (register row R106, logged in commit `8403805`).

## Repeat consistency (R107)

Only repeat 1's forecasts are kept; repeats 2 and 3 are compared with it and the result is printed, not saved (`src/runner.py`:259-266). That printed log was not committed. The lines below record it.

**Supplied by Reina from her Colab log; not independently verified by an AI:**
- "repeat 2/3: max relative point difference vs repeat 1 = 0" for `naive_yday`, `lgbm`, `lgbm_q99`, `nn`, `nn_q99` and `chronos2_q99` (`chronos2` shares `chronos2_q99`'s call).
- "chronos2_q99: model load 17.8 s (timed separately; not counted in any phase)".
