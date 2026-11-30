"""What this file is for: the F1 analysis of protocol v0.6 (D91, section 6): the reliability price curve (electricity
and grid carbon at each reliability level, read at ACHIEVED test-day reliability), the step cost between levels,
the "not separable" rule, the robustness rule, the share of each step's extra carbon in the grid's dirtiest 25% of
hours, the 2.7 kW range, and two figures. Owner: Reina (task R2). New (30 Nov 2026): first version, written before
any F1 result exists and tested on made-up data only (src/tests/test_f1_analysis.py).

Inputs (formats fixed here so the producers can match them):
- results/runs.csv (simulator; one row per run; uses series, version, fold, test_day, lead_min, capacity_scale,
  demand_measure, shortage_target, short_minute_pct, spare_server_hours, idle_kwh).
- results/runs_hourly.csv (src/hourly.py, protocol v0.6 §5.3): run_id, hour_start, clock, servers_on_hours,
  spare_server_hours, short_minutes, idle_kwh. hour_start is an ISO time "YYYY-MM-DDTHH:00:00Z" when clock is
  "utc" (Azure), and "dNNN-HH" (trace day NNN from 0, hour HH of the trace's own local clock) when clock is
  "trace" (BurstGPT).
- data/carbon/profiles.csv (task S2, v0.6 §5.4): grid, day_type ("weekday" or "nonweekday"), local_hour (0-23,
  hour START in the grid's local time), kg_per_mwh.
- data/carbon/exact_hours.csv (optional check, Azure only): grid, hour_start_utc, kg_per_mwh.
- For BurstGPT: a day-type file (task D2): trace_day, day_type.

Rules (protocol v0.6 §6):
- Levels are reliability 90, 95, 99, 99.9 and 100%, i.e. achieved short-minute share s* = 0.10, 0.05, 0.01, 0.001
  and 0. Each curve (one version, series, fold, test day, lead, scale, demand measure) is read at each s* with the
  v0.4 interpolation (same rules as src/matched.py: sort by achieved share then target; two bracketing points,
  never extrapolated; exact hits used as they are, ties averaged and flagged). No bracket -> "not reached".
- Carbon of a run = sum over its hours of idle_kwh / 1000 x intensity of that hour (profiles: by the grid's local
  hour and day type; Azure UTC hours are shifted by the grid's UTC offset). Carbon is then interpolated like kWh.
- Step cost = value at the more reliable level minus value at the less reliable level. "Not separable" (v0.6
  §6.2): if the runs tuned at the two levels' targets reached achieved shares closer than half the target gap.
  "Not reached" if either level is not reached.
- Robustness (v0.6 §6.4): a statement holds if it holds in total and on the required share of like test days
  (Azure: every like day; BurstGPT: at least 75%); otherwise "inconclusive". The statement tested here is "the
  step costs more per percentage point of reliability than the step before it".
- Dirtiest-hours share (secondary, v0.6 §6.5): per test day, the 25% of hours with the highest intensity on that
  grid; share of the step's extra kg CO2 that falls in them, computed from the runs tuned at the two targets
  (hourly data exists per run, not per interpolated level).
- Range: the 2.7 kW case multiplies kWh and kg by 2.7 / 1.86 (v0.6 §5.5); it is a range, not a robustness check.

Run from cloud-forecasting/:  python -m src.f1_analysis --series chat --scale 0.1
Prints only row counts. Figures are written but must not be opened before the agreed first look (D92).
"""
from __future__ import annotations
import argparse
import math
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
LEVELS = ((0.90, 0.10), (0.95, 0.05), (0.99, 0.01), (0.999, 0.001), (1.0, 0.0))   # (reliability, s*)
# Tuned targets that stand for each level (100% runs as 0.0005, v0.6 §5.1.5).
LEVEL_TARGET = {0.90: 0.10, 0.95: 0.05, 0.99: 0.01, 0.999: 0.001, 1.0: 0.0005}
CURVE_KEYS = ["series", "version", "fold", "test_day", "lead_min", "capacity_scale", "demand_measure"]
UTC_OFFSET = {"ERCOT": -5, "PJM": -4, "CAISO": -7}     # May 2024 (CDT, EDT, PDT); no DST change in May
LIKE_FOLDS = {"chat": [1, 2], "coding": [2, 3, 4]}     # v0.6 §5.1.2 (strict rule, D91 V1)
REQUIRED_SHARE = {"azure": 1.0, "burstgpt": 0.75}      # v0.6 §6.4
IDLE_KW, IDLE_KW_HIGH = 1.86, 2.7
TOL = 1e-12
NOT_REACHED, NOT_SEPARABLE = "not reached", "not separable"


