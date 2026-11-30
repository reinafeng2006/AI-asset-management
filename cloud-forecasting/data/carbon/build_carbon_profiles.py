"""What this file is for: builds the F1 fallback grid-carbon inputs (protocol v0.6 §5.4, D91) from the
EIA-930 bulk file EIA930_BALANCE_2024_Jan_Jun.csv x EIA 2023 national CO2 factors (FAQ 74): typical-day
profiles for May 2024 (weekday 22 days; non-weekday 8 weekend days + Memorial Day) and the exact UTC hours
10-19 May 2024, for ERCOT (ERCO) and PJM, plus the eGRID2022 sanity check (stop rule). Also writes
profiles.csv and exact_hours.csv in the input format of src/f1_analysis.py (same values, fewer columns). Grid input data only;
it reads no simulation result. Follow-ups from the S2 verification (30 Nov evening, David's AI, sprint list handed over;
outputs unchanged): for every hour used, the UTC→local offset is checked against EIA's own local-time column and an
hour with every fuel cell empty stops the build (it would otherwise read as zero generation); the eGRID sanity stop
now runs before any file is written.

Usage: python build_carbon_profiles.py /path/to/EIA930_BALANCE_2024_Jan_Jun.csv
"""
import hashlib
import sys
from pathlib import Path

import pandas as pd

EXPECTED_SHA256 = "26768c495c3ba987e29d79df2e40d4e741f9dbcff086f53c12ff774465756a10"
OUT = Path(__file__).resolve().parent

# EIA 2023 national factors, kg CO2/MWh, as written in protocol v0.6 §5.4 (EIA FAQ 74, lb/kWh x 453.59)
FACTORS = {"Coal": 1048, "Natural Gas": 435, "All Petroleum Products": 1116,
           "Other Fuel Sources": 367, "Unknown Fuel Sources": 367,
           "Nuclear": 0, "Hydropower and Pumped Storage": 0, "Solar": 0, "Wind": 0}
GRIDS = {"ERCO": ("ERCOT", -5), "PJM": ("PJM", -4)}   # local offset in May 2024 (CDT, EDT); no DST change in May
HOLIDAYS = {pd.Timestamp("2024-05-27").date()}        # Memorial Day -> non-weekday
EGRID = {"ERCOT": (349.8, 349.8), "PJM": (298.2, 453.6)}  # eGRID2022 kg/MWh (ERCT; RFCE..RFCW)


