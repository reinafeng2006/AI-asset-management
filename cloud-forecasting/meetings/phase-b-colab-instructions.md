> **What this file is for:** the step-by-step instructions for each person to run their share of Phase B (chat folds 2–4, approval D79) on their own Colab T4 runtime, with the exact commands, what to commit after every group, what to do if Colab disconnects, and what to report to the team. **New (17 Nov 2026, Reina's AI):** written when Reina asked for the Colab work to be started; it follows D79 and the runner's own rules, and adds one practical choice that is the AI's proposal (each person pushes to their own branch so three people's results do not conflict).

# Phase B on Colab: instructions

**Authority.** Phase B (chat folds 2–4, 8 versions, 3 energy repeats) is authorised by **D79** (`project/decisions.md`). Use `--approval D79` in every command. Do not run anything outside this list. Results may be read as they arrive, but no method, margin, criterion or stopping rule changes because of them (D70). Fold 1 is not rerun.

## Who runs what

| Person | Versions, in this order | Folds |
| --- | --- | --- |
| David | `nn,nn_q99` (GPU), then `lgbm,lgbm_q99` (CPU) | 2, then 3, then 4 |
| Reina | `chronos2,chronos2_q99` (GPU) | 2, then 3, then 4 |
| Steven | `naive_yday,control_hod` (CPU); `ets` and `arima` only once written and checked by someone else | 2, then 3, then 4 |

Every person uses a **Colab T4 runtime** (same hardware for every energy measurement), even for CPU versions. Start the GPU versions first (they are slowest), fold 2 before 3 before 4.

## Setup, once per Colab session

1. Open a fresh Colab notebook, **Runtime, Change runtime type, T4 GPU**.
2. Clone the repository as you did for the first small run and check out the branch that holds D79:
   ```bash
   git clone <the repository URL you used before>
   cd AI-asset-management
   git checkout claude/epic-curie-tkkfp5
   git checkout -b <your-name>/phase-b
   ```
3. Install the pinned packages, then remove Colab's own torchvision (this step is required: it breaks `import chronos` otherwise), then **restart the session** (Runtime, Restart session):
   ```bash
   pip install -r cloud-forecasting/requirements.txt
   pip uninstall -y torchvision torchaudio
   ```
4. After the restart, `cd` into the repository again. If you have not done so yet, run the environment check once: `python cloud-forecasting/data/colab_env_check.py`. It fits no model.
5. Check the runner starts: `cd cloud-forecasting && python -m src.runner --help`.

## Run one group at a time

From `cloud-forecasting/`, one command per (version group, fold). Replace `F` with the fold and `V1,V2` with your pair:

```bash
python -m src.runner --series chat --fold F --lead 10 --versions V1,V2 --repeats 3 --approval D79
```

For example, David's first job: `--fold 2 --versions nn,nn_q99`. The 99% version reads its exact twin's saved forecasts, so always run each pair together, in this order.

## After every finished group (checkpoint)

Do this before starting the next group, so a disconnect loses at most one group:

```bash
cd ..   # repository root
git add cloud-forecasting/results
git commit -m "Phase B <versions> fold F (<your name>)"
git push origin <your-name>/phase-b
python project/automation/check_all.py
python -m unittest discover -s cloud-forecasting/src/tests -p 'test_*.py'
```

A failure in either check is a **stop for that module**: tell the team in the chat and do not continue.

## If Colab disconnects

Reconnect, repeat the setup steps 3 to 5, then re-run the **same command unchanged, with `--versions` set to the missing versions only** (as in the first small run). Anything else is a deviation: stop and tell the team first.

## Report to the team

- **After your first group:** post `<name>: first job <versions> fold <F> took <N> minutes; Colab minutes used so far <M>`. These timings set the new date for the moved checkpoint (D80, D82).
- **When all your groups are done:** post which (version, fold) groups are committed and pushed.
- **If anything fails twice:** post the error and stop (contract: 2 retries per job at most).

## What happens next (not your job)

Reina's AI merges the three branches (results files are append-only, so rows are combined), the relay re-simulates each new fold at the extra targets, and a separate agent checks integrity only (D77, D78). Then everyone reads the matched values.

## Limits

Colab budget in minutes, expected and hard: David 300 and 750, Steven 150 and 350, Reina 100 and 250, repair reserve 50 and 150 (total 600 and 1,500). Stop and report at 80% of any hard limit.