# ---------------------------------------------------------------- carbon of one run
def _azure_local(hour_start: str, offset: int):
    t = pd.Timestamp(hour_start).tz_convert(None) + pd.Timedelta(hours=offset)
    return t.hour, ("weekday" if t.dayofweek < 5 else "nonweekday")


def hour_intensity(hourly: pd.DataFrame, profiles: pd.DataFrame, grid: str, day_types: dict | None = None) -> pd.Series:
    """kg CO2 per MWh for each hourly row on one grid. Azure (clock utc): local hour and day type from the UTC hour
    and the grid's offset. BurstGPT (clock trace): the trace's own hour is taken as the grid's local hour (stated
    assumption, v0.6 §5.4) and the day type comes from day_types {trace_day: day_type}."""
    prof = profiles[profiles["grid"] == grid].set_index(["day_type", "local_hour"])["kg_per_mwh"]
    if prof.empty:
        raise ValueError(f"No carbon profile for grid {grid}")
    out = []
    for hs, clock in zip(hourly["hour_start"], hourly["clock"]):
        if clock == "utc":
            hour, dtype = _azure_local(hs, UTC_OFFSET[grid])
        elif clock == "trace":
            day, hour = hs[1:].split("-")
            if day_types is None or int(day) not in day_types:
                raise ValueError(f"No day type for trace day {day}")
            dtype, hour = day_types[int(day)], int(hour)
        else:
            raise ValueError(f"Unknown clock {clock}")
        if (dtype, hour) not in prof.index:
            raise ValueError(f"Profile for {grid} has no value for {dtype} hour {hour}")
        out.append(float(prof[(dtype, hour)]))
    return pd.Series(out, index=hourly.index)


def run_carbon(runs: pd.DataFrame, hourly: pd.DataFrame, profiles: pd.DataFrame, grids, day_types=None,
               tol_kwh: float = 1e-9) -> pd.DataFrame:
    """Adds kg_co2_<grid> to each run (sum over its hours) and mean_servers_on. Stops if a run's hourly idle kWh
    do not add up to its daily idle_kwh (v0.6 §8) or a run has no hourly rows."""
    runs = runs.copy()
    for g in grids:
        h = hourly.assign(kg=hourly["idle_kwh"].astype(float) / 1000 * hour_intensity(hourly, profiles, g, day_types))
        runs[f"kg_co2_{g}"] = runs["run_id"].map(h.groupby("run_id")["kg"].sum())
    sums = hourly.groupby("run_id").agg(idle=("idle_kwh", "sum"), son=("servers_on_hours", "sum"),
                                        n=("idle_kwh", "size"))
    missing = set(runs["run_id"]) - set(sums.index)
    if missing:
        raise ValueError(f"Runs without hourly rows: {sorted(missing)[:3]}")
    diff = (runs.set_index("run_id")["idle_kwh"].astype(float) - sums["idle"]).abs()
    if (diff > tol_kwh).any():
        raise ValueError("Hourly idle kWh do not add up to the daily row; stop (protocol v0.6 §8)")
    runs["mean_servers_on"] = runs["run_id"].map(sums["son"] / sums["n"])
    return runs


