"""What this file is for: the Block 1 Chronos-2 trial (Reina, M3) -- run Chronos-2 on one fold on a Colab GPU,
measure wall time, peak GPU memory and GPU energy (NVML, measured) plus CodeCarbon's estimate (CPU/RAM),
save the forecast and an energy log in the interfaces.md formats, and extrapolate the Block 2-3 run time.
Run from the cloud-forecasting/ folder:  python -m src.trials.chronos2_trial --series chat --fold 1 --repeats 3
Requires team approval of the trial at kickoff (block1/README.md rule 7)."""
from __future__ import annotations
import argparse, os, threading, time, datetime as dt
import pandas as pd


class NvmlEnergy:
    """Integrates GPU power (W) sampled every `interval` s -> kWh. Measured, GPU only."""
    def __init__(self, interval=0.1):
        self.interval, self.joules, self._stop = interval, 0.0, threading.Event()
        try:
            import pynvml
            pynvml.nvmlInit()
            self.nv = pynvml
            self.h = pynvml.nvmlDeviceGetHandleByIndex(0)
            self.name = pynvml.nvmlDeviceGetName(self.h)
            self.name = self.name.decode() if isinstance(self.name, bytes) else self.name
        except Exception:
            self.nv, self.name = None, "no NVIDIA GPU"

    def _run(self):
        last = time.time()
        while not self._stop.is_set():
            time.sleep(self.interval)
            now = time.time()
            w = self.nv.nvmlDeviceGetPowerUsage(self.h) / 1000.0
            self.joules += w * (now - last)
            last = now

    def __enter__(self):
        if self.nv:
            self.t = threading.Thread(target=self._run, daemon=True)
            self.t.start()
        return self

    def __exit__(self, *a):
        self._stop.set()
        if self.nv:
            self.t.join()

    @property
    def kwh(self):
        return self.joules / 3.6e6 if self.nv else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", default="chat")
    ap.add_argument("--fold", type=int, default=1)
    ap.add_argument("--lead", type=int, default=10)
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--batch", type=int, default=64)
    a = ap.parse_args()

    import torch
    from src.models import chronos
    os.makedirs("results/forecasts", exist_ok=True)
    os.makedirs("results/energy", exist_ok=True)
    os.makedirs("results/trials", exist_ok=True)
    gpu = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU only"

    t0 = time.time()
    chronos._pipeline()                                    # model load, timed separately ("train" phase)
    load_s = time.time() - t0

    try:
        from codecarbon import OfflineEmissionsTracker
    except Exception:
        OfflineEmissionsTracker = None

    rows = []
    for r in range(1, a.repeats + 1):
        if torch.cuda.is_available():
            torch.cuda.reset_peak_memory_stats()
        cc = OfflineEmissionsTracker(country_iso_code="USA", log_level="error", save_to_file=False) if OfflineEmissionsTracker else None
        if cc:
            cc.start()
        with NvmlEnergy() as nv:
            t = time.time()
            df = chronos.forecast(a.series, a.fold, a.lead, "q99", batch_size=a.batch)
            sec = time.time() - t
        cc_kwh = None
        if cc:
            cc.stop()
            cc_kwh = cc.final_emissions_data.energy_consumed
        peak_gb = torch.cuda.max_memory_allocated() / 1e9 if torch.cuda.is_available() else None
        rows.append(dict(repeat=r, seconds=sec, gpu_kwh_nvml=nv.kwh, total_kwh_codecarbon=cc_kwh, peak_gpu_gb=peak_gb))
        print(f"repeat {r}: {sec:.1f} s, NVML GPU kWh={nv.kwh}, CodeCarbon kWh={cc_kwh}, peak GPU {peak_gb} GB")

    tag = f"{a.series}_fold{a.fold}"
    df.to_csv(f"results/forecasts/chronos2_q99_{tag}_lead{a.lead}.csv", index=False)
    df.assign(q99_tokens=float("nan")).to_csv(f"results/forecasts/chronos2_{tag}_lead{a.lead}.csv", index=False)

    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    log = []
    for version in ("chronos2", "chronos2_q99"):           # one computation yields both versions (same energy)
        for x in rows:
            measured = x["gpu_kwh_nvml"] is not None
            log.append(dict(version=version, series=a.series, fold=a.fold, phase="forecast", repeat=x["repeat"],
                            seconds=x["seconds"], kwh=x["gpu_kwh_nvml"] if measured else x["total_kwh_codecarbon"],
                            method="measured" if measured else "estimated", tool="nvml" if measured else "codecarbon",
                            hardware=gpu, timestamp_utc=now))
    pd.DataFrame(log).to_csv(f"results/energy/chronos2_{tag}.csv", index=False)

    med = pd.DataFrame(rows).median(numeric_only=True)
    # Block 2: chat 4 folds; Block 3: coding 4 + pool 2 folds, lead 5 and 15 on chat (8 more fold runs); x repeats
    fold_runs = {"block2": 4, "block3": 4 + 2 + 8}
    est = {k: v * a.repeats * med["seconds"] / 3600 for k, v in fold_runs.items()}
    summary = (f"# Chronos-2 trial ({now})\n\n- GPU: {gpu}\n- Model load: {load_s:.1f} s\n"
               f"- One fold ({len(df)} forecasts, tune + test day), median of {a.repeats} repeats: {med['seconds']:.1f} s; "
               f"NVML GPU energy {med.get('gpu_kwh_nvml')} kWh; CodeCarbon estimate {med.get('total_kwh_codecarbon')} kWh; "
               f"peak GPU memory {med.get('peak_gpu_gb')} GB\n"
               f"- Estimated wall time with {a.repeats} repeats: Block 2 {est['block2']:.2f} h, Block 3 {est['block3']:.2f} h\n")
    open(f"results/trials/chronos2_trial_{tag}.md", "w").write(summary)
    print(summary)


if __name__ == "__main__":
    main()
