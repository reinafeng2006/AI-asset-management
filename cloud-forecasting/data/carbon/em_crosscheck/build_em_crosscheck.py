"""What this file is for: sprint task S3, the Electricity Maps cross-check of the S2 carbon profiles (protocol v0.6 §5.4).
Builds May 2024 typical-day profiles from Electricity Maps hourly 2024 data (direct emissions) with exactly the S2 rules
(UTC hour start -> grid local time; weekday 22 days, non-weekday 8 weekend days + Memorial Day) and compares them with
data/carbon/profiles.csv and exact_hours.csv. Grid input data only. The Electricity Maps files are academic-licence
data and are NOT committed (no redistribution); only aggregate comparison tables are written, citing Electricity Maps.

Usage: python build_em_crosscheck.py PJM.csv ERCOT.csv
"""
import hashlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
CARBON = HERE.parent
EXPECTED = {"US-MIDA-PJM": "79b932595ccc6afc", "US-TEX-ERCO": "096aa395d57fdc45"}   # sha256 prefixes of the snapshots
ZONES = {"US-MIDA-PJM": ("PJM", -4), "US-TEX-ERCO": ("ERCOT", -5)}
HOLIDAYS = {pd.Timestamp("2024-05-27").date()}


def load(path):
    sha = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    d = pd.read_csv(path)
    zone = d["Zone id"].iloc[0]
    if not sha.startswith(EXPECTED[zone]):
        sys.exit(f"STOP: {zone} file sha256 {sha[:16]} != expected {EXPECTED[zone]}")
    grid, off = ZONES[zone]
    d["hour_start_utc"] = pd.to_datetime(d["Datetime (UTC)"])          # Electricity Maps: period start, UTC
    d["kg_per_mwh"] = pd.to_numeric(d["Carbon intensity gCO₂eq/kWh (direct)"], errors="coerce")  # g/kWh = kg/MWh
    d["estimated"] = d["Data estimated"].astype(str).str.lower().eq("true")
    d["grid"] = grid
    d["local"] = d["hour_start_utc"] + pd.Timedelta(hours=off)
    d["local_hour"] = d["local"].dt.hour
    d["day_type"] = d["local"].map(lambda t: "nonweekday" if t.weekday() >= 5 or t.date() in HOLIDAYS else "weekday")
    return d, sha


def main(paths):
    frames, shas = [], {}
    for p in paths:
        d, sha = load(p)
        frames.append(d)
        shas[d["Zone id"].iloc[0]] = sha
    em = pd.concat(frames)
    may = em[(em.local >= "2024-05-01") & (em.local < "2024-06-01")]
    for g in ["ERCOT", "PJM"]:
        s = may[may.grid == g]
        if len(s) != 744 or s.kg_per_mwh.isna().any():
            sys.exit(f"STOP: {g} May has {len(s)} hours or blanks")
    days = may.groupby(["grid", "day_type"]).local.apply(lambda x: x.dt.date.nunique()).to_dict()
    em_prof = may.groupby(["grid", "day_type", "local_hour"]).kg_per_mwh.mean().rename("em_kg_per_mwh").reset_index()

    eia = pd.read_csv(CARBON / "profiles.csv").rename(columns={"kg_per_mwh": "eia_kg_per_mwh"})
    cmp_ = eia.merge(em_prof, on=["grid", "day_type", "local_hour"], validate="one_to_one")
    cmp_["diff_em_minus_eia"] = cmp_.em_kg_per_mwh - cmp_.eia_kg_per_mwh
    cmp_["pct_diff"] = 100 * cmp_.diff_em_minus_eia / cmp_.eia_kg_per_mwh

    # exact 10-19 May hours, and a lag check of the hour convention (EIA S2 is already hour-start)
    ex_eia = pd.read_csv(CARBON / "exact_hours.csv")
    ex_eia["hour_start_utc"] = pd.to_datetime(ex_eia.hour_start_utc).dt.tz_localize(None)
    summary = []
    for g in ["ERCOT", "PJM"]:
        e = em[em.grid == g].set_index("hour_start_utc").kg_per_mwh
        x = ex_eia[ex_eia.grid == g].set_index("hour_start_utc").kg_per_mwh
        lags = {k: np.corrcoef(x.values, e.shift(-k).reindex(x.index).values)[0, 1] for k in range(-2, 3)}
        best = max(lags, key=lags.get)
        ee = e.reindex(x.index)
        c = cmp_[cmp_.grid == g]
        top = lambda df, col, dt: set(df[df.day_type == dt].nlargest(6, col).local_hour)
        overlap = {dt: len(top(c, "eia_kg_per_mwh", dt) & top(c, "em_kg_per_mwh", dt)) for dt in ["weekday", "nonweekday"]}
        summary.append({
            "grid": g,
            "profile_mean_eia": round(c.eia_kg_per_mwh.mean(), 1),          # mean of the 48 profile values
            "profile_mean_em_direct": round(c.em_kg_per_mwh.mean(), 1),     # same, Electricity Maps
            "profile_mean_pct_diff": round(c.pct_diff.mean(), 1),
            "profile_max_abs_pct_diff": round(c.pct_diff.abs().max(), 1),
            "profile_corr_weekday": round(c[c.day_type == "weekday"][["eia_kg_per_mwh", "em_kg_per_mwh"]].corr().iloc[0, 1], 3),
            "profile_corr_nonweekday": round(c[c.day_type == "nonweekday"][["eia_kg_per_mwh", "em_kg_per_mwh"]].corr().iloc[0, 1], 3),
            "dirtiest6_overlap_weekday_of6": overlap["weekday"],
            "dirtiest6_overlap_nonweekday_of6": overlap["nonweekday"],
            "exact_hours_corr": round(lags[0], 3),
            "exact_hours_mean_pct_diff": round(100 * ((ee - x) / x).mean(), 1),
            "lag_with_best_corr_h": best,
            **{f"exact_hours_corr_lag{k:+d}h": round(v, 3) for k, v in lags.items()},
            "em_may_hours_estimated": int(may[may.grid == g].estimated.sum()),
            "em_days_weekday": days[(g, "weekday")], "em_days_nonweekday": days[(g, "nonweekday")],
        })
    cmp_.round(3).to_csv(HERE / "profile_comparison.csv", index=False)
    pd.DataFrame(summary).to_csv(HERE / "summary.csv", index=False)
    print(pd.DataFrame(summary).T.to_string())
    print({k: v[:16] for k, v in shas.items()})


if __name__ == "__main__":
    main(sys.argv[1:])