# ---------------------------------------------------------------- reading at achieved reliability
def read_at(points: pd.DataFrame, s_star: float, values) -> dict:
    """v0.4 interpolation (same rules as src/matched.interpolate) for any value columns."""
    p = points[points["short_minute_pct"].notna()].copy()
    p["short_minute_pct"] = p["short_minute_pct"].astype(float)
    p = p.sort_values(["short_minute_pct", "shortage_target"], kind="mergesort").reset_index(drop=True)
    s = p["short_minute_pct"].to_numpy()
    out = {v: None for v in values}
    hit = np.flatnonzero(np.abs(s - s_star) <= TOL)
    below = np.flatnonzero(s <= s_star + TOL)
    above = np.flatnonzero(s >= s_star - TOL)
    if len(hit):
        for v in values:
            out[v] = float(p.loc[hit, v].astype(float).mean())
        out["status"] = "exact" if len(hit) == 1 else "exact (tie, mean)"
        return out
    if len(below) == 0 or len(above) == 0:
        out["status"] = NOT_REACHED
        return out
    lo, hi = int(below[-1]), int(above[0])
    w = (s_star - s[lo]) / (s[hi] - s[lo])
    for v in values:
        a, b = float(p.loc[lo, v]), float(p.loc[hi, v])
        out[v] = a + w * (b - a)
    out["status"] = "interpolated"
    return out


def levels(runs: pd.DataFrame, grids) -> pd.DataFrame:
    values = ["idle_kwh", "spare_server_hours", "mean_servers_on"] + [f"kg_co2_{g}" for g in grids]
    rows = []
    for key, pts in runs.groupby(CURVE_KEYS, dropna=False):
        for rel, s_star in LEVELS:
            r = read_at(pts, s_star, values)
            rows.append({**dict(zip(CURVE_KEYS, key)), "reliability": rel, "s_star": s_star, **r})
    return pd.DataFrame(rows)


def steps(lv: pd.DataFrame, runs: pd.DataFrame, grids) -> pd.DataFrame:
    """Step cost between consecutive levels, per curve, with not reached / not separable."""
    values = ["idle_kwh"] + [f"kg_co2_{g}" for g in grids]
    rows = []
    for key, g in lv.groupby(CURVE_KEYS, dropna=False):
        g = g.set_index("reliability")
        pts = runs.merge(pd.DataFrame([dict(zip(CURVE_KEYS, key))]), on=CURVE_KEYS)
        for (r1, _), (r2, _) in zip(LEVELS[:-1], LEVELS[1:]):
            row = {**dict(zip(CURVE_KEYS, key)), "from": r1, "to": r2, "points": round((r2 - r1) * 100, 6)}
            a = pts[np.isclose(pts["shortage_target"].astype(float), LEVEL_TARGET[r1])]
            b = pts[np.isclose(pts["shortage_target"].astype(float), LEVEL_TARGET[r2])]
            gap = abs(LEVEL_TARGET[r1] - LEVEL_TARGET[r2])
            if NOT_REACHED in (g.loc[r1, "status"], g.loc[r2, "status"]):
                row["status"] = NOT_REACHED
            elif len(a) and len(b) and abs(float(a["short_minute_pct"].iloc[0]) - float(b["short_minute_pct"].iloc[0])) < gap / 2:
                row["status"] = NOT_SEPARABLE
            else:
                row["status"] = "ok"
            for v in values:
                row[f"d_{v}"] = (g.loc[r2, v] - g.loc[r1, v]) if row["status"] == "ok" else None
                row[f"d_{v}_per_point"] = row[f"d_{v}"] / row["points"] if row[f"d_{v}"] is not None else None
            rows.append(row)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- robustness and dirtiest hours
