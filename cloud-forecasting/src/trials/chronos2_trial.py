"""What this file is for: the Block 1 Chronos-2 feasibility trial (Reina, M3): run Chronos-2 on a Colab GPU
and measure run time, peak GPU memory and energy under Steven's rules (notes/energy-accounting.md), then
estimate Block 2-3 run time. New (10 Nov): it forecasts only the tune day of chat fold 1 (14 May, which is
no fold's test day) and refuses any test day; it measures a 60 s GPU idle baseline before each repeat; it
logs one energy row per component (GPU measured with NVML, CPU and RAM estimated by CodeCarbon); and it
writes everything to results/trials/, because trial output is not a result (protocol §6).

Needs the team's recorded approval of the trial before running. From the cloud-forecasting/ folder:
    python -m src.trials.chronos2_trial --repeats 3
"""
from __future__ import annotations
import argparse
import datetime as dt
import os
import threading
import time

import pandas as pd

OUT = "results/trials"
ENERGY_COLUMNS = ["version", "series", "fold", "phase", "repeat", "seconds", "kwh", "method", "tool",
                  "hardware", "component", "timestamp_utc", "note"]


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def trapezoid_kwh(samples) -> float:
    """samples: list of (time_s, watts). Trapezoid integral, in kWh."""
    j = sum((t1 - t0) * (w0 + w1) / 2 for (t0, w0), (t1, w1) in zip(samples, samples[1:]))
    return j / 3.6e6


class NvmlPower:
    """Samples GPU board power every `interval` s (>= 1 Hz as required) and integrates it. GPU only, measured."""

    def __init__(self, interval: float = 0.2):
        self.interval, self.samples, self._stop = interval, [], threading.Event()
        try:
            import pynvml
            pynvml.nvmlInit()
            self.nv, self.h = pynvml, pynvml.nvmlDeviceGetHandleByIndex(0)
            name = pynvml.nvmlDeviceGetName(self.h)
            self.name = name.decode() if isinstance(name, bytes) else name
        except Exception:
            self.nv, self.name = None, None

    def _read(self):
        self.samples.append((time.time(), self.nv.nvmlDeviceGetPowerUsage(self.h) / 1000.0))

    def _run(self):
        while not self._stop.is_set():
            self._read()
            time.sleep(self.interval)

    def __enter__(self):
        self.samples, self._stop = [], threading.Event()
        if self.nv:
            self._read()
            self.t = threading.Thread(target=self._run, daemon=True)
            self.t.start()
        return self

    def __exit__(self, *exc):
        self._stop.set()
        if self.nv:
            self.t.join()
            self._read()

    @property
    def kwh(self):
        return trapezoid_kwh(self.samples) if self.nv and len(self.samples) > 1 else None

    @property
    def mean_w(self):
        return sum(w for _, w in self.samples) / len(self.samples) if self.samples else None


