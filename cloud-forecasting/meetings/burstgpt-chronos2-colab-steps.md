> **What this file is for:** Steven's step-by-step Colab instructions for the one missing F1 piece, Chronos-2 forecasts on BurstGPT (4 like test days), so they can be re-simulated with the same buffer rule as LightGBM and copy-yesterday for the 10 Dec report. Reina handed the run to Steven on 3 Dec (D104). Approval for the run is D97 (BurstGPT included; report only, D99). Written by Reina's AI. Checked before writing: `src/models/chronos.py` builds 576 forecast points for each of folds 4, 8, 13 and 16 of `burstgpt_conv` with no gap. Nothing was run on a GPU.

# Chronos-2 on BurstGPT: Colab steps (Steven)

**What you produce:** 4 forecast files, `results/forecasts/chronos2_burstgpt_conv_fold{4,8,13,16}_lead10.csv`, with their `.meta.json` and energy files. Reina's AI then runs the simulation here (no GPU needed), and David checks it.

**Rules:**
- Use `--approval D97` in every command.
- Run only the commands below: `chronos2` only (the median), folds 4, 8, 13, 16, lead 10.
- Do not look at or compare any result while the run is going. Nothing about the method changes (Step 4 rules).

**Budget (proposed, Reina to confirm):** expected 45 Colab minutes, hard limit 90. Setup takes about 15 minutes, and each fold about 5–10 minutes on a T4. Stop and report at 72 minutes.

## 1. Setup (once)

1. Open a fresh Colab notebook. Choose **Runtime → Change runtime type → T4 GPU** (the same hardware as every earlier Chronos-2 run).
2. Clone the repository and make your own branch:
   ```bash
   !git clone <the repository URL you used for Phase B>
   %cd AI-asset-management
   !git checkout claude/epic-curie-tkkfp5
   !git checkout -b steven/burstgpt-chronos2
   ```
3. Install the pinned packages, then remove Colab's torchvision. This step is required: without it, `import chronos` breaks.
   ```bash
   !pip install -r cloud-forecasting/requirements.txt
   !pip uninstall -y torchvision torchaudio
   ```
4. **Runtime → Restart session.** Then:
   ```bash
   %cd /content/AI-asset-management/cloud-forecasting
   !python -m src.runner --help
   ```
5. Check the tree is clean (the runner refuses to start otherwise): `!git status --short` must print nothing.

## 2. Run (one fold at a time)

```bash
!python -m src.runner --series burstgpt_conv --fold 4 --lead 10 --versions chronos2 --repeats 1 --approval D97
```

- It should print `chronos2: forecasts and 1 energy rows written`.
- It also appends one row to `results/runs.csv` at the default 1% target and scale 1. That row is expected and not used, the same as for LightGBM (`data/burstgpt/RUNBOOK.md` step 2).

**Checkpoint after every fold**, so a disconnect loses at most one fold:

```bash
%cd /content/AI-asset-management
!git add cloud-forecasting/results
!git commit -m "Chronos-2 BurstGPT fold 4 (Steven, D97)"
!git push origin steven/burstgpt-chronos2
%cd cloud-forecasting
```

Then repeat for **fold 8**, **fold 13** and **fold 16** (change `--fold` and the commit message).

**Git identity:** if `git commit` asks who you are, set it once with `!git config user.name "Steven"` and `!git config user.email "<your email>"`.

## 3. If something goes wrong

- **Colab disconnects:** reconnect, repeat setup steps 3–5, then re-run the same command for the fold that is missing. A fold whose files already exist is refused ("Refusing to overwrite"), so you cannot run one twice by mistake.
- **"GPU versions need a CUDA GPU":** the runtime is not a T4. Fix step 1; never use `--allow-cpu-for-gpu-versions` (debug only, its rows are not results).
- **The same error twice:** stop, and post the error in the chat (at most 2 retries per fold).
- **Energy check failed (NVML):** stop and post. Forecaster energy is not part of the F1 comparison, but do not use `--allow-missing-energy` without asking.

## 4. When all four folds are pushed

Post in the chat: "Chronos-2 BurstGPT folds 4, 8, 13, 16 pushed to `steven/burstgpt-chronos2`; Colab minutes used: N."

## What happens next (not Steven's job)

1. Reina's AI merges the branch and runs the simulation with the hour-of-day buffer, as for the other two forecasters:
   ```bash
   python -m src.shaped --series burstgpt_conv --folds 4,8,13,16 --versions chronos2 --scales 4.561e-05 --approval D97
   ```
   Then it runs the hourly output and the F1 analysis.
2. David checks the forecasts' provenance and the 20 new runs. Steven made the forecasts and Reina's AI ran the simulation, so neither checks them.
3. The results go into the report (10 Dec), not the talk (D99).
