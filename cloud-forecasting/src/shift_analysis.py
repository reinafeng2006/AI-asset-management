"""What this file is for: the analysis of the demand-shift exploration (D111): for each scenario, the idle electricity
and idle carbon at each reliability level and per point (read with the main study's own interpolation, f1_analysis
levels and steps), the change against the no-shift baseline on each like day, the serving carbon of the moved work
per kW of busy-server power, and a parameter table for the price schedule. New (11 Dec 2026), written before any
shift result was viewed. Prints row counts only.

Like days as in the main study: Azure chat folds 1-2; BurstGPT test days 2001-02-04, -08, -13, -16 (D98).
Carbon of a shifted scenario is computed only on its own grid (its hours are chosen from that grid); the baseline on
both grids.

    python -m src.shift_analysis
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import f1_analysis as fa
from . import hourly, simulator

DIR = simulator.ROOT / "results/exploration/shift_v2"      # D113
SETS = {
    "chat": {"tag": "chat_c0.1", "dataset": "azure", "like": ["2024-05-15", "2024-05-16"], "day_types": None},
    "burstgpt_conv": {"tag": "burstgpt_conv_c4.561e-05", "dataset": "burstgpt",
                      "like": ["2001-02-04", "2001-02-08", "2001-02-13", "2001-02-16"],
                      "day_types": "data/burstgpt/conversation/day_types.csv"},
}
OK = ("exact", "exact (tie, mean)", "interpolated")


def summarise(g):
    """Summary of one scenario-grid-level group over like days. Changes, percentages and baseline means all use
    only the days where both the scenario and the baseline are ok, so every number covers the same days."""
    okg = g[g["status"] == "ok"]
    v = okg["d_kg_co2"].astype(float)
    e = okg["d_idle_kwh"].astype(float)
    n = len(okg)
    return pd.Series({"days": n, "days_total": len(g),
                      "mean_idle_kwh_base": okg["idle_kwh_base"].astype(float).mean() if n else None,
                      "mean_d_idle_kwh": e.mean() if n else None,
                      "pct_d_idle_kwh": 100 * e.sum() / okg["idle_kwh_base"].astype(float).sum() if n else None,
                      "mean_kg_co2_base": okg["kg_co2_base"].astype(float).mean() if n else None,
                      "mean_d_kg_co2": v.mean() if n else None,
                      "pct_d_kg_co2": 100 * v.sum() / okg["kg_co2_base"].astype(float).sum() if n else None,
                      "same_sign_all_days": bool(n == len(g) and (np.all(v < 0) or np.all(v > 0)))})


def analyse(series, cfg, profiles):
    runs = pd.read_csv(DIR / f"runs_{cfg['tag']}.csv")
    hrs = pd.read_csv(DIR / f"hourly_{cfg['tag']}.csv")
    runs["test_day"] = runs["test_day"].astype(str)
    day_types = None
    if cfg["day_types"]:
        dt = pd.read_csv(simulator.ROOT / cfg["day_types"])
        day_types = dict(zip(dt["trace_day"].astype(int), dt["day_type"]))
    day0 = hourly.trace_day0(series).strftime("%Y-%m-%d") if hourly.clock_of(series) == "trace" else None
    lv_all, st_all = [], []
    for sid, r in runs.groupby("scenario"):
        grids = ["ERCOT", "PJM"] if sid == "base" else [r["grid"].iloc[0]]
        h = hrs[hrs["run_id"].isin(r["run_id"])]
        rc = fa.run_carbon(r.drop(columns=["mean_servers_on"]), h, profiles, grids, day_types, trace_day0=day0)
        lv = fa.levels(rc, grids, cfg["dataset"], cfg["like"])
        st = fa.steps(lv, rc, grids)
        for g in grids:
            sub_lv = lv.assign(scenario=sid, grid=g, kg_co2=lv[f"kg_co2_{g}"])
            sub_st = st.assign(scenario=sid, grid=g, d_kg_co2_per_point=st[f"d_kg_co2_{g}_per_point"])
            lv_all.append(sub_lv.drop(columns=[c for c in sub_lv if c.startswith("kg_co2_")]))
            st_all.append(sub_st.drop(columns=[c for c in sub_st if c.startswith("d_kg_co2_") and c != "d_kg_co2_per_point"]))
    lv = pd.concat(lv_all, ignore_index=True)
    st = pd.concat(st_all, ignore_index=True)
    meta = runs.drop_duplicates("scenario").set_index("scenario")[["policy", "share", "max_wait"]]
    lv = lv.join(meta, on="scenario")
    st = st.join(meta, on="scenario")
    lv = lv[lv["like_day"]]
    st = st[st["like_day"]]

    # change against the baseline, same day, grid and level
    base = lv[lv["scenario"] == "base"].set_index(["test_day", "grid", "reliability"])
    cmp_rows = []
    for _, x in lv[lv["scenario"] != "base"].iterrows():
        k = (x["test_day"], x["grid"], x["reliability"])
        b = base.loc[k]
        both = x["status"] in OK and b["status"] in OK
        cmp_rows.append({"series": series, "scenario": x["scenario"], "policy": x["policy"], "share": x["share"],
                         "max_wait": x["max_wait"], "grid": x["grid"], "test_day": x["test_day"],
                         "reliability": x["reliability"], "status": "ok" if both else f"{x['status']} / {b['status']}",
                         "idle_kwh": x["idle_kwh"], "idle_kwh_base": b["idle_kwh"],
                         "d_idle_kwh": x["idle_kwh"] - b["idle_kwh"] if both else None,
                         "kg_co2": x["kg_co2"], "kg_co2_base": b["kg_co2"],
                         "d_kg_co2": x["kg_co2"] - b["kg_co2"] if both else None,
                         "mean_servers_on": x["mean_servers_on"], "mean_servers_on_base": b["mean_servers_on"]})
    cmp = pd.DataFrame(cmp_rows)

    # summary over like days: mean change and whether every like day has the same sign
    keys = ["series", "scenario", "policy", "share", "max_wait", "grid", "reliability"]
    summary = cmp.groupby(keys).apply(summarise, include_groups=False).reset_index()

    # serving carbon of the moved work (per kW of busy power) and price-schedule parameters, per scenario and day
    per_day = runs[runs["scenario"] != "base"].groupby(["scenario", "test_day"]).agg(
        policy=("policy", "first"), share=("share", "first"), max_wait=("max_wait", "first"),
        grid=("grid", "first"), charged_hours=("charged_hours", "first"), dest_hours=("dest_hours", "first"),
        unmoved_charged_hours=("unmoved_charged_hours", "first"), total_tokens=("total_tokens", "first"),
        moved_tokens=("moved_tokens", "first"), moved_share_of_day=("moved_share_of_day", "first"),
        mean_wait_h=("mean_wait_h", "first"), max_wait_h=("max_wait_h", "first"),
        moved_server_hours=("moved_server_hours", "first"),
        serving_kg_per_kw_ERCOT=("serving_kg_per_kw_ERCOT", "first"),
        serving_kg_per_kw_PJM=("serving_kg_per_kw_PJM", "first")).reset_index()
    for col in ("moved_tokens", "serving_kg_per_kw_ERCOT", "serving_kg_per_kw_PJM"):   # same at every target
        spread = runs[runs["scenario"] != "base"].groupby(["scenario", "test_day"])[col].agg(lambda s: s.max() - s.min())
        if (spread.abs() > 1e-6 * (1 + runs[col].abs().max())).any():
            raise SystemExit(f"{col} differs between targets of one scenario-day; stop")
    per_day["serving_kg_per_kw_own_grid"] = np.where(per_day["grid"] == "ERCOT", per_day["serving_kg_per_kw_ERCOT"],
                                                     per_day["serving_kg_per_kw_PJM"])
    per_day.insert(0, "series", series)
    per_day = per_day[per_day["test_day"].isin(cfg["like"])]
    st = st.assign(series=series)
    return cmp, summary, per_day, st


def main(argv=None):
    profiles = pd.read_csv(simulator.ROOT / "data/carbon/profiles.csv")
    out = {"compare": [], "summary": [], "params": [], "steps": []}
    for series, cfg in SETS.items():
        c, s, p, st = analyse(series, cfg, profiles)
        out["compare"].append(c); out["summary"].append(s); out["params"].append(p); out["steps"].append(st)
    for name, frames in out.items():
        df = pd.concat(frames, ignore_index=True)
        df.to_csv(DIR / f"analysis_{name}.csv", index=False)
        print(f"analysis_{name}.csv: {len(df)} rows")


if __name__ == "__main__":
    main()
