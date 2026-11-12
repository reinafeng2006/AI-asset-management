> **What this file is for:** the output of the approved Chronos-2 feasibility trial (D50) on a Colab T4, run by Reina on 12 Nov 2026: run time, energy and memory for one day of forecasts, used to confirm Phase A can run and to size its budget. **New (12 Nov 2026):** copied from the Colab printout (the note below is verbatim); feasibility output, not a result (protocol §6).

# Chronos-2 trial, 2026-11-12T22:45:58Z

Feasibility output, not a result (protocol §6). Forecasts only the tune day of chat fold 1.

- GPU: Tesla T4
- Model load: 16.6 s (not counted)
- 288 forecasts, median of 3 repeats: 1.2 s
- GPU energy (NVML, measured, gross): 2.0493980338010526e-05 kWh; idle baseline 26.680565656565655 W
- CPU / RAM energy (CodeCarbon, estimated): 1.4680145374306146e-05 / 3.45296661388943e-06 kWh
- Peak GPU memory: 0.626647552 GB
- Block 2: 0.01–0.02 h wall time with 3 repeats (estimate)
- Block 3: 0.03–0.06 h wall time with 3 repeats (estimate)

## Recording notes (Reina's AI, 12 Nov)

- **Run setup:** `h1-review` at `3a9964c`, cloned into Colab; `pip install -r cloud-forecasting/requirements.txt`, then `pip uninstall -y torchvision torchaudio` (see `data/README.md`, Colab environment check), then `python -m src.trials.chronos2_trial --series chat --fold 1 --repeats 3`. Model download: `model.safetensors` 478 MB (a file size, not a parameter count).
- **Data:** the run used `data/processed` as of `3a9964c`, i.e. input-token demand, before the weighted rebuild (R37, leg 6). Run time and energy do not depend on the demand values; the forecasts would.
- **Not kept in the repo:** the forecast file `chronos2_q99_chat_fold1_tune_lead10.csv` (288 rows of 14 May, a tune day). It is feasibility output on superseded input-token data, and Phase A regenerates forecasts on weighted data. It was seen by Reina and Reina's AI: tune-day values only, no test-day number (D-AP1 unaffected).
- **Scale check (arithmetic on the numbers above, not a result):** one day of Chronos-2 forecasts used about 4e-5 kWh in total (GPU gross + CPU + RAM). One spare 8xH100 server-hour at the assumed 1.86 kW idle draw is 1.86 kWh, about 5 × 10^4 times more. So the forecaster's own energy is likely to be negligible next to any idle saving; whether Chronos-2 saves server-hours is the experiment itself.
