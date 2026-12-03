"""What this file is for: the supporting carbon number Reina approved on 3 Dec 2026 (D105, exploration after the first
look): how dirty the extra electricity of each reliability step is, compared with the grid's average for that day.
Effective intensity = (extra kg CO2 of the step) / (extra idle kWh of the step), from the like-day values at exactly
each level (results/f1_shaped levels_*.csv, in_main_result, checked by Steven); ratio = that / the unweighted 24-hour
mean of the grid's profile for the test day's day type (data/carbon/profiles.csv). Ratio 1 = as dirty as an evenly
spread kWh; above 1 = leans to dirty hours. Reads committed outputs only; no run. Usage:
python checks/extra_intensity.py [OUT.csv]  (saved as results/exploration/extra_intensity_d105.csv, kept apart from the main outputs)"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SETS = {"azure_chat": "azure_chat_c0.1", "burstgpt": "burstgpt_burstgpt_conv_c4.561e-05"}
BURSTGPT_DAY_TYPE = {"2001-02-04": "nonweekday"}   # trace days 32, 36, 41, 44: day 32 is a non-weekday (day_types.csv)


def main(out=None):
    prof = pd.read_csv(ROOT / "data" / "carbon" / "profiles.csv")
    mean = prof.groupby(["grid", "day_type"]).kg_per_mwh.mean()
    rows = []
    for name, tag in SETS.items():
        lv = pd.read_csv(ROOT / "results" / "f1_shaped" / f"levels_{tag}.csv")
        lv = lv[lv.in_main_result]
        for (v, day), g in lv.groupby(["version", "test_day"]):
            g = g.set_index("reliability").sort_index()
            levels = list(g.index)
            for a, b in zip(levels[:-1], levels[1:]):
                dk = g.idle_kwh[b] - g.idle_kwh[a]
                for grid in ("ERCOT", "PJM"):
                    eff = 1000 * (g[f"kg_co2_{grid}"][b] - g[f"kg_co2_{grid}"][a]) / dk
                    dt = BURSTGPT_DAY_TYPE.get(day, "weekday") if name == "burstgpt" else "weekday"
                    rows.append(dict(dataset=name, version=v, test_day=day, step=f"{a:g}-{b:g}", grid=grid,
                                     extra_kwh=round(dk, 2), extra_kg_per_mwh=round(eff, 1),
                                     day_mean_kg_per_mwh=round(mean[grid, dt], 1), ratio=round(eff / mean[grid, dt], 4)))
    df = pd.DataFrame(rows)
    if out:
        df.to_csv(out, index=False)
    print(df.groupby(["dataset", "grid"])[["extra_kg_per_mwh", "ratio"]].agg(["min", "max", "count"]).to_string())
    return df


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
