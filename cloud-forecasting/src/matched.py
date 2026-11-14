"""What this file is for: the matched comparison of D72: each version's energy figures read at the same
achieved test-day reliability s* (1% main, 0.5% secondary) by linear interpolation along its shortage-target
points, so versions are not compared at different reliability; net saving at s* uses one fixed copy-yesterday
baseline for every version (D74, D75) (interfaces.md §8, "Matched comparison"). Owner: Reina.
New (13 Nov, relay leg 12; R109): first version, written before any matched result exists and tested on made-up
data only. Rules (D72 item 2-3): points are sorted by achieved short_minute_pct; values at s* are interpolated
between the two bracketing points; a version whose points do not bracket s* is "not comparable at s*" (never
extrapolated); a bracket in which spare server-hours or idle kWh rise with achieved shortage is flagged. Gross at
ai_efficiency_scale 1 is the main basis, net and scales 2 and 10 are checks (D66).
New (14 Nov, relay leg 13; D74/D75; R114): net saving at s* = B - idle_v(s*) - X_v. B = copy-yesterday's idle kWh
at its own 1% target (BASELINE_TARGET), same series, fold, test day, lead, capacity scale and demand measure: one
B for every version and both s*. idle_v(s*) = the version's interpolated idle kWh. X_v = the version's extra model
energy over copy-yesterday's, extra_model_kwh from src/headroom.py for that basis and scale (same code, not
duplicated); 0 for copy-yesterday itself. Net saving is no longer interpolated from headroom.py's per-target
saving, whose baseline changes with the target; headroom.py keeps that per-target view for the fixed-target
results. B missing, or X pending or missing: net saving empty. R116: a point with no achieved share is left out
of the bracket search and of n_points.

Run from cloud-forecasting/:  python -m src.matched   (reads results/runs.csv and results/energy/*.csv,
writes results/matched.csv; prints only the row count)
"""
from __future__ import annotations
import argparse
import math
import os

import numpy as np
import pandas as pd

from src import headroom as H

S_STARS = ((0.01, "main"), (0.005, "secondary"))      # D72 item 3
MAIN_BASIS = ("gross", 1)                            # D66: gross energy at ai_efficiency_scale 1
# One curve = one version on one test day with everything else fixed; its points differ only in shortage_target.
CURVE_KEYS = ["series", "version", "fold", "test_day", "lead_min", "capacity_scale", "demand_measure"]
VALUES = ("spare_server_hours", "idle_kwh", "net_saved_kwh")
CHECKED = ("spare_server_hours", "idle_kwh")          # must not rise with achieved shortage (D72 item 3)
NOT_COMPARABLE = "not comparable at s*"
# D75: the one fixed baseline is copy-yesterday's idle kWh at its own 1% target. It may be changed only before any
# matched value is viewed; after that a change is a post-hoc sensitivity check with its own decision (D75, D72/D70).
BASELINE_TARGET = 0.01
BASE_KEYS = ["series", "fold", "test_day", "lead_min", "capacity_scale", "demand_measure"]   # curve keys but version
TOL = 1e-12
OUT_COLUMNS = CURVE_KEYS + [
    "energy_basis", "ai_efficiency_scale", "main_basis", "s_star", "s_star_role", "status", "n_points",
    "lower_short_minute_pct", "lower_shortage_target", "upper_short_minute_pct", "upper_shortage_target",
    "spare_server_hours", "idle_kwh", "net_saved_kwh", "non_monotone", "energy_method", "params_status"]


