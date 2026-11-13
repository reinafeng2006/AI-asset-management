"""What this file is for: the matched comparison of D72: each version's energy figures read at the same
achieved test-day reliability s* (1% main, 0.5% secondary) by linear interpolation along its shortage-target
points, so versions are not compared at different reliability (interfaces.md §8, "Matched comparison"). Owner: Reina.
New (13 Nov, relay leg 12; R109): first version, written before any matched result exists and tested on made-up
data only. Rules (D72 item 2-3): points are sorted by achieved short_minute_pct; values at s* are interpolated
between the two bracketing points; a version whose points do not bracket s* is "not comparable at s*" (never
extrapolated); a bracket in which spare server-hours or idle kWh rise with achieved shortage is flagged. Net
saving comes from src/headroom.py (same code, not duplicated); gross at ai_efficiency_scale 1 is the main basis,
net and scales 2 and 10 are checks (D66).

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


def compute(runs: pd.DataFrame, headroom: pd.DataFrame, s_stars=S_STARS) -> pd.DataFrame:
    """One output row per curve × energy basis × efficiency scale × s*.

    runs: runs.csv rows; headroom: output of headroom.compute (gross and net). Net saving per point is the
    headroom row with the same keys, version, shortage_target, basis and scale; spare server-hours and idle kWh
    come from runs.csv and do not depend on the basis. Versions without headroom rows (copy-yesterday itself)
    get an empty net saving."""
    bases = sorted({(b, int(k)) for b, k in zip(headroom["energy_basis"], headroom["ai_efficiency_scale"])}) \
        if len(headroom) else []
    if MAIN_BASIS not in bases:
        bases = [MAIN_BASIS] + bases
    bases.sort(key=lambda bk: (bk != MAIN_BASIS, bk))
    hkeys = H.KEYS + ["version"]
    rows = []
    for key, curve in runs.groupby(CURVE_KEYS, sort=True, dropna=False):
        base_vals = dict(zip(CURVE_KEYS, key))
        for basis, scale in bases:
            h = headroom[(headroom["energy_basis"] == basis) & (headroom["ai_efficiency_scale"] == scale)] \
                if len(headroom) else headroom
            pts = curve.drop(columns=[c for c in ("net_saved_kwh", "energy_method") if c in curve.columns])
            if len(h):
                pts = pts.merge(h[hkeys + ["net_saved_kwh", "energy_method"]], on=hkeys, how="left",
                                validate="many_to_one")
            else:
                pts = pts.assign(net_saved_kwh=None, energy_method=None)
            methods = set(pts["energy_method"].dropna())
            method = ("pending" if "pending" in methods else
                      next(iter(methods)) if len(methods) == 1 else "mixed" if methods else None)
            status = max(pts["params_status"], key=lambda s: {"verified": 0, "estimate": 1,
                                                               "placeholder": 2}.get(s, 3)) \
                if "params_status" in pts.columns else None
            for s_star, role in s_stars:
                r = interpolate(pts, s_star)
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
