"""What this file is for: exports the study's checked carbon results (results/f1_shaped, checked by Steven) for the
levels page's carbon-result panel (Reina asked, 3 Dec 2026): carbon per level on both grids (mean of the like days,
the same numbers as the page's grid) and every main-result dirtiest share, with the flat benchmark from
data/carbon/profiles.csv (D103). Reads committed outputs only; no new analysis or run.
Usage: python checks/export_carbon_result.py OUT.json"""
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
F1 = ROOT / "results" / "f1_shaped"
SETS = {"azure_chat": "azure_chat_c0.1", "burstgpt": "burstgpt_burstgpt_conv_c4.561e-05"}


def flat_benchmark():
    p = pd.read_csv(ROOT / "data" / "carbon" / "profiles.csv")
    out = {}
    for (g, dt), x in p.groupby(["grid", "day_type"]):
        v = x.kg_per_mwh.sort_values()
        out.setdefault(g, {})[dt] = round(float(v.tail(6).sum() / v.sum()), 4)
    return out


def main(out):
    res = {"flat": flat_benchmark(), "levels": [], "shares": []}
    for name, tag in SETS.items():
        lv = pd.read_csv(F1 / f"levels_{tag}.csv")
        lv = lv[lv.in_main_result]
        g = lv.groupby(["version", "reliability"]).agg(kwh=("idle_kwh", "mean"), ercot=("kg_co2_ERCOT", "mean"),
                                                       pjm=("kg_co2_PJM", "mean"), days=("test_day", "nunique"))
        res["levels"] += [dict(dataset=name, version=v, reliability=float(r), kwh=round(row.kwh, 1),
                               ERCOT=round(row.ercot, 1), PJM=round(row.pjm, 1), days=int(row.days))
                          for (v, r), row in g.iterrows()]
        ds = pd.read_csv(F1 / f"dirtiest_share_{tag}.csv")
        ds = ds[ds.in_main_result]
        res["shares"] += [dict(dataset=name, version=r.version, test_day=r.test_day, grid=r.grid,
                               step=f"{r['from']:g}-{r['to']:g}", share=round(float(r.dirtiest_share), 4))
                          for _, r in ds.iterrows()]
    Path(out).write_text(json.dumps(res, indent=1))
    print(len(res["levels"]), "level rows,", len(res["shares"]), "share rows; flat", res["flat"])


if __name__ == "__main__":
    main(sys.argv[1])