def _num(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return math.nan
    return x


def interpolate(points: pd.DataFrame, s_star: float) -> dict:
    """Values at achieved share s_star from one curve's points.

    points: columns short_minute_pct, shortage_target and VALUES. Sorted by (short_minute_pct, shortage_target),
    so ties in achieved share are ordered by target and the result does not depend on row order. Lower bracket =
    last point with share <= s*, upper = first point with share >= s*: among tied points these are the ones
    tuned nearest to s*. Exact hit (share == s*): its values are used as they are; several points exactly at s*
    are averaged and flagged "tie_at_s_star". No bracket on either side: status "not comparable at s*", values
    empty. non_monotone lists the CHECKED values that rise anywhere from the lower to the upper bracket point."""
    p = points.assign(short_minute_pct=points["short_minute_pct"].astype(float),
                      shortage_target=points["shortage_target"].astype(float))
    p = p[p["short_minute_pct"].notna()]          # R116: no achieved share, not a point (nor in n_points)
    p = p.sort_values(["short_minute_pct", "shortage_target"], kind="mergesort").reset_index(drop=True)
    s = p["short_minute_pct"].to_numpy()
    out = {"n_points": len(p), "lower_short_minute_pct": None, "lower_shortage_target": None,
           "upper_short_minute_pct": None, "upper_shortage_target": None, "non_monotone": ""}
    out.update({v: None for v in VALUES})
    hit = np.flatnonzero(np.abs(s - s_star) <= TOL)
    below = np.flatnonzero(s <= s_star + TOL)
    above = np.flatnonzero(s >= s_star - TOL)
    if len(below) == 0 or len(above) == 0:
        out["status"] = NOT_COMPARABLE
        return out
    lo, hi = int(below[-1]), int(above[0])
    if len(hit):
        lo, hi = int(hit[0]), int(hit[-1])
    for side, i in (("lower", lo), ("upper", hi)):
        out[f"{side}_short_minute_pct"] = float(s[i])
        out[f"{side}_shortage_target"] = float(p.loc[i, "shortage_target"])
    seg = p.iloc[min(lo, hi):max(lo, hi) + 1]
    flags = [v for v in CHECKED if (np.diff(seg[v].astype(float).to_numpy()) > TOL).any()]
    if len(hit):
        for v in VALUES:
            out[v] = _num(p.loc[hit, v].astype(float).mean())
        out["status"] = "exact" if len(hit) == 1 else "exact (tie_at_s_star, mean)"
    else:
        w = (s_star - s[lo]) / (s[hi] - s[lo])
        for v in VALUES:
            a, b = _num(p.loc[lo, v]), _num(p.loc[hi, v])
            out[v] = a + w * (b - a)
        out["status"] = "interpolated"
    out["non_monotone"] = ";".join(flags)
    for v in VALUES:
        if out[v] is not None and math.isnan(out[v]):
            out[v] = None
    return out


def baseline_idle(runs: pd.DataFrame, curve_key: dict):
    """B (D74, D75): copy-yesterday's idle_kwh at BASELINE_TARGET with the curve's BASE_KEYS; None if there is no
    such row or its value is empty. Several rows with different values raise."""
    b = runs[(runs["version"] == H.BASELINE)
             & np.isclose(runs["shortage_target"].astype(float), BASELINE_TARGET, rtol=0, atol=TOL)]
    for k in BASE_KEYS:
        b = b[b[k] == curve_key[k]]
    vals = {float(v) for v in b["idle_kwh"].astype(float) if not math.isnan(v)}
    if len(vals) > 1:
        raise ValueError(f"{len(vals)} different copy-yesterday idle_kwh at target {BASELINE_TARGET} for {curve_key}")
    return vals.pop() if vals else None


def extra_energy(h: pd.DataFrame, curve_key: dict):
    """X_v: the version's extra_model_kwh = (e_v - e_b)/k from headroom.compute (D56; protocol §5 item 4), for the
    basis and scale already selected in h. It does not depend on shortage_target, so differing values across the
    version's targets raise. None if there is no row or any is pending. Copy-yesterday itself: 0 (its extra over
    itself). Reading D74's "the version's own model energy" as this extra energy is pending Reina's confirmation
    (decisions-waiting #32)."""
    if curve_key["version"] == H.BASELINE:
        return 0.0
    if not len(h) or "extra_model_kwh" not in h.columns:
        return None
    sel = h[h["version"] == curve_key["version"]]
    for k in [k for k in H.KEYS if k != "shortage_target"]:
        sel = sel[sel[k] == curve_key[k]]
    x = sel["extra_model_kwh"].astype(float)
    if sel.empty or x.isna().any():
        return None
    if x.max() - x.min() > 1e-9:
        raise ValueError(f"extra_model_kwh differs across shortage targets for {curve_key}")
    return float(x.iloc[0])


def compute(runs: pd.DataFrame, headroom: pd.DataFrame, s_stars=S_STARS) -> pd.DataFrame:
    """One output row per curve × energy basis × efficiency scale × s*.

    runs: runs.csv rows; headroom: output of headroom.compute (gross and net). Spare server-hours and idle kWh are
    interpolated from runs.csv and do not depend on the basis. Net saving at s* = B - idle_kwh(s*) - X (D74, D75):
    B from baseline_idle (one value per curve keys, the same for every version and s*), X from extra_energy for the
    basis and scale. Empty if not comparable at s*, B is missing, or X is pending or missing. energy_method is over
    the version's headroom rows, as before (empty for copy-yesterday, which has none)."""
    bases = sorted({(b, int(k)) for b, k in zip(headroom["energy_basis"], headroom["ai_efficiency_scale"])}) \
        if len(headroom) else []
    if MAIN_BASIS not in bases:
        bases = [MAIN_BASIS] + bases
    bases.sort(key=lambda bk: (bk != MAIN_BASIS, bk))
    hkeys = H.KEYS + ["version"]
    rows = []
    for key, curve in runs.groupby(CURVE_KEYS, sort=True, dropna=False):
        base_vals = dict(zip(CURVE_KEYS, key))
        b_idle = baseline_idle(runs, base_vals)
        for basis, scale in bases:
            h = headroom[(headroom["energy_basis"] == basis) & (headroom["ai_efficiency_scale"] == scale)] \
                if len(headroom) else headroom
            pts = curve.drop(columns=[c for c in ("net_saved_kwh", "energy_method") if c in curve.columns])
            if len(h):
                pts = pts.merge(h[hkeys + ["energy_method"]], on=hkeys, how="left", validate="many_to_one")
            else:
                pts = pts.assign(energy_method=None)
            pts = pts.assign(net_saved_kwh=math.nan)      # net saving is not interpolated (D74); set below
            methods = set(pts["energy_method"].dropna())
            method = ("pending" if "pending" in methods else
                      next(iter(methods)) if len(methods) == 1 else "mixed" if methods else None)
            status = max(pts["params_status"], key=lambda s: {"verified": 0, "estimate": 1,
                                                               "placeholder": 2}.get(s, 3)) \
                if "params_status" in pts.columns else None
            x = extra_energy(h, base_vals)
            for s_star, role in s_stars:
                r = interpolate(pts, s_star)
                if r["idle_kwh"] is not None and b_idle is not None and x is not None:
                    r["net_saved_kwh"] = b_idle - r["idle_kwh"] - x
                rows.append({**base_vals, "energy_basis": basis, "ai_efficiency_scale": scale,
                             "main_basis": (basis, scale) == MAIN_BASIS, "s_star": s_star, "s_star_role": role,
                             **r, "energy_method": method, "params_status": status})
    return pd.DataFrame(rows, columns=OUT_COLUMNS)


def main(argv=None):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description="D72 matched comparison at equal achieved reliability.")
    ap.add_argument("--runs", default=os.path.join(root, "results", "runs.csv"))
    ap.add_argument("--energy", default=os.path.join(root, "results", "energy"))
    ap.add_argument("--out", default=os.path.join(root, "results", "matched.csv"))
    ap.add_argument("--main-only", action="store_true", help="only gross energy at ai_efficiency_scale 1 (D66)")
    a = ap.parse_args(argv)
    runs = pd.read_csv(a.runs)
    energy = H.load_energy(a.energy)
    head = pd.concat([H.compute(runs, energy, net=False), H.compute(runs, energy, net=True, scales=(1,))],
                     ignore_index=True)
    out = compute(runs, head)
    if a.main_only:
        out = out[out["main_basis"]]
    out.to_csv(a.out, index=False)
    print(f"Wrote {len(out)} rows to {a.out}")   # row count only: no values are printed (D72 viewing rule)


if __name__ == "__main__":
    main()
