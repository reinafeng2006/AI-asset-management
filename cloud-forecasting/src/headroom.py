"""What this file is for: headroom = idle electricity a model saves ÷ the extra electricity it uses to forecast,
both against copy-yesterday on the same test day (interfaces.md §8, notes/energy-accounting.md). Owner: Reina.
New (12 Nov): output also carries the version's and copy-yesterday's test-day shortage rates (interfaces v0.6 §8), so the reliability band can be applied when results are read; David added lead-time matching (v0.5). Written before any result exists and tested on made-up data only. Main figure:
training once per fold, charged ÷ 28 per test day (D87), + test-day forecasting, gross GPU energy, all components summed; checks: net of the
GPU idle floor, and forecaster energy divided by 2 and 10 (C3: only the forecaster becomes more efficient).
New (18 Nov, relay leg 15): each test day is charged training kWh ÷ 28 (RETRAIN_INTERVAL_DAYS) + that day's
forecasting kWh, replacing D52's "in full" (decided, D87; R124);
measured_kwh_share weights train rows the same way (level-2 choice following D87, R124).
New (12 Nov, relay leg 6): `net_saved_kwh` = saved − extra, read first (decided, D56; R53); `measured_kwh_share`
says how much of the version's counted energy was measured (R17); the net basis matches each GPU row to exactly
one idle_baseline with the same version, series, fold, lead and repeat, and stops if there is none or more (R16).
New (13 Nov, relay leg 10): `shortage_target` (runs.csv, D67/R85) is a key and an output column, so a version run
is only compared with the copy-yesterday run at the same target and rows at 0.005, 0.01 and 0.02 can be told
apart (R94).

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
# D87 (18 Nov): a trained model is charged its training kWh / RETRAIN_INTERVAL_DAYS on each test day, plus that
# day's forecasting kWh; this replaces D52's "training counted in full against each test day".
RETRAIN_INTERVAL_DAYS = 28
PHASE_WEIGHT = {"train": 1.0 / RETRAIN_INTERVAL_DAYS, "forecast": 1.0}
# shortage_target is a key since relay leg 10 (D67, R94): runs at 0.005, 0.01 and 0.02 must not be mixed.
KEYS = ["series", "fold", "lead_min", "capacity_scale", "shortage_target", "demand_measure"]
OUT_COLUMNS = ["series", "version", "fold", "lead_min", "capacity_scale", "shortage_target", "demand_measure",
               "energy_basis",
               "ai_efficiency_scale", "saved_kwh", "extra_model_kwh", "net_saved_kwh", "headroom", "energy_method",
               "measured_kwh_share", "params_status", "short_minute_pct", "baseline_short_minute_pct"]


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


IDLE_KEYS = ("version", "series", "fold", "lead_min", "repeat")   # runner.py: one idle_baseline per repeat


def _net_gpu(rows: pd.DataFrame, idle: pd.DataFrame) -> pd.Series:
    """GPU kWh minus the idle floor measured just before the same repeat (floored at 0).

    runner.py writes one idle_baseline per repeat of a GPU version, before that repeat's train, tune and
    forecast phases, so the log identifies a baseline by IDLE_KEYS (it has no session column). Exactly one
    baseline must match; none or several (e.g. two sessions appended for one repeat) raises (R16)."""
    out = rows["kwh"].astype(float).copy()
    for i, r in rows.iterrows():
        if r.get("component") != "gpu":
            continue
        base = idle
        for k in IDLE_KEYS:
            if k in base.columns and k in rows.columns:
                base = base[base[k] == r[k]]
        where = ", ".join(f"{k}={r[k]}" for k in IDLE_KEYS if k in rows.columns)
        if len(base) != 1:
            raise ValueError(f"{len(base)} idle_baseline rows match {where} {r['phase']}; need exactly one "
                             "to compute net energy")
        watts = float(base["kwh"].iloc[0]) * 3.6e6 / float(base["seconds"].iloc[0])
        out[i] = max(float(r["kwh"]) - watts * float(r["seconds"]) / 3.6e6, 0.0)
    return out


def model_energy(energy: pd.DataFrame, version: str, series: str, fold: int, net: bool = False,
                 lead_min: int | None = None):
    """(kWh per test day, method, measured share) for one model on one fold.

    Per phase: sum the components of each repeat, then take the median over repeats; the test day is charged
    median(train) / RETRAIN_INTERVAL_DAYS + median(forecast) (D87; replaces D52's train counted in full).
    method is `measured` (all rows measured), `estimated` (none measured), `mixed`, or `pending` (no log).
    measured share (R17) = measured kWh ÷ all kWh over every counted row (train and forecast, all repeats,
    same energy basis), with train rows weighted by 1 / RETRAIN_INTERVAL_DAYS as in the charged energy (D87);
    a ratio of weighted sums, so it stays within [0, 1]. None if pending or the total is 0."""
    v = ENERGY_ALIAS.get(version, version)
    sel = energy[(energy["version"] == v) & (energy["series"] == series) & (energy["fold"] == fold)]
    # interfaces v0.5 (proposed): energy logs carry lead_min; logs without it (v0.4) are used as before.
    if lead_min is not None and "lead_min" in sel.columns:
        sel = sel[sel["lead_min"] == lead_min]
    total, methods, all_kwh, measured_kwh = 0.0, set(), 0.0, 0.0
    for phase in MAIN_PHASES:
        rows = sel[sel["phase"] == phase]
        if rows.empty:
            if phase == "train" and v in NO_TRAIN:
                continue
            return None, "pending", None
        kwh = _net_gpu(rows, sel[sel["phase"] == "idle_baseline"]) if net else rows["kwh"].astype(float)
        per_repeat = kwh.groupby(rows["repeat"]).sum()
        w = PHASE_WEIGHT[phase]                      # D87: train / 28, forecast in full
        total += w * float(np.median(per_repeat.to_numpy()))
        methods |= set(rows["method"])
        all_kwh += w * float(kwh.sum())
        measured_kwh += w * float(kwh[rows["method"] == "measured"].sum())
    share = measured_kwh / all_kwh if all_kwh > 0 else None
    if methods == {"measured"}:
        return total, "measured", share
    if "measured" in methods:
        return total, "mixed", share
    return total, "estimated", share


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
        e_v, m_v, share_v = model_energy(energy, r["version"], r["series"], int(r["fold"]), net,
                                         int(r["lead_min"]))
        e_b, m_b, _ = model_energy(energy, BASELINE, r["series"], int(r["fold"]), net, int(r["lead_min"]))
        method = _combine(m_v, m_b)
        status = max(r["params_status"], b["params_status"], key=lambda s: order.get(s, 3))
        for k in scales:
            extra = None if method == "pending" else (e_v - e_b) / k
            head = saved / extra if extra is not None and extra > 0 else None
            # D56 (R53): net saving under the switch-off assumption, read before headroom
            net_saved = None if extra is None else saved - extra
            rows.append({**{c: r[c] for c in KEYS}, "version": r["version"],
                         "energy_basis": "net" if net else "gross", "ai_efficiency_scale": k,
                         "saved_kwh": saved, "extra_model_kwh": extra, "net_saved_kwh": net_saved,
                         "headroom": head, "energy_method": method,
                         "measured_kwh_share": None if method == "pending" else share_v,
                         "params_status": status,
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