def check_days(series: str, fold: int, days) -> None:
    """Refuse any target day that is a test day of any fold of the series (keeps the trial off test data)."""
    from src.common import fold_days, all_test_days
    d, forbidden = fold_days(series, fold), all_test_days(series)
    bad = [name for name in days if d[f"{name}_day"] in forbidden]
    if bad:
        raise SystemExit(f"Refusing: {', '.join(bad)} day of {series} fold {fold} is a test day. "
                         "Use chat fold 1 tune day (14 May).")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--series", default="chat")
    ap.add_argument("--fold", type=int, default=1)
    ap.add_argument("--lead", type=int, default=10)
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--idle-s", type=int, default=60, help="GPU idle baseline length before each repeat")
    ap.add_argument("--pause-s", type=int, default=30, help="pause before measuring the idle baseline")
    a = ap.parse_args()
    days = ("tune",)
    check_days(a.series, a.fold, days)

    import torch
    from src.models import chronos
    os.makedirs(OUT, exist_ok=True)
    gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU only"

    t0 = time.time()
    chronos._pipeline()             # model load: timed and reported, not counted (energy-accounting.md §1)
    load_s = time.time() - t0

    try:
        from codecarbon import OfflineEmissionsTracker
    except Exception:
        OfflineEmissionsTracker = None

    log, runs, df = [], [], None
    base = dict(version="chronos2", series=a.series, fold=a.fold, hardware=gpu)
    for r in range(1, a.repeats + 1):
        time.sleep(a.pause_s)
        with NvmlPower() as idle:
            time.sleep(a.idle_s)
        if idle.kwh is not None:
            log.append({**base, "phase": "idle_baseline", "repeat": r, "seconds": a.idle_s, "kwh": idle.kwh,
                        "method": "measured", "tool": "nvml", "component": "gpu", "timestamp_utc": utc_now(),
                        "note": f"mean {idle.mean_w:.1f} W after a {a.pause_s} s pause"})
        if torch.cuda.is_available():
            torch.cuda.reset_peak_memory_stats()
        cc = (OfflineEmissionsTracker(country_iso_code="USA", log_level="error", save_to_file=False)
              if OfflineEmissionsTracker else None)
        if cc:
            cc.start()
        with NvmlPower() as nv:
            t = time.time()
            df = chronos.forecast(a.series, a.fold, a.lead, "q99", batch_size=a.batch, days=days)
            sec = time.time() - t
        cpu_kwh = ram_kwh = None
        if cc:
            cc.stop()
            e = cc.final_emissions_data
            cpu_kwh, ram_kwh = getattr(e, "cpu_energy", None), getattr(e, "ram_energy", None)
        stamp = utc_now()
        if nv.kwh is not None:
            log.append({**base, "phase": "tune", "repeat": r, "seconds": sec, "kwh": nv.kwh, "method": "measured",
                        "tool": "nvml", "component": "gpu", "timestamp_utc": stamp, "note": f"mean {nv.mean_w:.1f} W, gross"})
        for comp, val in (("cpu", cpu_kwh), ("ram", ram_kwh)):
            if val is not None:
                log.append({**base, "phase": "tune", "repeat": r, "seconds": sec, "kwh": val, "method": "estimated",
                            "tool": "codecarbon", "component": comp, "timestamp_utc": stamp, "note": ""})
        peak = torch.cuda.max_memory_allocated() / 1e9 if torch.cuda.is_available() else None
        runs.append(dict(repeat=r, seconds=sec, gpu_kwh=nv.kwh, idle_w=idle.mean_w, cpu_kwh=cpu_kwh,
                         ram_kwh=ram_kwh, peak_gpu_gb=peak))
        print(f"repeat {r}: {sec:.1f} s, GPU {nv.kwh} kWh (idle {idle.mean_w} W), CPU {cpu_kwh}, RAM {ram_kwh}, peak {peak} GB")

    tag = f"{a.series}_fold{a.fold}_tune"
    df.to_csv(f"{OUT}/chronos2_q99_{tag}_lead{a.lead}.csv", index=False)
    pd.DataFrame(log, columns=ENERGY_COLUMNS).to_csv(f"{OUT}/chronos2_energy_{tag}.csv", index=False)

    med = pd.DataFrame(runs).median(numeric_only=True)
    per_fc = med["seconds"] / len(df)
    # Block 2 = chat, 4 folds x 576 forecasts; Block 3 = coding 4 + pool 2 folds, plus chat at leads 5 and 15
    # (8 fold runs). Later folds have longer contexts: on CPU, fold 4 took 2.1x fold 1 (notes/block1-reina.md).
    fold_runs = {"Block 2": 4, "Block 3": 14}
    lines = [f"- {k}: {v * 576 * per_fc * a.repeats / 3600:.2f}–{v * 576 * per_fc * a.repeats * 2.1 / 3600:.2f} h "
             f"wall time with {a.repeats} repeats (estimate)" for k, v in fold_runs.items()]
    summary = (f"# Chronos-2 trial, {utc_now()}\n\n"
               f"Feasibility output, not a result (protocol §6). Forecasts only the tune day of {a.series} fold {a.fold}.\n\n"
               f"- GPU: {gpu}\n- Model load: {load_s:.1f} s (not counted)\n"
               f"- {len(df)} forecasts, median of {a.repeats} repeats: {med['seconds']:.1f} s\n"
               f"- GPU energy (NVML, measured, gross): {med.get('gpu_kwh')} kWh; idle baseline {med.get('idle_w')} W\n"
               f"- CPU / RAM energy (CodeCarbon, estimated): {med.get('cpu_kwh')} / {med.get('ram_kwh')} kWh\n"
               f"- Peak GPU memory: {med.get('peak_gpu_gb')} GB\n" + "\n".join(lines) + "\n")
    with open(f"{OUT}/chronos2_trial_{tag}.md", "w", encoding="utf-8") as f:
        f.write(summary)
    print(summary)


if __name__ == "__main__":
    main()
