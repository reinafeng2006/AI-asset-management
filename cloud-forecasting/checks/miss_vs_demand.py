"""What this file is for: the exploratory check approved in D100 (first-look #4): do LightGBM's forecast misses grow in
proportion to demand (suits a share-of-forecast buffer) or stay about constant (suits one margin all day)? Reads only
LightGBM's saved forecasts for Azure chat folds 1-2 on their TUNE days (14 and 15 May 2024) and the observed demand.
The miss that matters for short minutes is the busiest minute of each 5-minute interval, times 5, minus the forecast
(the simulator counts a minute short when minute demand exceeds one fifth of the interval's server capacity).
For each tune day, intervals are split into three equal groups by forecast level; within each group the 90th and
99th percentile of that miss are shown in tokens and as a share of the forecast. Constant misses: the token column is
flat and the share column falls. Proportional misses: the share column is flat. New (2 Dec 2026, D100).
Usage: python checks/miss_vs_demand.py"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TUNE = {1: "2024-05-14", 2: "2024-05-15"}


def main():
    minutes = pd.read_csv(ROOT / "data/processed/chat_1min.csv")
    tcol = minutes.columns[0]
    minutes[tcol] = pd.to_datetime(minutes[tcol], utc=True)
    m = minutes.set_index(tcol)["demand_tokens"]
    peak5 = m.resample("5min").max() * 5                   # busiest minute, in 5-minute units
    out = []
    for fold, day in TUNE.items():
        f = pd.read_csv(ROOT / f"results/forecasts/lgbm_chat_fold{fold}_lead10.csv")
        f["t"] = pd.to_datetime(f["target_start_utc"], utc=True)
        f = f[f["t"].dt.strftime("%Y-%m-%d") == day].set_index("t")
        if len(f) != 288:
            sys.exit(f"fold {fold}: expected 288 tune-day intervals, found {len(f)}")
        d = pd.DataFrame({"f": f["point_tokens"], "peak": peak5.reindex(f.index)})
        if d.isna().any().any():
            sys.exit(f"fold {fold}: missing demand on the tune day")
        d["miss"] = d["peak"] - d["f"]
        d["share"] = d["miss"] / d["f"]
        d["band"] = pd.qcut(d["f"], 3, labels=["low", "middle", "high"])
        for band, g in d.groupby("band", observed=True):
            out.append({"fold": fold, "tune_day": day, "forecast_band": band, "intervals": len(g),
                        "mean_forecast_M": g["f"].mean() / 1e6,
                        "miss_p90_M": g["miss"].quantile(0.9) / 1e6, "miss_p99_M": g["miss"].quantile(0.99) / 1e6,
                        "share_p90_pct": 100 * g["share"].quantile(0.9),
                        "share_p99_pct": 100 * g["share"].quantile(0.99)})
        lo, hi = d["f"].quantile([1 / 3, 2 / 3])
        a = d[d["f"] <= lo]["miss"].quantile(0.9)
        b = d[d["f"] >= hi]["miss"].quantile(0.9)
        ratio_f = d[d["f"] >= hi]["f"].mean() / d[d["f"] <= lo]["f"].mean()
        print(f"fold {fold} ({day}): high-band forecast is {ratio_f:.2f}x the low band; "
              f"90th-percentile miss is {b / a:.2f}x (1.00 = constant misses, {ratio_f:.2f} = proportional)")
    t = pd.DataFrame(out).round(2)
    print(t.to_string(index=False))
    return t


if __name__ == "__main__":
    main()