def robustness(st: pd.DataFrame, dataset: str, like_days, value: str = "d_idle_kwh_per_point") -> pd.DataFrame:
    """For each step after the first: does it cost more per point than the step before? Holds if true in total
    (sum over like days) and on the required share of like days; otherwise inconclusive (v0.6 §6.4)."""
    need = REQUIRED_SHARE[dataset]
    s = st[st["test_day"].isin(like_days)]
    rows = []
    group = [k for k in CURVE_KEYS if k not in ("fold", "test_day")]
    for key, g in s.groupby(group, dropna=False):
        order = list(zip(LEVELS[:-1], LEVELS[1:]))
        for (prev, cur) in zip(order[:-1], order[1:]):
            p = g[g["from"] == prev[0][0]].set_index("test_day")
            c = g[g["from"] == cur[0][0]].set_index("test_day")
            days = [d for d in like_days if d in p.index and d in c.index
                    and p.loc[d, "status"] == "ok" and c.loc[d, "status"] == "ok"]
            row = {**dict(zip(group, key)), "step": f"{cur[0][0]}->{cur[1][0]}", "vs_step": f"{prev[0][0]}->{prev[1][0]}",
                   "like_days": len(like_days), "usable_days": len(days)}
            if len(days) < len(like_days):
                row["verdict"] = "inconclusive (step not usable on every like day)"
            else:
                per_day = [c.loc[d, value] > p.loc[d, value] for d in days]
                total_c = sum(c.loc[d, value] for d in days)
                total_p = sum(p.loc[d, value] for d in days)
                share = sum(per_day) / len(days)
                if total_c > total_p and share >= need - TOL:
                    row["verdict"] = "costs more per point (holds)"
                elif total_c < total_p and (1 - share) >= need - TOL:
                    row["verdict"] = "costs less per point (holds)"
                else:
                    row["verdict"] = "inconclusive"
                row["share_of_days"] = share
            rows.append(row)
    return pd.DataFrame(rows)


def dirtiest_share(runs: pd.DataFrame, hourly: pd.DataFrame, profiles, grid: str, day_types=None, q: float = 0.25):
    """Per curve and step: share of the step's extra kg CO2 (runs tuned at the two targets) in the day's dirtiest
    25% of hours on this grid. Empty if a run is missing or the step adds no carbon."""
    h = hourly.assign(ci=hour_intensity(hourly, profiles, grid, day_types))
    rows = []
    for key, pts in runs.groupby(CURVE_KEYS, dropna=False):
        for (r1, _), (r2, _) in zip(LEVELS[:-1], LEVELS[1:]):
            a = pts[np.isclose(pts["shortage_target"].astype(float), LEVEL_TARGET[r1])]
            b = pts[np.isclose(pts["shortage_target"].astype(float), LEVEL_TARGET[r2])]
            row = {**dict(zip(CURVE_KEYS, key)), "grid": grid, "from": r1, "to": r2, "dirtiest_share": None}
            if len(a) and len(b):
                ha = h[h["run_id"] == a["run_id"].iloc[0]].set_index("hour_start")
                hb = h[h["run_id"] == b["run_id"].iloc[0]].set_index("hour_start")
                d = (hb["idle_kwh"] - ha["idle_kwh"]).astype(float) / 1000 * hb["ci"]
                cut = hb["ci"].quantile(1 - q)
                dirty = d[hb["ci"] >= cut - TOL].sum()
                total = d.sum()
                row["dirtiest_share"] = float(dirty / total) if abs(total) > TOL else None
            rows.append(row)
    return pd.DataFrame(rows)


def with_range(df: pd.DataFrame) -> pd.DataFrame:
    """The 2.7 kW range: kWh and kg columns x 2.7 / 1.86 (v0.6 §5.5)."""
    f = IDLE_KW_HIGH / IDLE_KW
    cols = [c for c in df.columns if ("kwh" in c or "kg_co2" in c)]
    out = df.copy()
    for c in cols:
        out[c] = pd.to_numeric(out[c], errors="coerce") * f
    return out.assign(idle_kw=IDLE_KW_HIGH)


