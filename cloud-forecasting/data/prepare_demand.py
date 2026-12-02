"""What this file is for: reproducibly prepare M1 demand CSVs and the fixed fold calendar.

Uses the archived Azure summaries without running a forecasting model. All timestamps
are UTC interval starts. Weighted demand is rounded half-even per minute per service,
then added across time/services to preserve conservation (pending A1 approval).

BurstGPT (2 Dec 2026, David's AI; sprint D5, off by default): `--burstgpt all|conversation` also copies the
checksum-verified staged files from data/burstgpt/<variant>/ (built by data/prepare_burstgpt.py) into the output
and appends that variant's folds to folds.csv; the manifest then records the variant so the byte-for-byte
reproduction test rebuilds the same set. Which variant (if any) is a people's decision (board AI-72). Adding it
changes data/processed, which the re-simulation guard (R103) protects: afterwards Azure runs can no longer be
re-simulated or re-hourlied from their saved forecasts.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from datetime import datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE_COLUMNS = ["requests", "input_tokens", "output_tokens"]
COLUMNS = ["interval_start_utc", *BASE_COLUMNS, "demand_tokens"]
STARTS = {"chat": "2024-05-12", "coding": "2024-05-10", "pool": "2024-05-12"}
DAYS = {"chat": 7, "coding": 7, "pool": 5}
SOURCE_HASHES = {
    "conv_1min.csv": "a4d3a01d457b6710d54d4a7aa8e2285d9110a98ecacf6f34de6b4947d4ba1a48",
    "conv_5min.csv": "f2b4d7f544f7c5728b1a3a17c72bc7e349a003784b8db255eebe15183e88d502",
    "code_1min.csv": "d5cc87760ef8f769c3be24f74922a0555d9fdfb4ecb27b02eee2b0249453038a",
    "code_5min.csv": "91f3dd9f49499b0fe1374245453ffe42f801252c62378db93afc49c4b8214cd8",
}


def check_source(path):
    digest = hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    if digest != SOURCE_HASHES.get(path.name):
        raise ValueError(f"Source differs from pinned repository snapshot: {path}")
    return digest


def stamp(value):
    t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    # Existing Azure summaries explicitly document naive times as UTC.
    if t.tzinfo is None:
        t = t.replace(tzinfo=timezone.utc)
    if t.utcoffset() != timedelta(0) or t.second or t.microsecond:
        raise ValueError(f"Not a UTC minute boundary: {value}")
    return t


def iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def read_summary(path, start, days, minutes=1):
    """Require complete coverage: missing intervals are not silently assumed empty."""
    start = stamp(start)
    expected = [start + timedelta(minutes=i) for i in range(0, days * 1440, minutes)]
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != ["interval_start_utc", *BASE_COLUMNS]:
            raise ValueError(f"Unexpected summary schema: {path}")
        rows = list(reader)
    if [stamp(r["interval_start_utc"]) for r in rows] != expected:
        raise ValueError(f"Missing, duplicate, unsorted or out-of-window intervals: {path}")
    values = []
    for row in rows:
        nums = [int(row[k]) for k in BASE_COLUMNS]
        if min(nums) < 0:
            raise ValueError(f"Negative count: {path}")
        values.append(nums)
    return expected, values


def add_demand(rows, measure="input", weight=None):
    if measure not in {"input", "output", "weighted"}:
        raise ValueError("Unknown demand measure")
    if measure == "weighted":
        if weight is None:
            raise ValueError("Weighted demand requires an explicit w")
        weight = Decimal(str(weight))
        if not weight.is_finite() or weight < 0:
            raise ValueError("w must be finite and nonnegative")
    result = []
    for req, inp, out in rows:
        demand = inp if measure == "input" else out
        if measure == "weighted":
            demand = int((weight * inp + out).quantize(Decimal(1), rounding=ROUND_HALF_EVEN))
        result.append([req, inp, out, demand])
    return result


def aggregate(rows, size=5):
    if len(rows) % size:
        raise ValueError("Incomplete aggregation window")
    return [[sum(r[j] for r in rows[i:i + size]) for j in range(len(rows[0]))]
            for i in range(0, len(rows), size)]


def write_csv(path, columns, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


def folds():
    result = []
    for series in STARTS:
        start = stamp(STARTS[series])
        for fold in range(1, DAYS[series] - 2):
            dates = [start, start + timedelta(days=fold), start + timedelta(days=fold + 1),
                     start + timedelta(days=fold + 2)]
            result.append([series, fold, *[x.date().isoformat() for x in dates]])
    return result


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def burstgpt_staged(variant, staged=HERE / "burstgpt"):
    """(series, 1-min path, 5-min path, fold rows, staging manifest sha256) for a verified staged variant."""
    folder = staged / variant
    sums = {}
    for line in (folder / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        sums[name] = digest
    for name, digest in sums.items():
        if sha256(folder / name) != digest:
            raise ValueError(f"{folder / name} differs from its SHA256SUMS; rebuild with data/prepare_burstgpt.py")
    meta = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    series = meta["series"]
    with (folder / "folds_burstgpt.csv").open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        if next(reader) != ["series", "fold", "train_start", "train_end", "tune_day", "test_day"]:
            raise ValueError("Unexpected BurstGPT fold columns")
        rows = [r for r in reader]
    if {r[0] for r in rows} != {series}:
        raise ValueError("BurstGPT folds name another series")
    return series, folder / f"{series}_1min.csv", folder / f"{series}_5min.csv", rows, sha256(folder / "manifest.json")


def prepare(summaries=HERE / "summaries", output=HERE / "processed", measure="input", weight=None, burstgpt=None,
            staged=HERE / "burstgpt"):
    series_data = {}
    sources = []
    for name in SOURCE_HASHES:
        check_source(summaries / name)
    # Validate ALL inputs and source 5-min conservation before writing output.
    for series, source in [("chat", "conv"), ("coding", "code")]:
        minute = summaries / f"{source}_1min.csv"
        five = summaries / f"{source}_5min.csv"
        times, rows = read_summary(minute, STARTS[series], DAYS[series])
        _, supplied_five = read_summary(five, STARTS[series], DAYS[series], 5)
        if aggregate(rows) != supplied_five:
            raise ValueError(f"1min/5min source totals differ: {series}")
        series_data[series] = (times, add_demand(rows, measure, weight))
        for p in (minute, five):
            # LF digest stable across Git Windows checkout newline conversion.
            sources.append({"path": p.name, "sha256_lf": hashlib.sha256(
                p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()})
    pool_times = series_data["chat"][0][:5 * 1440]
    chat = dict(zip(*series_data["chat"]))
    coding = dict(zip(*series_data["coding"]))
    pool = [[a + b for a, b in zip(chat[t], coding[t])] for t in pool_times]
    series_data["pool"] = (pool_times, pool)
    output.mkdir(parents=True, exist_ok=True)
    artifacts = []
    for series, (times, values) in series_data.items():
        for size in (1, 5):
            rows = values if size == 1 else aggregate(values)
            path = output / f"{series}_{size}min.csv"
            write_csv(path, COLUMNS, [[iso(t), *r] for t, r in zip(times[::size], rows)])
            artifacts.append({"path": path.name, "rows": len(rows), "sha256": sha256(path),
                              "totals": dict(zip(COLUMNS[1:], map(sum, zip(*rows))))})
    fold_rows = folds()
    extra = None
    if burstgpt:
        if measure != "weighted" or str(weight) != "0.47":
            raise ValueError("BurstGPT is staged as weighted demand with w 0.47 only")
        series, one, five, b_rows, staged_sha = burstgpt_staged(burstgpt, staged)
        for src in (one, five):
            path = output / src.name
            path.write_bytes(src.read_bytes())
            with path.open(newline="", encoding="utf-8") as f:
                n = sum(1 for _ in f) - 1
            artifacts.append({"path": path.name, "rows": n, "sha256": sha256(path)})
        fold_rows = fold_rows + b_rows
        extra = {"variant": burstgpt, "series": series, "staging_manifest_sha256": staged_sha}
    foldpath = output / "folds.csv"
    write_csv(foldpath, ["series", "fold", "train_start", "train_end", "tune_day", "test_day"], fold_rows)
    artifacts.append({"path": foldpath.name, "rows": len(fold_rows), "sha256": sha256(foldpath)})
    metadata = {"schema_version": 1, "demand_measure": measure,
                "w": str(weight) if measure == "weighted" else None,
                "rounding": "half-even per service-minute; sum minutes and services",
                "source_repository_commit": "edeefe6923011b60ba1af3ac9b9e8fb33fac9427",
                "sources": sources, "artifacts": artifacts}
    if extra:
        metadata["burstgpt"] = extra
    (output / "manifest.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8", newline="\n")
    return metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summaries", type=Path, default=HERE / "summaries")
    parser.add_argument("--output", type=Path, default=HERE / "processed")
    parser.add_argument("--demand-measure", choices=["input", "output", "weighted"])
    parser.add_argument("--weight", type=str)
    parser.add_argument("--params", type=Path, help="Read demand_measure and w from Steven's params.yaml")
    parser.add_argument("--burstgpt", choices=["all", "conversation"],
                        help="also add this staged BurstGPT variant (people's decision, board AI-72)")
    args = parser.parse_args()
    measure, weight = args.demand_measure, args.weight
    if args.params:
        import yaml
        params = yaml.safe_load(args.params.read_text(encoding="utf-8"))
        measure = measure or params.get("demand_measure", "input")
        if weight is None:
            w = params.get("w")
            weight = w.get("value") if isinstance(w, dict) else w
    data = prepare(args.summaries, args.output, measure or "input", weight, burstgpt=args.burstgpt)
    print(json.dumps({"demand_measure": data["demand_measure"], "artifacts": data["artifacts"]}, indent=2))


if __name__ == "__main__":
    main()
