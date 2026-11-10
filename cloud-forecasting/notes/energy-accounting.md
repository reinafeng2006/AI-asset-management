> **What this file is for:** the rules for counting and labelling the forecasters' own electricity, so every energy log in `results/energy/` is comparable across models and people. **New (9 Nov, Steven/M2):** what counts (training per fold + forecasting per test day; not hyperparameter search or Chronos-2 pre-training), how each number is labelled measured or estimated, gross vs net of idle, 3 repeats with the median, and the Colab steps. The Colab measurement check (item 11) is scripted but **not yet run**, so the measured/estimated split below follows the tools' documentation until it is.

# Energy accounting rules (draft for H1, 10 Nov)

Owner: Steven (M2). Applies to every run whose energy we report. Units: kWh, seconds, UTC.

## 1. What counts

| Phase (`phase` column) | Counted in headroom? | Why |
| --- | --- | --- |
| `train`: fitting the model on a fold's training days | **Yes** | Needed before the model can forecast. One fit per fold. |
| `forecast`: producing all 288 five-minute forecasts for the **test day** | **Yes** | The day the headroom compares against. |
| `tune`: forecasts for the tune day used to set the margin | Logged, **not** in the main headroom; added in a check (B4) | It's part of the method, but in steady operation the margin would be reused rather than retuned daily. |
| Hyperparameter search | **No** | Hyperparameters are fixed in the protocol before runs, so there is no search to count. |
| Chronos-2 pre-training | **No** (stated boundary) | Done once by Amazon and shared by every user. We count only our own fine-tuning (if any) and inference. |
| Data loading and preprocessing | No | Same for every model, so it doesn't change the ranking. |

**Headroom per test day** = idle kWh saved vs baseline on that day ÷ (`train` kWh + `forecast` kWh). That treats each model as retrained once a day. If the team prefers spreading training over several days (B4), divide `train` kWh by the number of days it serves; the file keeps both inputs so either works.

## 2. Measured vs estimated

What the tools give, by their documentation, **to be confirmed by the Colab check (§5)**:

| Component | Tool | Label | Why |
| --- | --- | --- | --- |
| GPU | NVML via `nvidia-smi --query-gpu=power.draw` or `pynvml` (also what CodeCarbon uses for NVIDIA GPUs) | **measured** | The GPU's own power sensor. |
| CPU | CodeCarbon | **estimated** unless CodeCarbon reports it read Intel RAPL | Colab VMs normally don't expose RAPL, so CodeCarbon falls back to a TDP-based estimate. |
| RAM | CodeCarbon | **estimated** | Always a formula based on memory size, never a sensor. |

**Logging rule.** Write **one row per component**: GPU rows with `method = measured`, CPU and RAM rows with `method = estimated`. Never add a measured and an estimated number into one row. This needs one extra column, `component` (gpu / cpu / ram); see proposed decision P-M2-1 in [block1-steven.md](block1-steven.md). Until Reina accepts it, put the component in the `hardware` field, e.g. `T4|gpu`.

**CPU-only models** (copy-yesterday, ETS, ARIMA, and LightGBM if run on CPU): log CPU + RAM (estimated) only. The idle draw of the attached Colab GPU is **not** charged to them; it's reported separately as `phase = idle_baseline` so readers can see its size.

## 3. Gross vs net of idle

- **Gross** (main): GPU energy integrated over the run, including the GPU's idle floor. This is conservative against AI, matching the case where a GPU is kept on just to forecast.
- **Net** (check): gross minus the idle floor, measured for 60 s right before each session (`phase = idle_baseline`). This is the incremental energy when the GPU would be on anyway.

## 4. Repeats

- Every energy-measured run: **3 repeats, report the median**, and keep all three rows (`repeat` = 1–3 in the file name or an extra column).
- Exception: one run longer than 20 minutes may be done once, labelled `repeats=1`.
- Compare models only on the **same GPU type**. If Colab assigns a different type, rerun or report separately.

## 5. Colab steps

1. **Runtime → Change runtime type → T4 GPU** (or whichever the team fixes; record it).
2. Run `notes/colab_energy_check.py` once per new session. It records the GPU name, driver and power limit, measures 60 s idle and 60 s load, and prints which CodeCarbon sources are measured or estimated.
3. Mount Google Drive and write every energy CSV there **as soon as each run finishes**, so a session timeout loses at most one run.
4. Sample GPU power at **≥ 1 Hz** (`nvidia-smi ... -lms 500` or `pynvml`), integrate with the trapezoid rule, and convert to kWh.
5. Each log row: `version, series, fold, phase, seconds, kwh, method, hardware` (+ `component`), with `hardware` = the exact GPU name string from `nvidia-smi`.
6. Note the Colab session start time and any disconnects in the run's notes.

## 6. Boundaries we state in the report

- Forecaster energy is **IT energy** (no PUE), like the idle-server side. PUE 1.05–1.40 would multiply both sides (params.yaml `pue`).
- Embodied (manufacturing) emissions of hardware: out of scope on both sides.
- Colab's hardware is not the serving fleet's. The forecaster could run on a CPU or a small GPU in production; we measure on one fixed machine for comparability, not realism.
