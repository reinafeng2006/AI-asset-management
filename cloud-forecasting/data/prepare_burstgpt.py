"""What this file is for: sprint task D2 (approval D92; protocol v0.6 §5.2): converts BurstGPT v2.0 files 1+2
(with failures; 121 days) into 1- and 5-minute weighted demand on the trace's own clock, checks that file 2
continues file 1, applies the pre-declared weekday rule (v0.6 §5.2.2) and derives the scale k from training days
only (§5.2.3), and proposes the like test days (§5.1.2 rule, D92: 8-10 days). New (30 Nov 2026, David's AI).
Uses input demand only; no model, no simulation, no result value.

Outputs (staging folder data/burstgpt/, NOT data/processed/, which the re-simulation guard R103 protects; the two
demand files and the folds are copied into data/processed/ only after the Azure work that relies on the guard is
done, task D5):
- burstgpt_1min.csv, burstgpt_5min.csv: columns as data/processed (interval_start_utc, requests, input_tokens,
  output_tokens, demand_tokens). Trace second 0 is placed at midnight of a stand-in date (day 0), chosen so the
  inferred weekend falls on Saturday-Sunday; the "Z" in the timestamps is a format requirement of the simulator,
  not a real time zone (README: "calibrated to the local time zone", zone not named).
- day_types.csv: trace_day, day_type (weekday / nonweekday), for f1_analysis.py --day-types.
- folds_burstgpt.csv: proposed folds (folds.csv format) for every test day of the first frozen cycle.
- like_days.csv: the like-day check for each fold (input demand only).
- manifest.json: sources and hashes, continuity, weekday rule, k, day 0, like test days, output hashes.

Weighted demand: 0.47 x Request tokens + Response tokens per minute, rounded half-even (same convention as the
Azure data, data/processed/manifest.json); failed requests (Response tokens 0) count with their request tokens.

Variants (30 Nov): `--log-type all` (default; series `burstgpt`, both log types, as approved in v0.6 §5.2.1) and
`--log-type conversation` (series `burstgpt_conv`, Conversation-log requests only), written to
data/burstgpt/<log-type>/. The second exists because on all traffic no test day passes the like-day rule (the
v0.6 §8 stop rule); which variant is used is a people's decision, not made here. like_days.csv covers every test
day 29-120 with its 28-day cycle; the selection stays inside cycle 1 (days 29-55) as approved.

Run from cloud-forecasting/:  python data/prepare_burstgpt.py [--log-type all|conversation]
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw/burstgpt-v2.0"
OUT_BASE = HERE / "burstgpt"
FILES = {"BurstGPT_1.csv": "4bb3783693d0a435686fbfc885615d2349bd067239079fa4b749f2e679e12122",
         "BurstGPT_2.csv": "44bf5942b03fca42c01a226a545ad3a750ec62688faecd67b6831c56a8928bf7"}   # sources.lock.json
COLUMNS = ["interval_start_utc", "requests", "input_tokens", "output_tokens", "demand_tokens"]
W_NUM, W_DEN = 47, 100              # w = 0.47 (D52), exact integer arithmetic
DAYS = 121                          # files 1+2 (README, D88)
TRAIN_DAYS = 28                     # v0.6 §5.2.4: LightGBM trained on days 0-27, frozen for 28 days
FIRST_TEST, LAST_TEST = 29, 55      # tune day >= 28 (never a training day), test day <= 55 (end of the cycle)
LAST_DAY = DAYS - 1                 # like_days.csv also reports later cycles (information for the people's choice)
CAPACITY = 9000.0                   # capacity_tps_weighted (params.yaml)
AZURE_SCALE = 0.1                   # v0.6 §5.1.4 main scale
WEEKEND_DIP = 0.10                  # v0.6 §5.2.2: weekend mean at least 10% below the other five
LIKE_R, LIKE_GAP = 0.9, 0.15        # v0.6 §5.1.2
MAX_LIKE = 10                       # D92: 8-10 like test days; the first 10 in time order are used
BASE_MONDAY = pd.Timestamp("2001-01-01", tz="UTC")    # a Monday; day 0 is placed in that week


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load() -> tuple[pd.DataFrame, dict]:
    parts, info = [], {}
    for name, digest in FILES.items():
        path = RAW / name
        got = sha256(path)
        if got != digest:
            raise SystemExit(f"{name}: SHA-256 {got} differs from sources.lock.json {digest}; stop")
        df = pd.read_csv(path)
        if list(df.columns) != ["Timestamp", "Model", "Request tokens", "Response tokens", "Total tokens", "Log Type"]:
            raise SystemExit(f"{name}: unexpected columns {list(df.columns)}")
        t = df["Timestamp"]
        if not t.is_monotonic_increasing or (t % 1 != 0).any() or (t < 0).any():
            raise SystemExit(f"{name}: timestamps not sorted, whole, non-negative seconds")
        if df[["Request tokens", "Response tokens"]].isna().any().any() or (df[["Request tokens", "Response tokens"]] < 0).any().any():
            raise SystemExit(f"{name}: missing or negative token counts")
        info[name] = {"sha256": got, "rows": int(len(df)), "first_s": int(t.iloc[0]), "last_s": int(t.iloc[-1])}
        parts.append(df)
    gap = info["BurstGPT_2.csv"]["first_s"] - info["BurstGPT_1.csv"]["last_s"]
    if not 0 <= gap <= 3600:
        raise SystemExit(f"File 2 does not continue file 1 (gap {gap} s); stop")
    info["continuity"] = {"file2_starts_after_file1_s": int(gap),
                          "reading": "file 2 continues file 1's clock (no restart at 0)"}
    df = pd.concat(parts, ignore_index=True)
    if int(df["Timestamp"].max()) >= DAYS * 86400:
        raise SystemExit("Trace longer than 121 days; stop")
    return df, info


def per_minute(df: pd.DataFrame) -> pd.DataFrame:
    minute = (df["Timestamp"].to_numpy(dtype=np.int64) // 60)
    n = DAYS * 1440
    req = np.bincount(minute, minlength=n)
    inp = np.bincount(minute, weights=df["Request tokens"].to_numpy(dtype=np.int64), minlength=n).astype(np.int64)
    out = np.bincount(minute, weights=df["Response tokens"].to_numpy(dtype=np.int64), minlength=n).astype(np.int64)
    if inp.sum() != df["Request tokens"].sum() or out.sum() != df["Response tokens"].sum() or req.sum() != len(df):
        raise SystemExit("Minute sums do not conserve the trace totals; stop")
    q, r = np.divmod(W_NUM * inp + W_DEN * out, W_DEN)               # half-even rounding of 0.47 x in + out
    demand = q + ((r > W_DEN // 2) | ((r == W_DEN // 2) & (q % 2 == 1)))
    return pd.DataFrame({"requests": req, "input_tokens": inp, "output_tokens": out, "demand_tokens": demand})


def weekday_rule(df: pd.DataFrame) -> dict:
    """v0.6 §5.2.2 on training days only: daily Conversation-log counts by position in the 7-day cycle."""
    day = df["Timestamp"].to_numpy(dtype=np.int64) // 86400
    conv = np.bincount(day[(df["Log Type"] == "Conversation log").to_numpy()], minlength=DAYS)[:TRAIN_DAYS]
    pos_mean = np.array([conv[p::7].mean() for p in range(7)])
    pairs = [(p, (p + 1) % 7) for p in range(7)]
    pair_mean = [pos_mean[[a, b]].mean() for a, b in pairs]
    best = int(np.argmin(pair_mean))
    weekend = pairs[best]
    others = pos_mean[[p for p in range(7) if p not in weekend]].mean()
    used = bool(pair_mean[best] <= (1 - WEEKEND_DIP) * others)
    return {"daily_conversation_counts_training": conv.tolist(), "position_means": [round(x, 2) for x in pos_mean],
            "weekend_positions": list(weekend), "weekend_mean": round(float(pair_mean[best]), 2),
            "other_mean": round(float(others), 2), "dip": round(float(1 - pair_mean[best] / others), 4),
            "used": used}


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--log-type", choices=["all", "conversation"], default="all")
    a = ap.parse_args(argv)
    series = "burstgpt" if a.log_type == "all" else "burstgpt_conv"
    OUT = OUT_BASE / a.log_type
    df, info = load()
    if a.log_type == "conversation":
        df = df[df["Log Type"] == "Conversation log"].reset_index(drop=True)
    rule = weekday_rule(df)
    # Day 0's stand-in date: the inferred first weekend position falls on a Saturday (dayofweek 5).
    off = (5 - rule["weekend_positions"][0]) % 7 if rule["used"] else 0
    day0 = BASE_MONDAY + pd.Timedelta(days=off)
    m = per_minute(df)
    idx = pd.date_range(day0, periods=DAYS * 1440, freq="1min")
    one = pd.concat([pd.Series(idx.strftime("%Y-%m-%dT%H:%M:%SZ"), name="interval_start_utc"), m], axis=1)
    five_vals = m.to_numpy().reshape(-1, 5, 4).sum(axis=1)
    five = pd.DataFrame(five_vals, columns=COLUMNS[1:])
    five.insert(0, "interval_start_utc", idx[::5].strftime("%Y-%m-%dT%H:%M:%SZ"))

    trace_day = np.arange(DAYS)
    if rule["used"]:
        dtype = np.where(np.isin(trace_day % 7, rule["weekend_positions"]), "nonweekday", "weekday")
    else:
        dtype = np.full(DAYS, "all")
    day_types = pd.DataFrame({"trace_day": trace_day, "day_type": dtype})
    check = (pd.Series((day0 + pd.to_timedelta(trace_day, unit="D")).dayofweek >= 5) == (dtype == "nonweekday"))
    if rule["used"] and not check.all():
        raise SystemExit("Stand-in calendar weekends do not match the inferred weekends; stop")

    # Scale k (v0.6 §5.2.3): mean demand-only server need on training days equals Azure chat at scale 0.1.
    chat = pd.read_csv(HERE / "processed/chat_5min.csv")["demand_tokens"].to_numpy(dtype=float)
    azure_mean = float(np.ceil(chat / (CAPACITY * AZURE_SCALE * 300)).mean())
    train = five["demand_tokens"].to_numpy(dtype=float)[: TRAIN_DAYS * 288]

    def need(k):
        return float(np.ceil(train * k / (CAPACITY * 300)).mean())
    lo, hi = 1.0, 1e5
    for _ in range(200):                                   # smallest k whose mean need reaches the Azure mean
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if need(mid) >= azure_mean else (mid, hi)
    k = hi
    scale = float(f"{1 / k:.4g}")                          # capacity_scale = 1/k, 4 significant digits for run_ids
    k_used = 1 / scale

    # Like-day rule (v0.6 §5.1.2) on input demand for the folds of the first frozen cycle.
    hourly = five["demand_tokens"].to_numpy(dtype=float).reshape(DAYS, 24, 12).sum(axis=2)
    rows, folds = [], []
    for test in range(FIRST_TEST, LAST_DAY + 1):
        tune = test - 1
        cycle = (test - TRAIN_DAYS) // TRAIN_DAYS + 1        # cycle c tests days 28c..28c+27 with a model trained before
        r = float(np.corrcoef(hourly[tune], hourly[test])[0, 1])
        gap = abs(hourly[test].sum() - hourly[tune].sum()) / hourly[tune].sum()
        same = (dtype[tune] == dtype[test]) if rule["used"] else True
        if test % TRAIN_DAYS == 0:                         # its tune day would be a training day of that cycle
            continue
        rows.append({"cycle": cycle, "fold": len(rows) + 1, "tune_day": tune, "test_day": test, "tune_type": dtype[tune],
                     "test_type": dtype[test], "r24": round(r, 4), "total_gap": round(float(gap), 4),
                     "like": bool(same and r >= LIKE_R and gap <= LIKE_GAP)})
        d = lambda n: (day0 + pd.Timedelta(days=n)).strftime("%Y-%m-%d")
        if test > LAST_TEST:
            continue
        folds.append({"series": series, "fold": len(folds) + 1, "train_start": d(0), "train_end": d(tune - 1),
                      "tune_day": d(tune), "test_day": d(test)})
    like = pd.DataFrame(rows)
    chosen = like[like["like"] & (like["cycle"] == 1)].head(MAX_LIKE)
    like["selected"] = like["fold"].isin(chosen["fold"])

    OUT.mkdir(parents=True, exist_ok=True)
    one.to_csv(OUT / f"{series}_1min.csv", index=False)
    five.to_csv(OUT / f"{series}_5min.csv", index=False)
    day_types.to_csv(OUT / "day_types.csv", index=False)
    pd.DataFrame(folds).to_csv(OUT / "folds_burstgpt.csv", index=False)
    like.to_csv(OUT / "like_days.csv", index=False)
    outputs = {p: sha256(OUT / p) for p in (f"{series}_1min.csv", f"{series}_5min.csv", "day_types.csv",
                                            "folds_burstgpt.csv", "like_days.csv")}
    manifest = {
        "schema_version": 1, "series": series, "log_type": a.log_type, "demand_measure": "weighted", "w": "0.47",
        "rounding": "half-even per minute (0.47 x Request tokens + Response tokens); 5-minute values sum minutes",
        "sources": info, "days": DAYS, "trace_day0_standin_date": day0.strftime("%Y-%m-%d"),
        "clock": "trace (seconds from 0:00:00 on day 1, local time of an unnamed zone; 'Z' is format only)",
        "totals": {c: int(m[c].sum()) for c in m.columns},
        "empty_5min_share": round(float((five["requests"] == 0).mean()), 4),
        "weekday_rule": rule,
        "scale": {"azure_chat_mean_servers_at_0.1": round(azure_mean, 4), "k_solved": round(k, 4),
                  "capacity_scale": scale, "k_used": round(k_used, 4),
                  "burstgpt_training_mean_servers_at_k_used": round(need(k_used), 4),
                  "rule": "smallest k with mean ceil(demand x k / (9000 x 300)) over training days 0-27 >= Azure "
                          "chat's mean at scale 0.1 (all 7 days, demand only); capacity_scale = 1/k to 4 digits"},
        "folds": {"training_days": [0, TRAIN_DAYS - 1], "test_days": [FIRST_TEST, LAST_TEST],
                  "like_rule": "v0.6 §5.1.2 (same day type, r of 24 hourly sums >= 0.9, total within 15% of tune)",
                  "selection": f"first {MAX_LIKE} like test days in time order (D92: 8-10)",
                  "like_test_days_cycle1": like[like["like"] & (like["cycle"] == 1)]["test_day"].tolist(),
                  "like_test_days_all_cycles": like[like["like"]]["test_day"].tolist(),
                  "selected_test_days": chosen["test_day"].tolist(),
                  "selected_folds": chosen["fold"].tolist()},
        "outputs": outputs,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (OUT / "SHA256SUMS").write_text("".join(f"{h}  {p}\n" for p, h in outputs.items()), encoding="utf-8")
    print(f"day0 {manifest['trace_day0_standin_date']}; weekday rule used: {rule['used']} "
          f"(dip {rule['dip']}); capacity_scale {scale}; like test days cycle 1 "
          f"{manifest['folds']['like_test_days_cycle1']}, all cycles {manifest['folds']['like_test_days_all_cycles']}; "
          f"selected {manifest['folds']['selected_test_days']}")


if __name__ == "__main__":
    main()
