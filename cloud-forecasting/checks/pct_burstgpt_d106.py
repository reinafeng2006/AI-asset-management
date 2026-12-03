"""What this file is for: the D106 exploration (Reina, 3 Dec 2026): re-simulates BurstGPT (conversation, folds 4, 8, 13,
16, scale 4.561e-05) with the Azure margin form, planned = (1 + c) x forecast, for LightGBM and Chronos-2, to test
whether Chronos-2's small edge on Azure chat comes from the margin form rather than the forecaster. Exploration only:
the main BurstGPT margin stays the hour-of-day shape (D96). Floor rule (D106): a forecast of zero or below is treated
as 1 token, so one server stays on; it touches one LightGBM test-day interval. Reuses src.shaped.search_pct and the
unchanged simulator.interval_metrics; writes to results/exploration/ only.
Usage (from cloud-forecasting/, clean tree): python checks/pct_burstgpt_d106.py"""
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import hourly, resimulate, shaped, simulator  # noqa: E402

SERIES, FOLDS, VERSIONS = "burstgpt_conv", (4, 8, 13, 16), ("lgbm", "chronos2")
TARGETS, SCALE, LEAD = (0.1, 0.05, 0.01, 0.001, 0.0005), 4.561e-05, 10
OUT = simulator.ROOT / "results" / "exploration"
RUNS, HOURS = OUT / "pct_burstgpt_d106_runs.csv", OUT / "pct_burstgpt_d106_hourly.csv"


def floored(f):
    f = np.asarray(f, dtype=float)
    return np.where(f <= 0, 1.0, f), int((f <= 0).sum())


def main():
    resimulate.check_approval("D106")
    commit = simulator.code_commit(simulator.ROOT)
    if RUNS.exists() or HOURS.exists():
        raise SystemExit("D106 outputs already exist; nothing written")
    params = simulator._params()
    cap = params["capacity"] * SCALE
    rows, hrs, floors = [], [], 0
    for fold in FOLDS:
        for v in VERSIONS:
            rec, _ = resimulate.check_forecast(simulator.ROOT, v, SERIES, fold, LEAD, commit)
            _, _, tmin, tfc, ch = simulator._day_inputs(SERIES, fold, v, LEAD, "tune_day", params)
            tf, n_tune = floored(tfc[ch].to_numpy())
            days, five, minutes, fc, ch = simulator._day_inputs(SERIES, fold, v, LEAD, "test_day", params)
            f, n_test = floored(fc[ch].to_numpy())
            floors += n_tune + n_test
            hours = five.index.hour
            clock = hourly.clock_of(SERIES)
            day0 = hourly.trace_day0(SERIES) if clock == "trace" else None
            for t in TARGETS:
                c = shaped.search_pct(tf, tmin, cap, t)
                m = simulator.interval_metrics(f, minutes, c * f, cap, params["idle_kw"])
                rid = shaped.run_id(v, SERIES, fold, LEAD, SCALE, t, "pct") + "_d106"
                rows.append({"run_id": rid, "series": SERIES, "version": v, "fold": fold,
                             "test_day": days["test_day"].date().isoformat(), "lead_min": LEAD, "goal": "exact",
                             "capacity_scale": SCALE, "shortage_target": t, "demand_measure": params["measure"],
                             "margin": json.dumps({"mode": "pct", "c": c, "floor_tokens": 1}),
                             "short_minute_pct": m["short_minute_pct"], "spare_server_hours": m["spare_server_hours"],
                             "fractional_spare_server_hours": m["fractional_spare_server_hours"],
                             "idle_kwh": m["idle_kwh"], "forecast_wape": None, "params_status": params["status"],
                             "code_commit": commit,
                             "run_timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                             "margin_mode": "pct", "approval": "D106", "forecast_sha256": rec.get("sha256")})
                out = []
                for h in range(24):
                    mask = hours == h
                    spare = float(m["spare_servers"][mask].sum() / 12)
                    out.append({"run_id": rid, "hour_start": hourly.hour_label(five.index[mask][0], clock, day0),
                                "clock": clock, "servers_on_hours": float(m["servers_on"][mask].sum() / 12),
                                "spare_server_hours": spare,
                                "short_minutes": int(m["short_by_interval"][mask].sum()),
                                "idle_kwh": spare * float(params["idle_kw"])})
                if sum(r["short_minutes"] for r in out) != m["short_minutes"] or \
                        not abs(math.fsum(r["idle_kwh"] for r in out) - m["idle_kwh"]) <= hourly.KWH_TOLERANCE:
                    raise SystemExit(f"{rid}: hourly rows do not add up to the day; nothing written")
                hrs += out
    pd.DataFrame(rows, columns=shaped.COLUMNS).to_csv(RUNS, index=False)
    pd.DataFrame(hrs, columns=hourly.HOURLY_COLUMNS).to_csv(HOURS, index=False)
    print(f"{len(rows)} runs and {len(hrs)} hourly rows written to results/exploration/; "
          f"{floors} forecast interval(s) floored to 1 token")


if __name__ == "__main__":
    main()