def main(path):
    sha = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    if sha != EXPECTED_SHA256:
        sys.exit(f"STOP: input sha256 {sha} != expected {EXPECTED_SHA256}")
    d = pd.read_csv(path, thousands=",", low_memory=False)
    d = d[d["Balancing Authority"].isin(GRIDS)].copy()
    d["hour_end_utc"] = pd.to_datetime(d["UTC Time at End of Hour"], format="%m/%d/%Y %I:%M:%S %p")
    d["hour_start_utc"] = d["hour_end_utc"] - pd.Timedelta(hours=1)    # hour-ending H -> hour starting H-1
    raw = pd.DataFrame({fuel: pd.to_numeric(d[f"Net Generation (MW) from {fuel} (Adjusted)"], errors="coerce")
                        for fuel in FACTORS}, index=d.index)
    gen = raw.fillna(0.0)
    if (gen < 0).any().any():
        sys.exit("STOP: negative fuel generation found; rule not defined")
    d["gen_mwh"] = gen.sum(axis=1)
    d["co2_kg"] = sum(gen[f] * k for f, k in FACTORS.items())
    d["intensity_kg_per_mwh"] = d["co2_kg"] / d["gen_mwh"]
    d["grid"] = d["Balancing Authority"].map(lambda b: GRIDS[b][0])
    d["utc_offset_h"] = d["Balancing Authority"].map(lambda b: GRIDS[b][1])
    d["hour_start_local"] = d["hour_start_utc"] + pd.to_timedelta(d["utc_offset_h"], unit="h")
    d["local_date"] = d["hour_start_local"].dt.date
    d["local_hour"] = d["hour_start_local"].dt.hour
    d["day_type"] = d["hour_start_local"].map(
        lambda t: "non_weekday" if t.weekday() >= 5 or t.date() in HOLIDAYS else "weekday")
    used = ((d.hour_start_local >= "2024-05-01") & (d.hour_start_local < "2024-06-01")) | \
           ((d.hour_start_utc >= "2024-05-10") & (d.hour_start_utc < "2024-05-20"))
    empty = raw[used].isna().all(axis=1)
    if empty.any():                                               # S2 follow-up 4
        sys.exit(f"STOP: {int(empty.sum())} used hour(s) have every fuel cell empty (would read as 0 MWh)")
    local_end = pd.to_datetime(d.loc[used, "Local Time at End of Hour"], format="%m/%d/%Y %I:%M:%S %p")
    if not (local_end == d.loc[used, "hour_end_utc"] + pd.to_timedelta(d.loc[used, "utc_offset_h"], unit="h")).all():
        sys.exit("STOP: the UTC offset differs from EIA's local-time column for a used hour")   # S2 follow-up 1

    # Exact UTC hours, 10-19 May 2024 (hour starts 2024-05-10 00:00 .. 2024-05-19 23:00)
    ex = d[(d.hour_start_utc >= "2024-05-10") & (d.hour_start_utc < "2024-05-20")]
    exact = ex[["grid", "hour_start_utc", "intensity_kg_per_mwh", "gen_mwh", "co2_kg"]].sort_values(["grid", "hour_start_utc"])
    for g in GRIDS.values():
        n = (exact.grid == g[0]).sum()
        if n != 240:
            sys.exit(f"STOP: {g[0]} has {n} of 240 exact hours")

    # May 2024 local days
    may = d[(d.hour_start_local >= "2024-05-01") & (d.hour_start_local < "2024-06-01")]
    checks = []
    for g in GRIDS.values():
        sub = may[may.grid == g[0]]
        if len(sub) != 31 * 24 or sub.hour_start_utc.duplicated().any() or sub.intensity_kg_per_mwh.isna().any():
            sys.exit(f"STOP: gaps in May 2024 for {g[0]} ({len(sub)} of 744 hours)")
        days = sub.groupby("day_type").local_date.nunique().to_dict()
        if days != {"weekday": 22, "non_weekday": 9}:
            sys.exit(f"STOP: day counts {days}")
        mean = sub.intensity_kg_per_mwh.mean()
        lo, hi = EGRID[g[0]]
        ok = 0.7 * lo <= mean <= 1.3 * hi
        checks.append({"grid": g[0], "may_mean_kg_per_mwh": round(mean, 1), "egrid2022_low": lo,
                       "egrid2022_high": hi, "allowed_low": round(0.7 * lo, 1), "allowed_high": round(1.3 * hi, 1),
                       "pass": ok})
    prof = (may.groupby(["grid", "day_type", "local_hour"])
            .agg(n_days=("intensity_kg_per_mwh", "size"),
                 intensity_kg_per_mwh=("intensity_kg_per_mwh", "mean"),
                 min_kg_per_mwh=("intensity_kg_per_mwh", "min"),
                 max_kg_per_mwh=("intensity_kg_per_mwh", "max"))
            .reset_index())
    if len(prof) != 2 * 2 * 24:
        sys.exit("STOP: profile table is not 2 grids x 2 day types x 24 hours")

    print(pd.DataFrame(checks).to_string(index=False))
    if not all(c["pass"] for c in checks):                         # S2 follow-up 2: stop before writing anything
        sys.exit("STOP RULE: a grid's May mean is outside its eGRID2022 range +-30%; check before use")

    r = lambda df: df.round(3)
    r(prof).to_csv(OUT / "carbon_profiles_may2024.csv", index=False)
    exact = exact.copy()
    exact["hour_start_utc"] = exact.hour_start_utc.dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    r(exact).to_csv(OUT / "carbon_exact_hours_2024-05-10_19_utc.csv", index=False)
    pd.DataFrame(checks).to_csv(OUT / "egrid_sanity_check.csv", index=False)
    # Same values in the input format fixed by src/f1_analysis.py (task R2): profiles.csv and exact_hours.csv
    r(prof.assign(day_type=prof.day_type.str.replace("non_weekday", "nonweekday"))
      .rename(columns={"intensity_kg_per_mwh": "kg_per_mwh"})[["grid", "day_type", "local_hour", "kg_per_mwh"]]
      ).to_csv(OUT / "profiles.csv", index=False)
    r(exact.rename(columns={"intensity_kg_per_mwh": "kg_per_mwh"})[["grid", "hour_start_utc", "kg_per_mwh"]]
      ).to_csv(OUT / "exact_hours.csv", index=False)


if __name__ == "__main__":
    main(sys.argv[1])
