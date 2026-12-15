"""What this file is for: the demand-shift exploration (D111, 11 Dec 2026). It asks whether charging more in some
hours, so that a share of flexible requests waits for the grid's cleanest hours, changes the electricity and carbon
of reaching each reliability level, and it logs the hourly quantities a later price schedule needs. New: written by
Reina's AI after the F1 results were viewed, so everything here is exploration and changes no main result.

Design (proposal-demand-shift-2026-12-03.md, approved in D111):
- Policies (D113). P1 (busy only): the 6 hours with the highest mean demand over the fold's training days, clean
  hours included. P2 (dirty only): the grid's 6 dirtiest hours on that day. P3 (busy x dirty, the main policy): the
  6 non-clean hours with the highest training-day demand x grid intensity. Destination: the grid's 6 cleanest hours
  on that day, minus any that are charged. Hours are the series' own clock hours (UTC for Azure,
  the trace clock for BurstGPT); intensity comes from f1_analysis.hour_intensity, the same profiles and day types as
  the main study. All three sets are fixed before the day, like a price list.
- Moving. A share (10% or 20%) of every minute's demand in a charged hour waits for destination hours that start 1
  to max_wait hours later (counted on the 24-hour loop: the day is treated as repeating, the like-day assumption),
  split equally between those hours and spread evenly over their minutes. If no destination hour is within
  max_wait, that hour's demand is not moved (logged). Total demand is unchanged.
- Forecast. Charged hours: the forecast x (1 - share) (only where demand moves). Destination hours: the forecast
  plus the exact moved amount, which is already queued.
- Margin. The main study's rules (D96), re-tuned on the shifted tune day: 'pct' via shaped.search_pct; 'hod' with
  the hour-of-day shape relearned from shifted training days. Accounting: the unchanged simulator.interval_metrics.
- Share 0 is the baseline and must reproduce results/runs_shaped.csv exactly (checked in main).
- Serving carbon: the moved work in server-hours (tokens / capacity / 3600) times the intensity difference between
  its destination and source hours, reported in kg CO2 per kW of busy-server power, because no sourced busy-power
  figure exists yet (Steven).

Outputs (results/exploration/shift/): runs.csv (one row per run), hourly.csv (24 rows per run with demand before and
after, servers, short minutes, idle kWh, intensity, charged and destination flags, moved tokens), moves.csv (one row
per run and source hour: tokens moved, destinations, wait). The analysis is in src/shift_analysis.py.

From cloud-forecasting/, with the code committed:
    python -m src.shift --series chat --folds 1,2 --scale 0.1 --approval D111
    python -m src.shift --series burstgpt_conv --folds 4,8,13,16 --scale 4.561e-05 --approval D111
It prints run counts only, never an energy or carbon value.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from . import f1_analysis, hourly, resimulate, shaped, simulator

OUT_DIR = "results/exploration/shift_v2"          # D113; shift/ (v1) is superseded
VERSION = "lgbm"
LEAD_MIN = shaped.LEAD_MIN
TARGETS = (0.1, 0.05, 0.01, 0.001, 0.0005)
GRIDS = ("ERCOT", "PJM")
N_HOURS = 6                                  # 25% of the day, the same cut as the dirtiest-hours share
POLICIES = ("P1", "P2", "P3")
SHARES = (0.1, 0.2)
MAX_WAITS = (12, 24)
DAY_TYPES = {"burstgpt_conv": "data/burstgpt/conversation/day_types.csv"}


# ---------------------------------------------------------------- pure functions (tested on made-up data)
def hour_sets(intensity: np.ndarray, busy: np.ndarray, policy: str, n: int = N_HOURS):
    """(charged, destination) hour lists (D113). clean = the grid's n cleanest hours.
    P1: the n busiest hours (training-day mean demand), clean ones included, as a plain peak price would.
    P2: the n dirtiest hours among the non-clean hours.
    P3: the n hours with the highest busy x intensity (roughly the carbon the hour's requests cause), non-clean only.
    destination = clean hours that are not charged. Ties go to the lower hour, so the sets are reproducible."""
    clean = sorted(sorted(range(24), key=lambda h: (intensity[h], h))[:n])
    rest = [h for h in range(24) if h not in clean]
    if policy == "P1":
        charged = sorted(sorted(range(24), key=lambda h: (-busy[h], h))[:n])
    elif policy == "P2":
        charged = sorted(sorted(rest, key=lambda h: (-intensity[h], h))[:n])
    elif policy == "P3":
        charged = sorted(sorted(rest, key=lambda h: (-busy[h] * intensity[h], h))[:n])
    else:
        raise ValueError(f"unknown policy {policy}")
    dest = [h for h in clean if h not in charged]
    if not dest:
        raise ValueError("no destination hour left")
    return charged, dest


def plan_moves(charged, dest, max_wait: int) -> dict:
    """{source hour: [destination hours]} with a wait of 1..max_wait hours on the 24-hour loop."""
    plan = {}
    for s in charged:
        plan[s] = [d for d in dest if 1 <= (d - s) % 24 <= max_wait]
    return plan


def shift_minutes(minutes: np.ndarray, hours: np.ndarray, plan: dict, share: float):
    """Move `share` of each minute's demand in a planned source hour to its destinations.
    minutes: N x 5 per-minute demand; hours: N interval hours. Returns (new minutes, moved_by_source {s: tokens},
    added per interval (N,), removed per interval (N,), flows {(s, d): tokens})."""
    m = np.asarray(minutes, dtype=float)
    hrs = np.asarray(hours)
    out = m.copy()
    removed = np.zeros(len(m))
    added = np.zeros(len(m))
    moved, flows = {}, {}
    if share == 0:
        return out, moved, added, removed, flows
    for s, dests in plan.items():
        src = hrs == s
        if not dests or not src.any():
            moved[s] = 0.0
            continue
        take = share * m[src]
        out[src] -= take
        removed[src] += take.sum(axis=1)
        total = float(take.sum())
        moved[s] = total
        for d in dests:
            dst = hrs == d
            n_min = int(dst.sum()) * 5
            if n_min == 0:
                raise ValueError(f"destination hour {d} has no intervals")
            per_min = total / len(dests) / n_min
            out[dst] += per_min
            added[dst] += per_min * 5
            flows[(s, d)] = flows.get((s, d), 0.0) + total / len(dests)
    return out, moved, added, removed, flows


def shift_forecast(forecast: np.ndarray, hours: np.ndarray, plan: dict, share: float, added: np.ndarray):
    """Charged hours (that move): forecast x (1 - share); every interval: + the exact queued amount added there."""
    f = np.asarray(forecast, dtype=float).copy()
    hrs = np.asarray(hours)
    for s, dests in plan.items():
        if dests:
            f[hrs == s] *= (1 - share)
    return f + added


# ---------------------------------------------------------------- data access
def _day_types(series):
    if series in DAY_TYPES:
        dt = pd.read_csv(simulator.ROOT / DAY_TYPES[series])
        return dict(zip(dt["trace_day"].astype(int), dt["day_type"]))
    return None


def day_intensity(series, day: pd.Timestamp, grid: str, profiles, day_types, day0) -> np.ndarray:
    """kg CO2 per MWh for clock hours 0..23 of one day of the series (same rules as the main study)."""
    clock = hourly.clock_of(series)
    starts = [day + pd.Timedelta(hours=h) for h in range(24)]
    rows = pd.DataFrame({"hour_start": [hourly.hour_label(t, clock, day0) for t in starts], "clock": clock})
    return f1_analysis.hour_intensity(rows, profiles, grid, day_types).to_numpy()


def busy_hours_profile(series, days, params) -> np.ndarray:
    """Mean demand per clock hour over the fold's training days (known before the tune and test days)."""
    tr = simulator._demand(series, 5, days["train_start"], days["train_end"] + pd.Timedelta(days=1), params)
    return tr["demand_tokens"].groupby(tr.index.hour).mean().reindex(range(24)).to_numpy(dtype=float)


def shifted_training_shape(series, days, scenario, params, profiles, day_types, day0):
    """hod shape from shifted training days: each training day reshaped with its own hour sets."""
    tr = simulator._demand(series, 5, days["train_start"], days["train_end"] + pd.Timedelta(days=1), params)
    s = tr["demand_tokens"].astype(float).copy()
    if scenario["share"] > 0:
        busy = busy_hours_profile(series, days, params)
        for day in sorted(set(s.index.normalize())):
            sel = s.index.normalize() == day
            ci = day_intensity(series, day, scenario["grid"], profiles, day_types, day0)
            charged, dest = hour_sets(ci, busy, scenario["policy"])
            plan = plan_moves(charged, dest, scenario["max_wait"])
            five = s[sel].to_numpy()[:, None] / 5 * np.ones((1, 5))    # 5-min totals as 5 equal minutes
            new, *_ = shift_minutes(five, s[sel].index.hour, plan, scenario["share"])
            s[sel] = new.sum(axis=1)
    return np.asarray(simulator.hour_of_day_shape(s))


def scenarios():
    out = [{"policy": "none", "share": 0.0, "max_wait": 0, "grid": "any"}]
    for p in POLICIES:
        for sh in SHARES:
            for w in MAX_WAITS:
                for g in GRIDS:
                    out.append({"policy": p, "share": sh, "max_wait": w, "grid": g})
    return out


def scenario_id(sc) -> str:
    if sc["policy"] == "none":
        return "base"
    return f"{sc['policy']}_s{int(round(sc['share'] * 100))}_w{sc['max_wait']}_{sc['grid']}"


def prepare(series, fold, day_key, sc, params, profiles, day_types, day0):
    """Shifted forecast, minutes, hours and logs for one day (tune or test)."""
    days, five, minutes, fc, chosen = simulator._day_inputs(series, fold, VERSION, LEAD_MIN, day_key, params)
    f = fc[chosen].to_numpy(dtype=float)
    hrs = five.index.hour.to_numpy()
    day = days[day_key]
    if sc["share"] > 0:
        busy = busy_hours_profile(series, days, params)
        ci = day_intensity(series, day, sc["grid"], profiles, day_types, day0)
        charged, dest = hour_sets(ci, busy, sc["policy"])
        plan = plan_moves(charged, dest, sc["max_wait"])
    else:
        charged, dest, plan = [], [], {}
    new_m, moved, added, removed, flows = shift_minutes(minutes, hrs, plan, sc["share"])
    new_f = shift_forecast(f, hrs, plan, sc["share"], added)
    if not math.isclose(new_m.sum(), np.asarray(minutes, dtype=float).sum(), rel_tol=1e-12):
        raise SystemExit("shifted demand does not add up to the original; stop, nothing written")
    return {"days": days, "five": five, "minutes": np.asarray(minutes, dtype=float), "new_minutes": new_m,
            "forecast": f, "new_forecast": new_f, "hours": hrs, "charged": charged, "dest": dest, "plan": plan,
            "moved": moved, "flows": flows}


def tune(series, fold, sc, target, params, profiles, day_types, day0, scale) -> dict:
    t = prepare(series, fold, "tune_day", sc, params, profiles, day_types, day0)
    capacity = params["capacity"] * scale
    if shaped.mode_of(series) == "pct":
        return {"mode": "pct", "c": shaped.search_pct(t["new_forecast"], t["new_minutes"], capacity, target)}
    shape = shifted_training_shape(series, t["days"], sc, params, profiles, day_types, day0)
    c = simulator.search_margin(t["new_forecast"], t["new_minutes"], capacity, target, shape[t["hours"]])
    return {"mode": "hod", "c": float(c), "shape": shape.tolist()}


def test(series, fold, sc, target, margin, params, profiles, day_types, day0, scale, commit, approval, sha):
    t = prepare(series, fold, "test_day", sc, params, profiles, day_types, day0)
    applied = shaped.applied_margin(margin, t["new_forecast"], t["hours"])
    capacity = params["capacity"] * scale
    m = simulator.interval_metrics(t["new_forecast"], t["new_minutes"], applied, capacity, params["idle_kw"])
    sid = scenario_id(sc)
    rid = f"{shaped.run_id(VERSION, series, fold, LEAD_MIN, scale, target, margin['mode'])}_{sid}"
    test_day = t["days"]["test_day"]
    clock = hourly.clock_of(series)
    ci = {g: day_intensity(series, test_day, g, profiles, day_types, day0) for g in GRIDS}
    total_tokens = float(t["minutes"].sum())
    moved_total = float(sum(t["moved"].values()))
    waits = [((d - s) % 24, v) for (s, d), v in t["flows"].items()]
    mean_wait = sum(w * v for w, v in waits) / moved_total if moved_total else 0.0
    server_hours = lambda tok: tok / (capacity * 3600)                  # noqa: E731  work in server-hours
    serving = {g: sum(server_hours(v) * (ci[g][d] - ci[g][s]) / 1000 for (s, d), v in t["flows"].items())
               for g in GRIDS}
    row = {"run_id": rid, "scenario": sid, "policy": sc["policy"], "share": sc["share"], "max_wait": sc["max_wait"],
           "grid": sc["grid"], "series": series, "version": VERSION, "fold": fold,
           "test_day": test_day.date().isoformat(), "lead_min": LEAD_MIN, "capacity_scale": scale,
           "shortage_target": target, "demand_measure": params["measure"],
           "margin": json.dumps(margin, allow_nan=False), "short_minute_pct": m["short_minute_pct"],
           "short_minutes": m["short_minutes"], "spare_server_hours": m["spare_server_hours"],
           "idle_kwh": m["idle_kwh"], "peak_servers_on": float(m["servers_on"].max()),
           "mean_servers_on": float(m["servers_on"].mean()),
           "charged_hours": " ".join(map(str, t["charged"])), "dest_hours": " ".join(map(str, t["dest"])),
           "total_tokens": total_tokens, "moved_tokens": moved_total,
           "moved_share_of_day": moved_total / total_tokens if total_tokens else 0.0,
           "unmoved_charged_hours": " ".join(str(s) for s, d in t["plan"].items() if not d),
           "mean_wait_h": mean_wait, "max_wait_h": max((w for w, _ in waits), default=0),
           "moved_server_hours": server_hours(moved_total),
           # check issue 3: only the scenario's own grid is meaningful; the other is left blank
           "serving_kg_per_kw_ERCOT": serving["ERCOT"] if sc["grid"] in ("ERCOT", "any") else None,
           "serving_kg_per_kw_PJM": serving["PJM"] if sc["grid"] in ("PJM", "any") else None,
           "params_status": params["status"], "code_commit": commit, "approval": approval, "forecast_sha256": sha,
           "run_timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    rows = []
    for h in range(24):
        mask = t["hours"] == h
        if mask.sum() != 12:
            raise SystemExit(f"{rid}: hour {h} has {int(mask.sum())} intervals, not 12; nothing written")
        spare = float(m["spare_servers"][mask].sum() / 12)
        rows.append({"run_id": rid, "hour_start": hourly.hour_label(t["five"].index[mask][0], clock, day0),
                     "clock": clock, "hour": h, "servers_on_hours": float(m["servers_on"][mask].sum() / 12),
                     "peak_servers_on": float(m["servers_on"][mask].max()),
                     "spare_server_hours": spare, "short_minutes": int(m["short_by_interval"][mask].sum()),
                     "idle_kwh": spare * float(params["idle_kw"]),
                     "demand_tokens_before": float(t["minutes"][mask].sum()),
                     "demand_tokens_after": float(t["new_minutes"][mask].sum()),
                     "forecast_tokens_after": float(t["new_forecast"][mask].sum()),
                     "charged": int(h in t["charged"]), "destination": int(h in t["dest"]),
                     "kg_per_mwh_ERCOT": float(ci["ERCOT"][h]), "kg_per_mwh_PJM": float(ci["PJM"][h])})
    if sum(r["short_minutes"] for r in rows) != m["short_minutes"]:
        raise SystemExit(f"{rid}: hourly short minutes do not add up; stop, nothing written")
    if not abs(math.fsum(r["idle_kwh"] for r in rows) - m["idle_kwh"]) <= hourly.KWH_TOLERANCE:
        raise SystemExit(f"{rid}: hourly idle kWh do not add up; stop, nothing written")
    moves = [{"run_id": rid, "source_hour": s, "tokens": float(t["moved"].get(s, 0.0)),
              "destinations": " ".join(map(str, d)), "n_destinations": len(d)} for s, d in t["plan"].items()]
    return row, rows, moves


def main(argv=None):
    ap = argparse.ArgumentParser(description="Demand-shift exploration (D111).")
    ap.add_argument("--series", required=True)
    ap.add_argument("--folds", required=True)
    ap.add_argument("--scale", type=float, required=True)
    ap.add_argument("--approval", required=True)
    ap.add_argument("--profiles", default="data/carbon/profiles.csv")
    a = ap.parse_args(argv)
    resimulate.check_approval(a.approval)
    root = simulator.ROOT
    commit = simulator.code_commit(root)
    params = simulator._params()
    profiles = pd.read_csv(root / a.profiles)
    day_types = _day_types(a.series)
    day0 = hourly.trace_day0(a.series) if hourly.clock_of(a.series) == "trace" else None
    folds = [int(x) for x in a.folds.split(",")]
    # D112: instead of resimulate.check_forecast (R103, refused once any simulation input changed), each forecast
    # must hash to the sha256 recorded with the main study's shaped runs, and the share-0 baseline must reproduce
    # those runs exactly (checked below), which also catches any change in the series' own inputs.
    main_runs = pd.read_csv(root / shaped.RUNS_FILE, float_precision="round_trip")   # exact floats for the baseline check
    shas = {}
    for fold in folds:
        path = root / f"results/forecasts/{VERSION}_{a.series}_fold{fold}_lead{LEAD_MIN}.csv"
        raw = path.read_bytes()
        sha = hashlib.sha256(raw).hexdigest()
        # AI-88: the BurstGPT forecasts were hashed with Windows line endings; a Linux checkout has LF. Only that
        # difference is accepted: the hash of the same bytes with CRLF restored must match.
        crlf = hashlib.sha256(raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")).hexdigest()
        rec = main_runs[(main_runs["series"] == a.series) & (main_runs["fold"] == fold)
                        & (main_runs["version"] == VERSION)]["forecast_sha256"].dropna().unique()
        accepted = (sha, crlf) if a.series.startswith("burstgpt") else (sha,)     # D112: CRLF exception, BurstGPT only
        if len(rec) != 1 or rec[0] not in accepted:
            raise SystemExit(f"{path.name}: sha256 {sha[:12]} does not match the main study ({list(rec)}); "
                             "nothing written")
        shas[fold] = rec[0]
    out = root / OUT_DIR
    out.mkdir(parents=True, exist_ok=True)
    tag = f"{a.series}_c{a.scale}"
    paths = {k: out / f"{k}_{tag}.csv" for k in ("runs", "hourly", "moves")}
    if any(p.exists() for p in paths.values()):
        raise SystemExit(f"Output for {tag} already exists; append-only, nothing written")
    runs, hours, moves = [], [], []
    for sc in scenarios():
        for fold in folds:
            for target in TARGETS:
                margin = tune(a.series, fold, sc, target, params, profiles, day_types, day0, a.scale)
                r, h, mv = test(a.series, fold, sc, target, margin, params, profiles, day_types, day0, a.scale,
                                commit, a.approval, shas[fold])
                runs.append(r); hours.extend(h); moves.extend(mv)
    runs = pd.DataFrame(runs)
    # Baseline check: share 0 must reproduce the main study's runs exactly (same margin, same idle kWh).
    base = runs[runs["scenario"] == "base"].copy()
    base["main_id"] = base["run_id"].str.replace("_base$", "", regex=True)
    ref = main_runs.set_index("run_id")
    missing = sorted(set(base["main_id"]) - set(ref.index))
    if missing:
        raise SystemExit(f"Baseline runs not in {shaped.RUNS_FILE}: {missing[:3]}; nothing written")
    for _, r in base.iterrows():
        q = ref.loc[r["main_id"]]
        if not (float(q["idle_kwh"]) == r["idle_kwh"] and float(q["short_minute_pct"]) == r["short_minute_pct"]
                and json.loads(q["margin"]) == json.loads(r["margin"])):
            raise SystemExit(f"Baseline {r['run_id']} does not reproduce the main study; stop, nothing written")
    runs.to_csv(paths["runs"], index=False)
    pd.DataFrame(hours).to_csv(paths["hourly"], index=False)
    pd.DataFrame(moves).to_csv(paths["moves"], index=False)
    print(f"{len(runs)} runs, {len(hours)} hourly rows, {len(moves)} move rows for {tag} "
          f"({runs['scenario'].nunique()} scenarios); baseline reproduces {len(base)} main-study runs exactly.")


if __name__ == "__main__":
    main()
