"""What this file is for: the F1 analysis of protocol v0.6 (D91, section 6): the reliability price curve (electricity
and grid carbon at each reliability level, read at ACHIEVED test-day reliability), the step cost between levels,
the "not separable" rule, the robustness rule, the share of each step's extra carbon in the grid's dirtiest 25% of
hours, the 2.7 kW range, and two figures. Owner: Reina (task R2). New (30 Nov 2026): first version, written before
any F1 result exists and tested on made-up data only (src/tests/test_f1_analysis.py). Revised the same day after
the independent R2 verification reopened it: Azure 99.9/100% blanked ("too few minutes to estimate"); like-day and
in_main_result columns; stops on blank or duplicate carbon values, blank kWh, runs without 24 hours, duplicate runs
at a target, misaligned hours, or fewer than 2 like days; "run missing at target"; exact top-25% hours; BurstGPT
75% rule over all like days; robustness on kWh and each grid's carbon; non-monotone flag; Memorial Day;
second figure. The statement the robustness rule tests is open for the team (decisions-waiting #44). Revised again
30 Nov after a second verifier reopened R2: main keeps only the v0.6 design runs (level targets, 10-minute lead,
weighted demand) and prints how many rows it dropped and why; BurstGPT uses all its test days as like days (§6.4,
D92); coding has no like-day rule in §5.1.2, so --like-days is required for it; dirtiest-share rows carry status,
like_day, in_main_result and a flag for shares outside 0-1, tied hours at the 25% cut-off are split proportionally,
and the figure shows one bar per version; "not separable (no achieved share)"; Azure robustness at 99.9/100% is
"too few minutes to estimate"; robustness rows say the statement is pending #44; non-monotone flag on exact hits as
in src/matched.py; every hourly row must fall on its run's test day.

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
  If a run tuned at either target has no achieved share: "not separable (no achieved share)".
- Design filter (v0.6 §3, §5.1.5): only runs at the five level targets, lead_min 10 and demand_measure weighted are
  used; other rows (e.g. D77's 0.005-0.03 targets) are dropped, never used as interpolation points.
- Like days: Azure chat folds 1-2 (v0.6 §5.1.2); Azure coding: none stated, --like-days required; BurstGPT: all
  test days (v0.6 §6.4 "75% of test days"; D92 "8-10 like test days"), unless --like-days is given.
- Robustness (v0.6 §6.4): a statement holds if it holds in total and on the required share of like test days
  (Azure: every like day; BurstGPT: at least 75%); otherwise "inconclusive". The statement tested here is "the
  step costs more per percentage point of reliability than the step before it" (pending team decision #44).
- Dirtiest-hours share (secondary, v0.6 §6.5): per test day, the 25% of hours with the highest intensity on that
  grid; share of the step's extra kg CO2 that falls in them, computed from the runs tuned at the two targets
  (hourly data exists per run, not per interpolated level). Hours tied in intensity at the cut-off share the
  remaining weight equally (see _dirty_weights). Shares outside 0-1 are flagged (mixed-sign hourly differences).
- Every hourly row must fall on its run's test day (UTC date for Azure; trace day for BurstGPT), or it stops.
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
# v0.6 §5.1.2 (strict rule, D91 V1) names like folds for chat only (1 and 2). It says coding fold 1 fails but does
# not say coding folds 2-4 pass, so coding has no default: --like-days is required (question for Reina).
LIKE_FOLDS = {"chat": [1, 2]}
LEAD_MIN, DEMAND_MEASURE = 10, "weighted"              # v0.6 §3: 10-minute lead, weighted-token demand (D52)
REQUIRED_SHARE = {"azure": 1.0, "burstgpt": 0.75}      # v0.6 §6.4
IDLE_KW, IDLE_KW_HIGH = 1.86, 2.7
TOL = 1e-12
NOT_REACHED, NOT_SEPARABLE = "not reached", "not separable"
NOT_OBSERVED_LOW = "not observed (all runs more reliable)"   # s* above every achieved share
TOO_FEW = "too few minutes to estimate"                        # Azure 99.9% and 100% (v0.6 §4, §6.3)
RUN_MISSING = "run missing at target"
NO_SHARE = "not separable (no achieved share)"                 # a tuned run has no short_minute_pct
SHARE_FLAG = "outside 0-1 (mixed-sign hourly differences)"
STATEMENT = "step costs more per percentage point of reliability than the step before"
STATEMENT_STATUS = "statement pending team decision #44"
ALLOWED_LEVELS = {"azure": (0.90, 0.95, 0.99), "burstgpt": (0.90, 0.95, 0.99, 0.999, 1.0)}   # v0.6 §6.3
HOLIDAYS = {"2024-05-27"}                                      # Memorial Day: non-weekday (v0.6 §5.4)
HOURS_PER_DAY = 24


# ---------------------------------------------------------------- carbon of one run
def _azure_local(hour_start: str, offset: int):
    t = pd.Timestamp(hour_start).tz_convert(None) + pd.Timedelta(hours=offset)
    weekday = t.dayofweek < 5 and t.strftime("%Y-%m-%d") not in HOLIDAYS
    return t.hour, ("weekday" if weekday else "nonweekday")


def hour_intensity(hourly: pd.DataFrame, profiles: pd.DataFrame, grid: str, day_types: dict | None = None) -> pd.Series:
    """kg CO2 per MWh for each hourly row on one grid. Azure (clock utc): local hour and day type from the UTC hour
    and the grid's offset. BurstGPT (clock trace): the trace's own hour is taken as the grid's local hour (stated
    assumption, v0.6 §5.4) and the day type comes from day_types {trace_day: day_type}."""
    g = profiles[profiles["grid"] == grid]
    if g.empty:
        raise ValueError(f"No carbon profile for grid {grid}")
    if g.duplicated(["day_type", "local_hour"]).any():
        raise ValueError(f"Duplicate profile rows for grid {grid}")
    vals = pd.to_numeric(g["kg_per_mwh"], errors="coerce")
    if not np.isfinite(vals).all() or (vals < 0).any():
        raise ValueError(f"Blank, non-numeric or negative carbon value for grid {grid}; stop (protocol v0.6 §8)")
    prof = g.assign(kg_per_mwh=vals).set_index(["day_type", "local_hour"])["kg_per_mwh"]
    out = []
    for hs, clock in zip(hourly["hour_start"], hourly["clock"]):
        if clock == "utc":
            hour, dtype = _azure_local(hs, UTC_OFFSET[grid])
        elif clock == "trace":
            day, hour = hs[1:].split("-")
            if isinstance(day_types, str):          # V18 fallback: day type not used, one profile for all days
                dtype, hour = day_types, int(hour)
            elif day_types is None or int(day) not in day_types:
                raise ValueError(f"No day type for trace day {day}")
            else:
                dtype, hour = day_types[int(day)], int(hour)
        else:
            raise ValueError(f"Unknown clock {clock}")
        if (dtype, hour) not in prof.index:
            raise ValueError(f"Profile for {grid} has no value for {dtype} hour {hour}")
        out.append(float(prof[(dtype, hour)]))
    return pd.Series(out, index=hourly.index)


def run_carbon(runs: pd.DataFrame, hourly: pd.DataFrame, profiles: pd.DataFrame, grids, day_types=None,
               tol_kwh: float = 1e-9, trace_day0=None) -> pd.DataFrame:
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
    if runs["run_id"].duplicated().any():
        raise ValueError("Duplicate run_id in runs")
    if hourly.duplicated(["run_id", "hour_start"]).any():
        raise ValueError("Duplicate hourly rows")
    bad_n = sums.loc[sums.index.isin(runs["run_id"]), "n"]
    if (bad_n != HOURS_PER_DAY).any():
        raise ValueError(f"Runs without exactly {HOURS_PER_DAY} hourly rows; stop (protocol v0.6 §8)")
    daily = pd.to_numeric(runs.set_index("run_id")["idle_kwh"], errors="coerce")
    if not np.isfinite(daily).all() or not np.isfinite(pd.to_numeric(hourly["idle_kwh"], errors="coerce")).all():
        raise ValueError("Blank idle kWh in runs or hourly rows; stop (protocol v0.6 §8)")
    diff = (daily - sums["idle"]).abs()
    if (diff > tol_kwh).any():
        raise ValueError("Hourly idle kWh do not add up to the daily row; stop (protocol v0.6 §8)")
    _check_test_day(runs, hourly, trace_day0)
    runs["mean_servers_on"] = runs["run_id"].map(sums["son"] / sums["n"])
    return runs


def _trace_day(test_day, day0=None) -> int:
    """BurstGPT test_day as a trace day number: "dNNN" (as in hour_start), a whole number, or the stand-in ISO date
    that simulator.simulate writes to runs.csv (2 Dec, David's AI: the trace's day 0 is placed on a stand-in date by
    data/prepare_burstgpt.py, so trace day = date - day0; day0 is needed and given by main())."""
    s = str(test_day).strip()
    if day0 is not None and len(s) == 10 and s[4] == "-" and s[7] == "-":
        n = (pd.Timestamp(s) - pd.Timestamp(str(day0))).days
        if n < 0:
            raise ValueError(f"BurstGPT test_day {test_day!r} is before trace day 0 ({day0}); stop")
        return n
    s = s[1:] if s.startswith("d") else s
    if not s.isdigit():
        raise ValueError(f"BurstGPT test_day {test_day!r} is not a trace day (dNNN, a number, or an ISO date with "
                         "a known day 0); stop")
    return int(s)


def _check_test_day(runs: pd.DataFrame, hourly: pd.DataFrame, trace_day0=None):
    """Stops if any hourly row of a run is not on the run's test day: the UTC calendar date for clock utc (Azure
    test days are UTC days, v0.6 §5.1.2) and the trace day for clock trace (BurstGPT, v0.6 §5.2.1)."""
    day = runs.set_index("run_id")["test_day"]
    for rid, hs, clock in zip(hourly["run_id"], hourly["hour_start"], hourly["clock"]):
        if rid not in day.index:
            continue
        if clock == "utc":
            ok = pd.Timestamp(hs).tz_convert("UTC").date() == pd.Timestamp(str(day[rid])).date()
        elif clock == "trace":
            ok = int(str(hs)[1:].split("-")[0]) == _trace_day(day[rid], trace_day0)
        else:
            raise ValueError(f"Unknown clock {clock}")
        if not ok:
            raise ValueError(f"Hourly row {hs} of run {rid} is not on its test day {day[rid]}; stop")


# ---------------------------------------------------------------- reading at achieved reliability
def read_at(points: pd.DataFrame, s_star: float, values) -> dict:
    """v0.4 interpolation (same rules as src/matched.interpolate) for any value columns."""
    p = points[points["short_minute_pct"].notna()].copy()
    p["short_minute_pct"] = p["short_minute_pct"].astype(float)
    p = p.sort_values(["short_minute_pct", "shortage_target"], kind="mergesort").reset_index(drop=True)
    s = p["short_minute_pct"].to_numpy()
    out = {v: None for v in values}
    out["non_monotone"] = ""
    hit = np.flatnonzero(np.abs(s - s_star) <= TOL)
    below = np.flatnonzero(s <= s_star + TOL)
    above = np.flatnonzero(s >= s_star - TOL)
    if len(below) == 0:
        out["status"] = NOT_REACHED            # no run reached this reliability
        return out
    if len(above) == 0:
        out["status"] = NOT_OBSERVED_LOW       # every run was more reliable than this level
        return out
    lo, hi = int(below[-1]), int(above[0])
    if len(hit):                               # as matched.py:82-88: the flag covers the tied points at s*
        lo, hi = int(hit[0]), int(hit[-1])
    seg = p.iloc[lo:hi + 1]
    out["non_monotone"] = ";".join(v for v in ("spare_server_hours", "idle_kwh") if v in values
                                   and (np.diff(seg[v].astype(float).to_numpy()) > TOL).any())
    if len(hit):
        for v in values:
            out[v] = float(p.loc[hit, v].astype(float).mean())
        out["status"] = "exact" if len(hit) == 1 else "exact (tie, mean)"
        return out
    w = (s_star - s[lo]) / (s[hi] - s[lo])
    for v in values:
        a, b = float(p.loc[lo, v]), float(p.loc[hi, v])
        out[v] = a + w * (b - a)
    out["status"] = "interpolated"
    return out


def _check_targets(runs: pd.DataFrame):
    dup = runs.assign(_t=runs["shortage_target"].astype(float).round(9)).duplicated(CURVE_KEYS + ["_t"])
    if dup.any():
        raise ValueError("More than one run per curve and target; stop")


def levels(runs: pd.DataFrame, grids, dataset: str = "azure", like_days=None) -> pd.DataFrame:
    """Values at each level. Azure 99.9% and 100% are kept out of results ("too few minutes to estimate", values
    blank). in_main_result = like test day and allowed level (v0.6 §5.1.2, §6.3)."""
    _check_targets(runs)
    values = ["idle_kwh", "spare_server_hours", "mean_servers_on"] + [f"kg_co2_{g}" for g in grids]
    rows = []
    for key, pts in runs.groupby(CURVE_KEYS, dropna=False):
        k = dict(zip(CURVE_KEYS, key))
        for rel, s_star in LEVELS:
            r = read_at(pts, s_star, values)
            if rel not in ALLOWED_LEVELS[dataset]:
                r = {**{v: None for v in values}, "status": TOO_FEW}
            like = like_days is None or k["test_day"] in like_days
            rows.append({**k, "reliability": rel, "s_star": s_star, **r, "like_day": like,
                         "in_main_result": bool(like and r["status"] in ("exact", "exact (tie, mean)", "interpolated"))})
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
            ok = ("exact", "exact (tie, mean)", "interpolated")
            if g.loc[r1, "status"] not in ok or g.loc[r2, "status"] not in ok:
                bad = [x for x in (g.loc[r1, "status"], g.loc[r2, "status"]) if x not in ok]
                row["status"] = bad[0]
            elif not len(a) or not len(b):
                row["status"] = RUN_MISSING
            elif not (np.isfinite(pd.to_numeric(a["short_minute_pct"].iloc[0], errors="coerce"))
                      and np.isfinite(pd.to_numeric(b["short_minute_pct"].iloc[0], errors="coerce"))):
                row["status"] = NO_SHARE           # the separability test cannot be made (v0.6 §6.2)
            elif abs(float(a["short_minute_pct"].iloc[0]) - float(b["short_minute_pct"].iloc[0])) < gap / 2:
                row["status"] = NOT_SEPARABLE
            else:
                row["status"] = "ok"
            row["like_day"] = bool(g["like_day"].iloc[0]) if "like_day" in g else True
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
                   "like_days": len(like_days), "usable_days": len(days),
                   "statement": STATEMENT, "statement_status": STATEMENT_STATUS}
            # Denominator: all like days; a day without a usable step counts as not holding (v0.6 §6.4; the tested
            # statement is open for confirmation, decisions-waiting #44).
            n = len(like_days)
            if not {prev[0][0], prev[1][0], cur[0][0], cur[1][0]} <= set(ALLOWED_LEVELS[dataset]):
                row["verdict"] = TOO_FEW              # Azure 99.9% and 100% (v0.6 §4, §6.3), as in the step rows
            elif not days:
                row["verdict"] = "inconclusive (no usable day)"
            else:
                more = sum(c.loc[d, value] > p.loc[d, value] + TOL for d in days)
                less = sum(c.loc[d, value] < p.loc[d, value] - TOL for d in days)
                total_c = sum(c.loc[d, value] for d in days)
                total_p = sum(p.loc[d, value] for d in days)
                if total_c > total_p + TOL and more / n >= need - TOL:
                    row["verdict"] = "costs more per point (holds)"
                elif total_c < total_p - TOL and less / n >= need - TOL:
                    row["verdict"] = "costs less per point (holds)"
                else:
                    row["verdict"] = "inconclusive"
                row["share_more"], row["share_less"] = more / n, less / n
            row["value"] = value
            rows.append(row)
    return pd.DataFrame(rows)


def _dirty_weights(ci: np.ndarray, q: float = 0.25, tol: float = 1e-9) -> np.ndarray:
    """Weight of each hour in the dirtiest q share of hours: 1 above the cut-off, 0 below. Level-2 choice (R2 repair
    round 2, coordinator's instruction): hours tied in intensity at the cut-off share the remaining weight equally,
    (q x hours - hours above the cut-off) / tied hours, so the result does not depend on hour order. The weights add
    up to q x hours (6 of 24 hours)."""
    ci = np.asarray(ci, dtype=float)
    k = q * len(ci)
    w = np.zeros(len(ci))
    if k <= 0:
        return w
    cut = np.sort(ci)[::-1][math.ceil(k - 1e-9) - 1]       # intensity of the k-th dirtiest hour
    above = ci > cut + tol
    tied = np.abs(ci - cut) <= tol
    w[above] = 1.0
    w[tied] = (k - above.sum()) / tied.sum()
    return w


def dirtiest_share(runs: pd.DataFrame, hourly: pd.DataFrame, profiles, grid: str, day_types=None, q: float = 0.25,
                   ok_steps=None, like_days=None):
    """Per curve and step: share of the step's extra kg CO2 (runs tuned at the two targets) in the day's dirtiest
    25% of hours on this grid (6 of 24 hours; ties at the cut-off split proportionally, see _dirty_weights).
    ok_steps: a set of (curve key, from, to) whose step is "ok", or a dict of the same keys to the step status.
    Every row is kept, with status ("ok", the step's status if not ok, run missing, or "no extra carbon"),
    like_day, in_main_result (like day and status ok) and share_flag (share outside 0-1)."""
    h = hourly.assign(ci=hour_intensity(hourly, profiles, grid, day_types))
    rows = []
    for key, pts in runs.groupby(CURVE_KEYS, dropna=False):
        k = dict(zip(CURVE_KEYS, key))
        like = like_days is None or k["test_day"] in like_days
        for (r1, _), (r2, _) in zip(LEVELS[:-1], LEVELS[1:]):
            a = pts[np.isclose(pts["shortage_target"].astype(float), LEVEL_TARGET[r1])]
            b = pts[np.isclose(pts["shortage_target"].astype(float), LEVEL_TARGET[r2])]
            row = {**k, "grid": grid, "from": r1, "to": r2, "dirtiest_share": None, "share_flag": "",
                   "status": "ok", "like_day": like}
            if isinstance(ok_steps, dict):
                step_status = ok_steps.get((tuple(key), r1, r2), "no step row")
            elif ok_steps is not None:
                step_status = "ok" if (tuple(key), r1, r2) in ok_steps else "step not ok"
            else:
                step_status = "ok"
            if step_status != "ok":
                row["status"] = step_status
            elif not (len(a) and len(b)):
                row["status"] = RUN_MISSING
            else:
                ha = h[h["run_id"] == a["run_id"].iloc[0]].set_index("hour_start").sort_index()
                hb = h[h["run_id"] == b["run_id"].iloc[0]].set_index("hour_start").sort_index()
                if list(ha.index) != list(hb.index):
                    raise ValueError("Hourly rows of the two runs do not cover the same hours")
                d = (hb["idle_kwh"] - ha["idle_kwh"]).astype(float).to_numpy() / 1000 * hb["ci"].to_numpy()
                dirty = float((d * _dirty_weights(hb["ci"].to_numpy(), q)).sum())
                total = float(d.sum())
                if abs(total) > TOL:
                    row["dirtiest_share"] = dirty / total
                    if not (-TOL <= row["dirtiest_share"] <= 1 + TOL):
                        row["share_flag"] = SHARE_FLAG
                else:
                    row["status"] = "no extra carbon"
            row["in_main_result"] = bool(like and row["status"] == "ok")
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
                d = d[d["in_main_result"]]
                if d.empty:
                    continue
                ax.plot(d["reliability"] * 100, d[col], marker="o", label=str(day))
            ax.set_xlabel("Reliability reached (%)"); ax.set_ylabel(label); ax.legend(fontsize=7)
        fig.suptitle(f"Reliability price curve: {series}, {version}, capacity scale {scale}")
        fig.tight_layout(); fig.savefig(out_dir / f"price_curve_{series}_{version}_c{scale}.png", dpi=150)
        plt.close(fig)


def dirtiest_table(ds: pd.DataFrame) -> pd.DataFrame:
    """What the dirtiest-share figure plots: in_main_result rows only, mean over like test days, one column (bar)
    per version and grid, one row per step (index = the more reliable level)."""
    d = ds[ds["in_main_result"].astype(bool)].dropna(subset=["dirtiest_share"])
    if d.empty:
        return pd.DataFrame()
    return d.groupby(["to", "version", "grid"])["dirtiest_share"].mean().unstack(["version", "grid"])


def figure_dirtiest(ds: pd.DataFrame, out_dir: Path, tag: str):
    t = dirtiest_table(ds)
    if t.empty:
        return
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ax = t.plot(kind="bar", figsize=(7, 4))
    ax.axhline(0.25, linestyle="--", linewidth=1)
    ax.set_xlabel("Step to reliability level")
    ax.set_ylabel("Share of extra carbon in dirtiest 25% of hours\n(mean over like test days)")
    ax.legend([f"{v}, {g}" for v, g in t.columns], fontsize=7)
    plt.tight_layout(); plt.savefig(out_dir / f"dirtiest_share_{tag}.png", dpi=150); plt.close()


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
    ap.add_argument("--trace-day0", default=None, help="BurstGPT: stand-in date of trace day 0 (default: the first "
                    "date in data/processed/<series>_5min.csv, as written by data/prepare_burstgpt.py)")
    ap.add_argument("--single-day-type", default=None, help="BurstGPT when day type is not used (V18): profile to use")
    ap.add_argument("--like-days", default=None, help="comma-separated test days; default: Azure chat folds 1-2, "
                    "BurstGPT all test days; required for Azure coding")
    ap.add_argument("--out", default=str(ROOT / "results/f1"))
    ap.add_argument("--versions", default="lgbm,naive_yday", help="forecasters to analyse; add chronos2 only for "
                    "the shaped runs (D97), since results/runs.csv holds older chronos2 rows without hourly rows")
    ap.add_argument("--no-figures", action="store_true")
    a = ap.parse_args(argv)
    versions = [v.strip() for v in a.versions.split(",") if v.strip()]
    if not versions or set(versions) - {"lgbm", "naive_yday", "chronos2"}:
        raise SystemExit(f"--versions must come from lgbm, naive_yday, chronos2 (D97): {a.versions}")
    grids = a.grids.split(",")
    if a.like_days and len(a.like_days.split(",")) < 2:
        raise SystemExit("Fewer than 2 like test days; stop (protocol v0.6 §8)")
    if a.dataset == "azure" and not a.like_days and a.series not in LIKE_FOLDS:
        raise SystemExit(f"Protocol v0.6 §5.1.2 names no like folds for {a.series}; give --like-days")
    runs = pd.read_csv(a.runs)
    runs = runs[(runs["series"] == a.series) & np.isclose(runs["capacity_scale"].astype(float), a.scale)
                & runs["version"].isin(versions)]
    # v0.6 design only (§3, §5.1.5): level targets, 10-minute lead, weighted demand. Other rows (e.g. D77's targets)
    # are dropped, never used as interpolation points; only their count is reported.
    t = pd.to_numeric(runs["shortage_target"], errors="coerce").to_numpy(dtype=float)
    is_level = np.isclose(t[:, None], np.array(list(LEVEL_TARGET.values()))[None, :], rtol=0, atol=1e-9).any(axis=1)
    lead_ok = (pd.to_numeric(runs["lead_min"], errors="coerce") == LEAD_MIN).to_numpy()
    dm_ok = (runs["demand_measure"].astype(str) == DEMAND_MEASURE).to_numpy()
    keep = is_level & lead_ok & dm_ok
    print(f"excluded {int((~keep).sum())} of {len(runs)} runs.csv rows for {a.series} at scale {a.scale}: "
          f"{int((~is_level).sum())} with a shortage_target that is not a level target, "
          f"{int((~lead_ok).sum())} with lead_min not {LEAD_MIN}, "
          f"{int((~dm_ok).sum())} with demand_measure not {DEMAND_MEASURE} (a row can fail more than one)")
    runs = runs[keep].copy()
    runs["test_day"] = runs["test_day"].astype(str)
    hourly = pd.read_csv(a.hourly)
    hourly = hourly[hourly["run_id"].isin(runs["run_id"])]
    profiles = pd.read_csv(a.profiles)
    day_types = a.single_day_type
    if a.day_types:
        dt = pd.read_csv(a.day_types)
        day_types = dict(zip(dt["trace_day"].astype(int), dt["day_type"]))
    if a.like_days:
        like = a.like_days.split(",")
    elif a.dataset == "burstgpt":
        like = sorted(runs["test_day"].unique())    # all test days count (v0.6 §6.4 "75% of test days"; D92)
    else:
        like = sorted(runs[runs["fold"].isin(LIKE_FOLDS[a.series])]["test_day"].unique())
    if len(like) < 2:
        raise SystemExit(f"Fewer than 2 like test days ({len(like)}); stop (protocol v0.6 §8)")
    day0 = a.trace_day0
    if a.dataset == "burstgpt" and day0 is None:
        first = pd.read_csv(ROOT / f"data/processed/{a.series}_5min.csv", nrows=1)["interval_start_utc"].iloc[0]
        day0 = str(first)[:10]
    runs = run_carbon(runs, hourly, profiles, grids, day_types, trace_day0=day0)
    lv = levels(runs, grids, a.dataset, like)
    st = steps(lv, runs, grids)
    step_status = {(tuple(r[k] for k in CURVE_KEYS), r["from"], r["to"]): r["status"] for _, r in st.iterrows()}
    rb = pd.concat([robustness(st, a.dataset, like, v) for v in
                    ["d_idle_kwh_per_point"] + [f"d_kg_co2_{g}_per_point" for g in grids]])
    ds = pd.concat([dirtiest_share(runs, hourly, profiles, g, day_types, ok_steps=step_status, like_days=like)
                    for g in grids])
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    tag = f"{a.dataset}_{a.series}_c{a.scale}"
    for name, df in (("levels", lv), ("steps", st), ("robustness", rb), ("dirtiest_share", ds),
                     ("levels_2.7kW", with_range(lv)), ("steps_2.7kW", with_range(st))):
        df.to_csv(out / f"{name}_{tag}.csv", index=False)
    if not a.no_figures:
        figures(lv, grids, out)
        figure_dirtiest(ds, out, tag)
    print(f"wrote {len(lv)} level rows, {len(st)} step rows, {len(rb)} robustness rows, {len(ds)} dirtiest-hour rows")


if __name__ == "__main__":
    main()
