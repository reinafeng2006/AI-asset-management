"""Fetch immutable source bytes and verify the Block 1 data lock (no analysis).

Run from any directory: python cloud-forecasting/data/freeze_data.py --fetch
Without --fetch this is an offline check. Large raw files remain gitignored.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import time
import urllib.request

HERE = Path(__file__).resolve().parent


def checked_path(relative: str) -> Path:
    path = (HERE / relative).resolve()
    if not path.is_relative_to(HERE / "raw"):
        raise ValueError(f"Source path must stay under data/raw: {relative}")
    return path


def digest_file(path: Path) -> tuple[str, str]:
    sha256 = hashlib.sha256()
    git_blob = hashlib.sha1(f"blob {path.stat().st_size}\0".encode())
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            sha256.update(chunk)
            git_blob.update(chunk)
    return sha256.hexdigest(), git_blob.hexdigest()


def verify(entry: dict, path: Path, allow_initial: bool = False) -> str:
    if path.stat().st_size != entry["bytes"]:
        raise ValueError(f"Size mismatch: {entry['path']}")
    sha256, git_blob = digest_file(path)
    if entry.get("git_blob_sha1") and git_blob != entry["git_blob_sha1"]:
        raise ValueError(f"Git blob mismatch: {entry['path']}")
    expected = entry.get("sha256")
    if expected and expected != sha256:
        raise ValueError(f"SHA256 mismatch: {entry['path']}")
    if not expected and not (allow_initial and entry.get("git_blob_sha1")):
        raise ValueError(f"No pinned SHA256: {entry['path']}")
    return sha256


def fetch(entry: dict, path: Path, max_seconds: float) -> None:
    """One attempt, bounded socket/elapsed time and bytes; validate before rename."""
    if not entry["url"].startswith("https://"):
        raise ValueError("Only HTTPS downloads are accepted")
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_name(path.name + ".part")
    start = time.monotonic()
    total = 0
    request = urllib.request.Request(entry["url"], headers={"User-Agent": "AI-asset-management-data-freeze/1"})
    with urllib.request.urlopen(request, timeout=min(30, max_seconds)) as response, partial.open("wb") as target:
        while chunk := response.read(1024 * 1024):
            total += len(chunk)
            if total > entry["bytes"] or time.monotonic() - start > max_seconds:
                raise TimeoutError(f"Download bound exceeded: {entry['path']}")
            target.write(chunk)
    verify(entry, partial, allow_initial=True)
    partial.replace(path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="Download missing raw files only")
    parser.add_argument("--dataset", choices=["azure", "burstgpt", "servegen"], action="append")
    parser.add_argument("--max-seconds", type=float, default=180, help="Per-file download limit; socket calls may take up to 30 additional seconds")
    parser.add_argument("--total-seconds", type=float, default=900, help="Batch deadline checked between files and during downloads")
    parser.add_argument("--record-initial-hashes", action="store_true", help="Maintainer bootstrap only: record SHA256 after matching pinned Git blob")
    parser.add_argument("--report", action="store_true", help="Save an integrity receipt under data/provenance/")
    args = parser.parse_args()
    if any(not math.isfinite(x) or x <= 0 for x in (args.max_seconds, args.total_seconds)):
        parser.error("Time limits must be finite and positive")
    lock_path = HERE / "sources.lock.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    entries = [e for e in lock["files"] if not args.dataset or e["dataset"] in args.dataset]
    errors = []
    checked = []
    started = time.monotonic()
    for entry in entries:
        try:
            remaining = args.total_seconds - (time.monotonic() - started)
            if remaining <= 0:
                raise TimeoutError("Batch time limit reached; preserve verified files and stop")
            path = checked_path(entry["path"])
            if not path.exists() and args.fetch:
                fetch(entry, path, min(args.max_seconds, remaining))
            sha256 = verify(entry, path, allow_initial=args.record_initial_hashes)
            if args.record_initial_hashes and not entry.get("sha256"):
                entry["sha256"] = sha256
                lock_path.write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
            print(f"OK {entry['path']} {sha256}", flush=True)
            checked.append({"path": entry["path"], "bytes": entry["bytes"], "sha256": sha256})
        except (OSError, ValueError, TimeoutError) as exc:
            errors.append(str(exc))
            print(f"FAIL {entry['path']}: {exc}", flush=True)
            # A network/verification failure pauses the batch; no silent retries.
            break
    if args.record_initial_hashes:
        lines = [f"{e['sha256']}  {e['path']}" for e in lock["files"] if e.get("sha256")]
        (HERE / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
    if args.report:
        receipt = {"purpose": "What this file is for: an offline-verifiable integrity receipt; no model or scientific result is implied.",
                   "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                   "elapsed_seconds": round(time.monotonic() - started, 3),
                   "listed_files": len(entries), "verified_files": checked, "errors": errors}
        destination = HERE / "provenance" / "freeze-verification.json"
        destination.parent.mkdir(exist_ok=True)
        destination.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"Checked batch: {len(checked)}/{len(entries)} verified, {len(errors)} errors (stops on first error)")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
