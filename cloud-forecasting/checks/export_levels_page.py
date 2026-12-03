"""What this file is for: exports the real F1 data behind the levels page (Azure chat like days 15 and 16 May, scale 0.1,
LightGBM / copy-yesterday / Chronos-2, five levels, margin that follows the day (D96) and one margin all day (check)),
so the talk shows the study's own servers, short minutes, idle kWh and hourly carbon. It recomputes every run with the
unchanged simulator.interval_metrics and stops unless short minutes and idle kWh equal the committed run rows.
New (2 Dec 2026, after the first look). Usage: python checks/export_levels_page.py OUT.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import simulator

ROOT = Path(__file__).resolve().parents[1]
FOLDS = {1: "2024-05-15", 2: "2024-05-16"}
VERSIONS = ["lgbm", "naive_yday", "chronos2"]
TARGETS = [0.1, 0.05, 0.01, 0.001, 0.0005]
SCALE = 0.1
OFFSET = {"ERCOT": -5, "PJM": -4}               # local = UTC + offset in May (CDT, EDT)

p = simulator._params()
cap = p["capacity"] * SCALE
prof = pd.read_csv(ROOT / "data/carbon/profiles.csv")
ci = {g: prof[(prof.grid == g) & (prof.day_type == "weekday")].set_index("local_hour")["kg_per_mwh"].to_dict()
      for g in OFFSET}
shaped = pd.read_csv(ROOT / "results/runs_shaped.csv")
single = pd.read_csv(ROOT / "results/runs.csv")
out = {"capacity_server_tokens_per_min": cap * 60, "idle_kw": p["idle_kw"], "days": {}, "ci": {g: [ci[g][h] for h in range(24)] for g in ci},
       "offset": OFFSET}

def row(df, v, fold, t, mode=None):
    q = df[(df.series == "chat") & (df.version == v) & (df.fold == fold) & np.isclose(df.capacity_scale, SCALE)
           & np.isclose(df.shortage_target.astype(float), t) & (df.lead_min == 10)]
    if mode:
        q = q[q.margin_mode == mode]
    return q.iloc[0] if len(q) == 1 else None

checked = 0
for fold, day in FOLDS.items():
    d = {"demand": None, "fc": {}, "runs": {}}
    for v in VERSIONS:
        days, five, minutes, fc, chosen = simulator._day_inputs("chat", fold, v, 10, "test_day", p)
        f = fc[chosen].to_numpy()
        if d["demand"] is None:
            d["demand"] = np.round(minutes.reshape(-1) / (cap * 60), 2).tolist()
            d["start"] = str(five.index[0])
        d["fc"][v] = np.round(f / (cap * 300), 2).tolist()
        for rule, df in (("pct", shaped), ("one", single)):
            for t in TARGETS:
                r = row(df, v, fold, t, "pct" if rule == "pct" else None)
                if r is None:
                    continue
                if rule == "pct":
                    c = json.loads(r["margin"])["c"]; margin = c * f; label = c
                else:
                    margin = float(r["margin"]); label = margin / (cap * 300)
                m = simulator.interval_metrics(f, minutes, margin, cap, p["idle_kw"])
                if m["short_minutes"] != round(float(r["short_minute_pct"]) * 1440) or abs(m["idle_kwh"] - float(r["idle_kwh"])) > 1e-6:
                    raise SystemExit(f"mismatch {r['run_id']}")
                checked += 1
                hour_kwh = (m["spare_servers"].reshape(24, 12).sum(axis=1) / 12 * p["idle_kw"])
                kg = {g: float(sum(hour_kwh[h] * ci[g][(h + OFFSET[g]) % 24] / 1000 for h in range(24))) for g in OFFSET}
                d["runs"][f"{v}|{rule}|{t}"] = {"c": round(float(label), 4), "servers": m["servers_on"].astype(int).tolist(),
                    "short": int(m["short_minutes"]), "kwh": round(m["idle_kwh"], 2), "hour_kwh": np.round(hour_kwh, 3).tolist(),
                    "kg": {g: round(x, 2) for g, x in kg.items()}}
    out["days"][day] = d
lv = []
for name, path in (("azure_chat", "results/f1_shaped/levels_azure_chat_c0.1.csv"),
                   ("burstgpt", "results/f1_shaped/levels_burstgpt_burstgpt_conv_c4.561e-05.csv")):
    l = pd.read_csv(ROOT / path)
    l = l[l.in_main_result == True]
    g = l.groupby(["version", "reliability"]).agg(kwh=("idle_kwh", "mean"), ercot=("kg_co2_ERCOT", "mean"),
                                                   pjm=("kg_co2_PJM", "mean"), days=("idle_kwh", "size")).reset_index()
    lv += [dict(dataset=name, **{k: ((v if k == "reliability" else round(v, 1)) if isinstance(v, float) else v) for k, v in rec.items()}) for rec in g.to_dict("records")]
out["levels"] = lv
Path(sys.argv[1]).write_text(json.dumps(out, separators=(",", ":")))
print(f"{checked} runs recomputed, all equal to the committed rows; wrote {sys.argv[1]}")
