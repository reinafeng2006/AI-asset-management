"""What this file is for: headroom = idle electricity a model saves ÷ the extra electricity it uses to forecast,
both against copy-yesterday on the same test day (interfaces.md §8, notes/energy-accounting.md). Owner: Reina.
New (12 Nov): output also carries the version's and copy-yesterday's test-day shortage rates (interfaces v0.6 §8), so the reliability band can be applied when results are read; David added lead-time matching (v0.5). Written before any result exists and tested on made-up data only. Main figure:
training once per fold + test-day forecasting, gross GPU energy, all components summed; checks: net of the
GPU idle floor, and forecaster energy divided by 2 and 10 (C3: only the forecaster becomes more efficient).

Run from cloud-forecasting/:  python -m src.headroom   (reads results/runs.csv and results/energy/*.csv)
"""
from __future__ import annotations
import glob
import os

import numpy as np
import pandas as pd

BASELINE = "naive_yday"
ENERGY_ALIAS = {"control_hod": "naive_yday"}       # the control reuses copy-yesterday's forecasts
NO_TRAIN = {"naive_yday", "control_hod", "chronos2", "chronos2_q99"}   # nothing fitted on our data
MAIN_PHASES = ("train", "forecast")                 # tune-day energy is logged but not in the main figure
KEYS = ["series", "fold", "lead_min", "capacity_scale", "demand_measure"]
OUT_COLUMNS = ["series", "version", "fold", "lead_min", "capacity_scale", "demand_measure", "energy_basis",
               "ai_efficiency_scale", "saved_kwh", "extra_model_kwh", "headroom", "energy_method", "params_status",
               "short_minute_pct", "baseline_short_minute_pct"]


def load_energy(folder: str) -> pd.DataFrame:
    """All energy logs in the interfaces §5 (v0.4) format. Files without a `version` column
    (e.g. Steven's Colab check) are skipped."""
    frames = []
    for path in sorted(glob.glob(os.path.join(folder, "*.csv"))):
        df = pd.read_csv(path)
        if "version" in df.columns:
            frames.append(df)
    if not frames:
        return pd.DataFrame(columns=["version", "series", "fold", "phase", "repeat", "seconds", "kwh",
                                     "method", "component"])
    return pd.concat(frames, ignore_index=True)


def _net_gpu(rows: pd.DataFrame, idle: pd.DataFrame) -> pd.Series:
    """GPU kWh minus the idle floor measured just before the same repeat (floored at 0)."""
    out = rows["kwh"].astype(float).copy()
    for i, r in rows.iterrows():
        if r.get("component") != "gpu":
            continue
        base = idle[idle["repeat"] == r["repeat"]]
        if base.empty:
            raise ValueError(f"No idle_baseline for repeat {r['repeat']}; cannot compute net energy")
        watts = float(base["kwh"].iloc[0]) * 3.6e6 / float(base["seconds"].iloc[0])
        out[i] = max(float(r["kwh"]) - watts * float(r["seconds"]) / 3.6e6, 0.0)
    return out


def model_energy(energy: pd.DataFrame, version: str, series: str, fold: int, net: bool = False,
                 lead_min: int | None = None):
    """(kWh per test day, method) for one model on one fold.

    Per phase: sum the components of each repeat, then take the median over repeats; phases are added.
    method is `measured` (all rows measured), `estimated` (none measured), `mixed`, or `pending` (no log)."""
    v = ENERGY_ALIAS.get(version, version)
    sel = energy[(energy["version"] == v) & (energy["series"] == series) & (energy["fold"] == fold)]
    # interfaces v0.5 (proposed): energy logs carry lead_min; logs without it (v0.4) are used as before.
    if lead_min is not None and "lead_min" in sel.columns:
        sel = sel[sel["lead_min"] == lead_min]
    total, methods = 0.0, set()
    for phase in MAIN_PHASES:
        rows = sel[sel["phase"] == phase]
        if rows.empty:
            if phase == "train" and v in NO_TRAIN:
                continue
            return None, "pending"
        kwh = _net_gpu(rows, sel[sel["phase"] == "idle_baseline"]) if net else rows["kwh"].astype(float)
        per_repeat = kwh.groupby(rows["repeat"]).sum()
        total += float(np.median(per_repeat.to_numpy()))
        methods |= set(rows["method"])
    if methods == {"measured"}:
        return total, "measured"
    if "measured" in methods:
        return total, "mixed"
    return total, "estimated"


def _combine(m1: str, m2: str) -> str:
    if "pending" in (m1, m2):
        return "pending"
    if m1 == m2:
        return m1
    return "mixed"


def compute(runs: pd.DataFrame, energy: pd.DataFrame, scales=(1, 2, 10), net: bool = False) -> pd.DataFrame:
    """One output row per (run, efficiency scale). Runs without a matching copy-yesterday run are skipped."""
    rows = []
    base = runs[runs["version"] == BASELINE]
    order = {"verified": 0, "estimate": 1, "placeholder": 2}
    for _, r in runs[runs["version"] != BASELINE].iterrows():
        match = base
        for k in KEYS:
            match = match[match[k] == r[k]]
        if match.empty:
            continue
        b = match.iloc[0]
        saved = float(b["idle_kwh"]) - float(r["idle_kwh"])
        e_v, m_v = model_energy(energy, r["version"], r["series"], int(r["fold"]), net, int(r["lead_min"]))
        e_b, m_b = model_energy(energy, BASELINE, r["series"], int(r["fold"]), net, int(r["lead_min"]))
        method = _combine(m_v, m_b)
        status = max(r["params_status"], b["params_status"], key=lambda s: order.get(s, 3))
        for k in scales:
            extra = None if method == "pending" else (e_v - e_b) / k
            head = saved / extra if extra is not None and extra > 0 else None
            rows.append({**{c: r[c] for c in KEYS}, "version": r["version"],
                         "energy_basis": "net" if net else "gross", "ai_efficiency_scale": k,
                         "saved_kwh": saved, "extra_model_kwh": extra, "headroom": head,
                         "energy_method": method, "params_status": status,
                         # interfaces v0.6 (proposed): carry reliability so the band can be applied when reading
                         "short_minute_pct": r.get("short_minute_pct"),
                         "baseline_short_minute_pct": b.get("short_minute_pct")})
    return pd.DataFrame(rows, columns=OUT_COLUMNS)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    runs = pd.read_csv(os.path.join(root, "results", "runs.csv"))
    energy = load_energy(os.path.join(root, "results", "energy"))
    out = pd.concat([compute(runs, energy, net=False), compute(runs, energy, net=True, scales=(1,))],
                    ignore_index=True)
    out.to_csv(os.path.join(root, "results", "headroom.csv"), index=False)
    print(f"Wrote {len(out)} rows to results/headroom.csv")


if __name__ == "__main__":
    main()