# ---------------------------------------------------------------- figures (written, not opened before the first look)
def figures(lv: pd.DataFrame, grids, out_dir: Path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    out_dir.mkdir(parents=True, exist_ok=True)
    for (series, version, scale), g in lv.groupby(["series", "version", "capacity_scale"]):
        fig, axes = plt.subplots(1, 1 + len(grids), figsize=(5 * (1 + len(grids)), 4))
        for ax, col, label in zip(axes, ["idle_kwh"] + [f"kg_co2_{x}" for x in grids],
                                  ["Idle electricity (kWh/day)"] + [f"Carbon on {x} (kg CO2/day)" for x in grids]):
            for day, d in g.groupby("test_day"):
                d = d[d["status"] != NOT_REACHED]
                ax.plot(d["reliability"] * 100, d[col], marker="o", label=str(day))
            ax.set_xlabel("Reliability reached (%)"); ax.set_ylabel(label); ax.legend(fontsize=7)
        fig.suptitle(f"Reliability price curve: {series}, {version}, capacity scale {scale}")
        fig.tight_layout(); fig.savefig(out_dir / f"price_curve_{series}_{version}_c{scale}.png", dpi=150)
        plt.close(fig)


def main(argv=None):
    ap = argparse.ArgumentParser(description="F1 analysis (protocol v0.6 section 6).")
    ap.add_argument("--series", default="chat")
    ap.add_argument("--scale", type=float, default=0.1)
    ap.add_argument("--dataset", choices=["azure", "burstgpt"], default="azure")
    ap.add_argument("--grids", default="ERCOT,PJM")
    ap.add_argument("--runs", default=str(ROOT / "results/runs.csv"))
    ap.add_argument("--hourly", default=str(ROOT / "results/runs_hourly.csv"))
    ap.add_argument("--profiles", default=str(ROOT / "data/carbon/profiles.csv"))
    ap.add_argument("--day-types", default=None, help="BurstGPT: CSV trace_day,day_type")
    ap.add_argument("--like-days", default=None, help="comma-separated test days; default from LIKE_FOLDS")
    ap.add_argument("--out", default=str(ROOT / "results/f1"))
    ap.add_argument("--no-figures", action="store_true")
    a = ap.parse_args(argv)
    grids = a.grids.split(",")
    runs = pd.read_csv(a.runs)
    runs = runs[(runs["series"] == a.series) & np.isclose(runs["capacity_scale"].astype(float), a.scale)
                & runs["version"].isin(["lgbm", "naive_yday"])]
    hourly = pd.read_csv(a.hourly)
    hourly = hourly[hourly["run_id"].isin(runs["run_id"])]
    profiles = pd.read_csv(a.profiles)
    day_types = None
    if a.day_types:
        dt = pd.read_csv(a.day_types)
        day_types = dict(zip(dt["trace_day"].astype(int), dt["day_type"]))
    runs = run_carbon(runs, hourly, profiles, grids, day_types)
    lv = levels(runs, grids)
    st = steps(lv, runs, grids)
    if a.like_days:
        like = a.like_days.split(",")
    else:
        like = sorted(runs[runs["fold"].isin(LIKE_FOLDS.get(a.series, []))]["test_day"].unique())
    rb = robustness(st, a.dataset, like)
    ds = pd.concat([dirtiest_share(runs, hourly, profiles, g, day_types) for g in grids])
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    tag = f"{a.dataset}_{a.series}_c{a.scale}"
    for name, df in (("levels", lv), ("steps", st), ("robustness", rb), ("dirtiest_share", ds),
                     ("levels_2.7kW", with_range(lv)), ("steps_2.7kW", with_range(st))):
        df.to_csv(out / f"{name}_{tag}.csv", index=False)
    if not a.no_figures:
        figures(lv, grids, out)
    print(f"wrote {len(lv)} level rows, {len(st)} step rows, {len(rb)} robustness rows, {len(ds)} dirtiest-hour rows")


if __name__ == "__main__":
    main()
