> **What this file is for:** the rules for counting and labelling the forecasters' own electricity, so every energy log in `results/energy/` is comparable across models and people. **New (9 Nov, Steven/M2):** what counts (training per fold + forecasting per test day; not hyperparameter search or Chronos-2 pre-training), how each number is labelled measured or estimated, gross vs net of idle, 3 repeats with the median, and the Colab steps. **Confirmed on Colab (10 Nov):** on a Tesla T4 the GPU is measured (NVML), CPU and RAM are estimated (no RAPL; CodeCarbon uses 8 W CPU and 10 W RAM models). A warm GPU idles at ~31 W against ~11 W cold, so the idle baseline is measured the same way every time. **New (12 Nov, review round 1):** the CPU estimate scales with load, as 8 W × (0.1 + 0.9 × load³) (it is not a constant), the idle baseline waits for the GPU to cool, every version uses the same Colab runtime type, and CodeCarbon is re-checked at the pinned version (pre-block2-review R13–R15). **New (18 Nov, relay leg 15):** §1 training kWh is spread over a 28-day retraining interval, so each test day is charged training kWh ÷ 28 + its forecasting kWh, replacing "retrained once a day" (decided, D87; R124). **New (13 Nov, relay leg 9):** §3 gross as main is decided by Steven (D66; R72), confirming P-M2-2. **New (13 Nov, relay leg 10):** §3 gross now also names the estimated CPU and RAM, matching D66 item 1 (R89).

# Energy accounting rules (draft for H1, 10 Nov)

Owner: Steven (M2). Applies to every run whose energy we report. Units: kWh, seconds, UTC.

## 1. What counts

| Phase (`phase` column) | Counted in headroom? | Why |
| --- | --- | --- |
| `train`: fitting the model on a fold's training days | **Yes**, ÷ 28 per test day (decided, D87) | Needed before the model can forecast. One fit per fold, logged in full; in use a model is retrained about every 28 days, so each test day carries 1/28 of it. |
| `forecast`: producing all 288 five-minute forecasts for the **test day** | **Yes** | The day the headroom compares against. |
| `tune`: forecasts for the tune day used to set the margin | Logged, **not** in the main headroom; added in a check (B4) | It's part of the method, but in steady operation the margin would be reused rather than retuned daily. |
| Hyperparameter search | **No** | Hyperparameters are fixed in the protocol before runs, so there is no search to count. |
| Chronos-2 pre-training | **No** (stated boundary) | Done once by Amazon and shared by every user. We count only our own fine-tuning (if any) and inference. |
| Data loading and preprocessing | No | Same for every model, so it doesn't change the ranking. |

**Headroom per test day** = idle kWh saved vs baseline on that day ÷ (`train` kWh ÷ 28 + `forecast` kWh) (decided, D87; B4). This applies to every forecaster we train (the neural net, LightGBM and any fitted statistical model): it treats each model as retrained every 28 days, not once a day, and replaces D52's rule that training kWh is counted in full against each test day. Training is still logged once per fold, in full, so no rerun is needed. Chronos-2 is unchanged: its pre-training is not counted (boundary above); any fine-tuning by us would count under the same ÷ 28 rule. The 28 days is an anchor taken from one study of retraining frequency, not a proof (D87).

## 2. Measured vs estimated

What the tools give, **confirmed by the Colab check on 10 Nov** (Tesla T4, CodeCarbon 3.3.2; log in `results/energy/colab_check_20261110T052205Z.csv`):

| Component | Tool | Label | Why |
| --- | --- | --- | --- |
| GPU | NVML via `nvidia-smi --query-gpu=power.draw` or `pynvml` (also what CodeCarbon uses for NVIDIA GPUs) | **measured** | The GPU's own power sensor. |
| CPU | CodeCarbon | **estimated** | Confirmed: no RAPL on Colab. CodeCarbon logs "No CPU tracking mode found" and uses `cpu_load` mode with a default 4 W per thread × 2 threads = 8 W. |
| RAM | CodeCarbon | **estimated** | Confirmed: a fixed 10 W model for 12.7 GB, never a sensor. |

**Logging rule.** Write **one row per component**: GPU rows with `method = measured`, CPU and RAM rows with `method = estimated`. Never add a measured and an estimated number into one row. This needs one extra column, `component` (gpu / cpu / ram); see proposed decision P-M2-1 in [block1-steven.md](block1-steven.md). Until Reina accepts it, put the component in the `hardware` field, e.g. `T4|gpu`.

**What the CPU and RAM estimates are** (Colab check, CodeCarbon 3.3.2; formula confirmed in 3.0.7): CPU power = 8 W × (0.1 + 0.9 × load³), i.e. between 0.8 W and 8 W (CodeCarbon's `cpu_load` mode: a default 4 W per thread × 2 threads = 8 W, with a 10% floor and cubic load; corrected in review round 2, checked in 3.0.7 and 3.3.2; v0.6, proposed; relay leg 1); RAM energy = run time × 10 W. So a CPU-only run's energy is run time × (10 W + 0.8 to 8 W, depending on load), **not** run time × a fixed constant, and both parts are modelled, not measured. Report them that way.

**Pinned version:** `requirements.txt` pins CodeCarbon 3.0.7, but the check ran 3.3.2. Before Phase A, repeat the 20 s CodeCarbon part of `notes/colab_energy_check.py` with 3.0.7 installed and record the CPU tracking mode it reports. If 3.0.7 uses a different CPU model, every CPU row uses whatever 3.0.7 reports, labelled the same way.

**Same runtime for every version:** run every version, CPU-only ones included, on the **same Colab runtime type (T4 GPU runtime)**. The estimate is 4 W × the number of CPU threads, and a CPU-only runtime can have a different CPU and thread count. Record the CPU model and thread count (printed by CodeCarbon) in `note`.

**CPU-only models** (copy-yesterday, ETS, ARIMA, and LightGBM if run on CPU): log CPU + RAM (estimated) only. The idle draw of the attached Colab GPU is **not** charged to them; it's reported separately as `phase = idle_baseline` so readers can see its size.

## 3. Gross vs net of idle

- **Gross** (main; decided, D66, R72: decides the winner rule and headroom at `ai_efficiency_scale` 1): GPU energy integrated over the run, including the GPU's idle floor, plus estimated CPU and RAM (§2). This is conservative against AI, matching the case where a GPU is kept on just to forecast.
- **Net** (check, decided, D66): if the gross and net conclusions differ, both are reported and the main result stays the gross one. Net = gross minus the idle floor, measured for 60 s right before each run (`phase = idle_baseline`). This is the incremental energy when the GPU would be on anyway.
- **Warm vs cold idle:** on the T4 the GPU idled at ~11 W cold but ~31 W just after heavy work (it stays in its high-power P0 state). A fixed 30 s pause is therefore not enough: after a previous repeat the baseline would be the warm value. Rule: before each `idle_baseline`, **wait until the GPU draws under 15 W for 10 s in a row (check once a second, give up after 180 s)**, then measure 60 s. Write the wait time, and whether the 15 W threshold was reached, in `note`. If it was not reached, the row is still logged, and the net check for that repeat is flagged in the note. (`src/trials/chronos2_trial.py` lines 120–126 currently use a fixed `--pause-s 30`; proposed change for Reina, pre-block2-review R15.)
- **Ignore CodeCarbon's first GPU reading:** in the check it reported 817 W for the first instant (a start-up artefact). Use our own NVML sampling for GPU energy, or drop CodeCarbon's first interval.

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
