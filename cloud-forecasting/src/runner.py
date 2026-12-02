"""What this file is for: the runner (David, schedule.md) that takes versions x series x fold x lead time end to
end: fit, tune-day and test-day forecasts, energy logs, margin tuning and one runs.csv row per version
(interfaces.md sections 4-7; notes/energy-accounting.md). New (review round 2, 12 Nov): first version, written
so Phase A (chat fold 1, lead 10, capacity x1) can run end to end (review R20). Tested on made-up models and
data only; it has not been run on Azure data. New (12 Nov, relay leg 2): a missing energy component (GPU for GPU
versions, CPU and RAM for every version) stops the run unless --allow-missing-energy (debug; rows then marked
not a result) is given (R27); the `root` argument must equal simulator.ROOT (R32); a module's load() (Chronos-2
weights) is timed before any measured phase and counted in none (R26). New (12 Nov, relay leg 6): CPU versions
get no GPU idle_baseline rows (decided, D52; R41, R28); CUBLAS_WORKSPACE_CONFIG is set here before torch is
imported (R33); `lgbm_q99`/`nn_q99` read their exact twin's saved forecasts, so the plan runs the twin first
(D52, R40); an energy-check failure lists the files already written (R34). New (12 Nov, relay leg 6, R68): every
forecast file gets a `<file>.meta.json` record (code commit, approval, debug flag, SHA-256 of the CSV); a 99% ML
version refuses a twin file with no record, a changed CSV, a debug twin in a non-debug run, or a commit whose
code, data or params differ from the current commit (only results/ may differ: results are committed between runs).
New (13 Nov, relay leg 9): `--shortage-target` (default params.yaml `shortage_target`, 0.01) reaches tune_margin and
simulate, as `--capacity-scale` does (decided, D67; R85); a version not registered in its module's VERSIONS (e.g.
ets, arima) is refused with a clear message before any version runs or writes files (R81). New (13 Nov, relay
leg 10): `--shortage-target` outside (0, 1) is refused right after argument parsing, before any model runs or
energy file is written (R96); with --allow-cpu-for-gpu-versions the runner sets CF_ALLOW_CPU_FOR_GPU_VERSIONS=1,
the only way ml.py and chronos.py accept a non-cuda device for a GPU version (decided, D52; R56). New (13 Nov,
relay leg 10, R100): when main() exits, normally or by an error, that variable gets its earlier value back (unset
if it was unset), so a later direct ml/chronos call in the same Colab kernel does not fall back to CPU silently. New (2 Dec,
David's AI): a CodeCarbon stop() that swallows its own error (no final_emissions_data) or raises now ends in
MissingEnergy with the reason (R27, R34), instead of an AttributeError in the meter.

It runs only what the team approved: it needs `--approval <decision ID>` (written into every energy row), it
refuses a working tree with uncommitted changes outside results/ (review R07), and it never overwrites a
forecast or energy file (append-only results, interfaces section 7). Phase A, from cloud-forecasting/ on the
Colab T4 runtime, after `pip install -r cloud-forecasting/requirements.txt`, run
`pip uninstall -y torchvision torchaudio`, then restart the session (relay leg 10, R74: Colab's preinstalled
torchvision breaks `import chronos` under torch 2.8.0):

    python -m src.runner --series chat --fold 1 --lead 10 --repeats 1 --approval D51

Energy, per notes/energy-accounting.md (Steven's rules; round-1 version):
- one row per component: GPU measured with NVML (only for versions on the GPU), CPU and RAM estimated with
  CodeCarbon; CPU model and thread count in `note` (R14);
- phases `train` (only for modules that expose a separate fit), `tune` and `forecast` (test day), each timed
  separately after one fit (interfaces v0.5/v0.6 section 4);
- before every repeat of a GPU version only, an `idle_baseline`: wait until the GPU draws < 15 W for 10 s in a row (checked once a
  second, give up after 180 s), then measure 60 s; the wait and whether 15 W was reached go in `note` (R15).
Versions computed by one call (`chronos2` with `chronos2_q99`) are run once and get identical rows (section 5).
Which device each version uses follows interfaces section 5 (decided, D52, R06): GPU for `nn`, `nn_q99`,
`chronos2`, `chronos2_q99`; CPU for the rest, whose energy files have only cpu and ram rows.
For every GPU version, CUBLAS_WORKSPACE_CONFIG=":4096:8" is set once before torch is imported (unless already
set), so the NN and Chronos-2 run with the same cuBLAS setting whatever the version order (R33). It only takes
effect if no cuBLAS handle exists yet, i.e. in a fresh process.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib
import json
import os
import platform
import subprocess
import time
from pathlib import Path

import numpy as np
import pandas as pd

from . import simulator

ROOT = Path(__file__).resolve().parents[1]
ALL_VERSIONS = ["naive_yday", "ets", "arima", "lgbm", "nn", "chronos2",
                "lgbm_q99", "nn_q99", "chronos2_q99", "control_hod"]
MODULE_OF = {"naive_yday": "stat", "ets": "stat", "arima": "stat", "lgbm": "ml", "lgbm_q99": "ml",
             "nn": "ml", "nn_q99": "ml", "chronos2": "chronos", "chronos2_q99": "chronos"}
# interfaces section 5 (decided, D52, R06/T34): device per version; every other version runs on the CPU.
GPU_VERSIONS = {"nn", "nn_q99", "chronos2", "chronos2_q99"}
# Versions produced by the same call: the key is computed by running the value, then its q99 column is blanked.
SAME_CALL = {"chronos2": "chronos2_q99"}
# 99% versions that read point_tokens from their exact twin's saved forecast file (D52, R40): twin runs first.
TWIN_FILE = {"lgbm_q99": "lgbm", "nn_q99": "nn"}
# R56: the debug flag --allow-cpu-for-gpu-versions sets this; ml.py and chronos.py refuse the CPU without it.
ALLOW_CPU_ENV = "CF_ALLOW_CPU_FOR_GPU_VERSIONS"
CUBLAS_WORKSPACE = ":4096:8"                                       # R30/R33: set before torch is imported
ENERGY_COLUMNS = ["version", "series", "fold", "lead_min", "phase", "repeat", "seconds", "kwh", "method", "tool",
                  "hardware", "component", "timestamp_utc", "note"]
FORECAST_COLUMNS = ["decision_time_utc", "target_start_utc", "horizon_steps", "point_tokens", "q99_tokens"]
COOL_W, COOL_HOLD_S, COOL_MAX_S, IDLE_S = 15.0, 10, 180, 60      # notes/energy-accounting.md section 3 (R15)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def margin_mode(version: str) -> str:
    """interfaces section 6: which margin mode each version uses."""
    if version == "control_hod":
        return "hour_of_day"
    return "q99_correction" if version.endswith("_q99") else "constant"


# ------------------------------------------------------------------ energy measurement (Colab)

class Meter:
    """Measures one phase: wall time, GPU kWh (NVML, measured) if `gpu`, CPU and RAM kWh (CodeCarbon, estimated).

    Missing tools give no row for that component, never a made-up number; energy_rows then stops the run
    unless the debug flag is set (R27)."""

    def __init__(self, gpu: bool):
        self.gpu, self.result = gpu, {}

    def __enter__(self):
        self.nv = self.cc = None
        if self.gpu:
            from .trials.chronos2_trial import NvmlPower         # Reina's NVML sampler (>= 1 Hz, trapezoid)
            self.nv = NvmlPower().__enter__()
        try:
            import codecarbon
            from codecarbon import OfflineEmissionsTracker
            self.cc_version = codecarbon.__version__
            self.cc = OfflineEmissionsTracker(country_iso_code="USA", log_level="error", save_to_file=False)
            self.cc.start()
        except Exception as exc:                                   # noqa: BLE001 - reported, not hidden
            self.cc, self.cc_error = None, f"CodeCarbon unavailable: {exc}"
        self.t0 = time.time()
        return self

    def __exit__(self, *exc):
        seconds = time.time() - self.t0
        r = {"seconds": seconds}
        if self.nv is not None:
            self.nv.__exit__(None, None, None)
            r.update(gpu_kwh=self.nv.kwh, gpu_name=self.nv.name, gpu_mean_w=self.nv.mean_w)
        if self.cc is not None:
            # CodeCarbon's stop() swallows its own errors (@suppress, logged below our "error" level) and then
            # never sets final_emissions_data (seen on Windows, 2 Dec, BurstGPT fold 13). Treat that like a
            # missing tool: no CPU/RAM reading, so energy_rows stops with MissingEnergy (R27, R34), not a crash.
            try:
                self.cc.stop()
                e = getattr(self.cc, "final_emissions_data", None)
                stop_error = None if e is not None else "stop() returned no emissions data"
            except Exception as exc:                               # noqa: BLE001 - reported, not hidden
                e, stop_error = None, f"stop() raised {exc!r}"
            conf = getattr(self.cc, "_conf", {})
            r.update(cpu_kwh=getattr(e, "cpu_energy", None), ram_kwh=getattr(e, "ram_energy", None),
                     cpu_name=conf.get("cpu_model"), cpu_threads=conf.get("cpu_count"),
                     ram_gb=conf.get("ram_total_size"), cc_version=self.cc_version)
            if stop_error:
                r["warning"] = f"CodeCarbon {self.cc_version}: {stop_error}; rerun the version"
        else:
            r["warning"] = getattr(self, "cc_error", "CodeCarbon not run")
        self.result = r
        return False


def gpu_power_w():
    """Instantaneous GPU board power in W, or None without NVML."""
    try:
        import pynvml
        pynvml.nvmlInit()
        return pynvml.nvmlDeviceGetPowerUsage(pynvml.nvmlDeviceGetHandleByIndex(0)) / 1000.0
    except Exception:                                              # noqa: BLE001
        return None


def idle_baseline(read_w=gpu_power_w, sleep=time.sleep, measure_s=IDLE_S, sampler=None):
    """Wait until the GPU is cool (R15), then measure `measure_s` seconds. Returns None without NVML."""
    if read_w() is None:
        return None
    waited, below = 0, 0
    while below < COOL_HOLD_S and waited < COOL_MAX_S:
        w = read_w()
        below = below + 1 if w is not None and w < COOL_W else 0
        sleep(1)
        waited += 1
    reached = below >= COOL_HOLD_S
    if sampler is None:
        from .trials.chronos2_trial import NvmlPower as sampler
    with sampler() as nv:
        sleep(measure_s)
    if nv.kwh is None:
        return None
    return {"seconds": float(measure_s), "kwh": nv.kwh, "gpu_name": nv.name,
            "note": f"waited {waited} s for < {COOL_W:.0f} W over {COOL_HOLD_S} s: "
                    f"{'reached' if reached else 'NOT reached (net check flagged)'}; mean {nv.mean_w:.1f} W"}


class MissingEnergy(RuntimeError):
    """An expected energy component was not measured (R27)."""


def energy_rows(m: dict, base: dict, phase: str, repeat: int, gpu: bool, strict: bool = True) -> list[dict]:
    """One row per component (interfaces section 5; energy-accounting.md section 2).

    Strict (default): a missing expected component (gpu for GPU versions, cpu and ram always) raises
    MissingEnergy, because headroom would silently understate energy (R27). Non-strict is for debugging only."""
    stamp, rows = utc_now(), []
    common = {**base, "phase": phase, "repeat": repeat, "seconds": m["seconds"], "timestamp_utc": stamp}
    warn = m.get("warning", "")
    if gpu:
        if m.get("gpu_kwh") is not None:
            rows.append({**common, "kwh": m["gpu_kwh"], "method": "measured", "tool": "nvml",
                         "hardware": m.get("gpu_name") or "", "component": "gpu",
                         "note": f"gross; mean {m.get('gpu_mean_w') or float('nan'):.1f} W; {base['note']}"})
        else:
            warn += " no NVML reading: GPU energy missing"
    cpu_note = (f"CodeCarbon {m.get('cc_version', '')}; CPU {m.get('cpu_name')} with {m.get('cpu_threads')} "
                f"threads; RAM {m.get('ram_gb')} GB; {base['note']}")
    for comp in ("cpu", "ram"):
        if m.get(f"{comp}_kwh") is not None:
            rows.append({**common, "kwh": m[f"{comp}_kwh"], "method": "estimated", "tool": "codecarbon",
                         "hardware": (m.get("cpu_name") if comp == "cpu" else f"{m.get('ram_gb')} GB") or "",
                         "component": comp, "note": cpu_note})
        else:
            warn += f" no {comp.upper()} reading: {comp} energy missing"
    expected = {"gpu", "cpu", "ram"} if gpu else {"cpu", "ram"}
    missing = sorted(expected - {r["component"] for r in rows})
    if missing and strict:
        raise MissingEnergy(f"{base['version']} {phase} repeat {repeat}: energy component(s) {missing} missing "
                            f"({warn.strip()}); fix the meter or rerun with --allow-missing-energy (debug only)")
    if warn.strip():
        print(f"WARNING {base['version']} {phase} repeat {repeat}: {warn.strip()}")
    return rows


# ------------------------------------------------------------------ one version group

def load_module(version: str):
    name = MODULE_OF[version]
    try:
        return importlib.import_module(f"src.models.{name}")
    except ModuleNotFoundError as exc:
        raise SystemExit(f"{version} needs src/models/{name}.py, which is missing ({exc}); "
                         "see review R20, or leave the version out with --versions") from exc


def run_group(version: str, series: str, fold: int, lead: int, repeats: int, note: str, *, module=None,
              meter=Meter, idle=idle_baseline, device: str | None = None, strict_energy: bool = True):
    """Fit and forecast one version `repeats` times. Returns ({version: forecast}, energy rows).

    `idle` (the GPU idle baseline) is called only for GPU versions (D52, R41/R28)."""
    module = module or load_module(version)
    gpu = version in GPU_VERSIONS
    kw = {"device": device} if device else {}
    fits = getattr(module, "FIT", {})
    if hasattr(module, "load"):                                   # R26: weights load outside every phase
        t0 = time.time()
        module.load(**kw)
        print(f"{version}: model load {time.time() - t0:.1f} s (timed separately; not counted in any phase)")
    rows, first, notes = [], None, []
    for r in range(1, repeats + 1):
        if hasattr(module, "clear"):
            module.clear()                                        # measure training in every repeat
        base = {"version": version, "series": series, "fold": fold, "lead_min": lead, "note": note}
        b = idle() if gpu else None                               # CPU versions: no GPU idle rows (R41)
        if b is not None and b.get("kwh") is not None:
            rows.append({**base, "phase": "idle_baseline", "repeat": r, "seconds": b["seconds"], "kwh": b["kwh"],
                         "method": "measured", "tool": "nvml", "hardware": b.get("gpu_name") or "",
                         "component": "gpu", "timestamp_utc": utc_now(), "note": f"{b['note']}; {note}"})
        if version in fits:
            with meter(gpu) as m:
                fits[version](series, fold, lead, **kw)
            rows += energy_rows(m.result, base, "train", r, gpu, strict_energy)
        parts = []
        for phase, day in (("tune", "tune"), ("forecast", "test")):
            with meter(gpu) as m:
                part = module.VERSIONS[version](series, fold, lead, days=(day,), **kw)
            rows += energy_rows(m.result, base, phase, r, gpu, strict_energy)
            parts.append(part)
        fc = pd.concat(parts, ignore_index=True)
        if list(fc.columns) != FORECAST_COLUMNS:
            raise ValueError(f"{version} returned columns {list(fc.columns)}, not interfaces section 4")
        if first is None:
            first = fc
        else:
            a, b2 = first["point_tokens"].to_numpy(float), fc["point_tokens"].to_numpy(float)
            diff = float(np.max(np.abs(a - b2) / np.maximum(np.abs(a), 1.0)))
            notes.append(f"repeat {r}: max relative point difference vs repeat 1 = {diff:.3g}")
    for n in notes:
        print(f"{version}: {n}")
    return first, rows


# ------------------------------------------------------------------ files

def write_new(path: Path, frame: pd.DataFrame) -> None:
    """Results are append-only: refuse to overwrite an existing file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", newline="", encoding="utf-8") as f:
        frame.to_csv(f, index=False)


def forecast_path(root: Path, version: str, series: str, fold: int, lead: int) -> Path:
    return root / f"results/forecasts/{version}_{series}_fold{fold}_lead{lead}.csv"


def energy_path(root: Path, version: str, series: str, fold: int, lead: int) -> Path:
    return root / f"results/energy/{version}_{series}_fold{fold}_lead{lead}.csv"


def meta_path(forecast_file: Path) -> Path:
    """Provenance record of one forecast file (R68); forecast CSV columns stay as in interfaces section 4."""
    return forecast_file.with_name(forecast_file.name + ".meta.json")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_meta(forecast_file: Path, commit: str, approval: str, debug: bool) -> Path:
    """Record which code commit and approval wrote `forecast_file` (R68). Append-only like the CSV."""
    record = {"code_commit": commit, "approval": approval, "debug": debug, "sha256": _sha256(forecast_file)}
    path = meta_path(forecast_file)
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(record, indent=2) + "\n")
    return path


def check_twin(root: Path, twin: str, series: str, fold: int, lead: int, commit: str, debug: bool) -> str:
    """A 99% version may read its twin's forecasts only if the runner recorded them under the current code (R68).

    Refuses (SystemExit) a twin file with no record, a CSV changed since it was written, a debug twin in a
    non-debug run, or a recorded commit whose tree outside results/ differs from `commit`. Commits that only
    add results are allowed, because results are committed between runs. Returns a note for the energy rows."""
    f = forecast_path(root, twin, series, fold, lead)
    m = meta_path(f)
    if not f.exists() or not m.exists():
        raise SystemExit(f"{twin}'s forecasts {f} have no provenance record {m.name} (R68): the twin must be "
                         "written by this runner at the current code commit; run it again into a clean results/")
    rec = json.loads(m.read_text(encoding="utf-8"))
    if rec.get("sha256") != _sha256(f):
        raise SystemExit(f"{f} changed after the runner wrote it (SHA-256 differs from {m.name}); R68")
    if rec.get("debug") and not debug:
        raise SystemExit(f"{f} comes from a DEBUG run (not a result); a result run cannot use it (R68)")
    tc = str(rec.get("code_commit") or "")
    if tc != commit:
        spec = ["--", "."] + [f":(exclude){x}" for x in simulator.CLEAN_TREE_EXCLUDE]
        diff = subprocess.run(["git", "diff", "--name-only", tc, commit, *spec], cwd=root, text=True,
                              capture_output=True)
        if not tc or diff.returncode != 0 or diff.stdout.strip():
            changed = "; ".join(diff.stdout.split()[:10]) or diff.stderr.strip() or "no commit recorded"
            raise SystemExit(f"{f} was written at commit {tc[:12] or '?'}, whose code, data or params differ "
                             f"from the current commit {commit[:12]} ({changed}); R68: rerun {twin} first")
    return f"twin {twin} from commit {tc[:12]}, approval {rec.get('approval')}"


def plan(versions: list[str]) -> list[tuple[str, list[str]]]:
    """Order of calls: (version to run, versions it produces). control_hod needs no call (naive_yday forecasts).
    If both versions of a SAME_CALL pair are requested, one call of the q99 version produces both. A TWIN_FILE
    version is moved after its exact twin when both are requested, because it reads the twin's file (R40)."""
    ordered = []
    for v in versions:
        twin = TWIN_FILE.get(v)
        if twin in versions and twin not in ordered:
            ordered.append(twin)
        if v not in ordered:
            ordered.append(v)
    out, done = [], set()
    for v in ordered:
        if v in done or v == "control_hod":
            continue
        pair = next(((k, q) for k, q in SAME_CALL.items() if v in (k, q)), None)
        if pair and pair[0] in versions and pair[1] in versions:
            out.append((pair[1], list(pair)))
            done |= set(pair)
        else:
            out.append((v, [v]))
            done.add(v)
    return out


def main(argv=None, root: Path | None = None, modules: dict | None = None, meter=Meter, idle=idle_baseline):
    """Run the plan; on any exit, restore CF_ALLOW_CPU_FOR_GPU_VERSIONS to its earlier value (R100)."""
    previous = os.environ.get(ALLOW_CPU_ENV)
    try:
        return _main(argv, root, modules, meter, idle)
    finally:
        if previous is None:
            os.environ.pop(ALLOW_CPU_ENV, None)
        else:
            os.environ[ALLOW_CPU_ENV] = previous


def _main(argv, root, modules, meter, idle):
    ap = argparse.ArgumentParser(description="Run approved versions end to end (interfaces sections 4-7).")
    ap.add_argument("--series", default="chat")
    ap.add_argument("--fold", type=int, required=True)
    ap.add_argument("--lead", type=int, default=10)
    ap.add_argument("--versions", default=",".join(ALL_VERSIONS))
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--capacity-scale", type=float, default=1.0)
    ap.add_argument("--shortage-target", type=float, default=None,
                    help="margin-search target; default params.yaml shortage_target (0.01). "
                         "0.005 and 0.02 are the trade-off curve points (D67, R85)")
    ap.add_argument("--approval", required=True, help="decision ID that approves this run, e.g. D51")
    ap.add_argument("--allow-cpu-for-gpu-versions", action="store_true",
                    help="debugging only: GPU versions on CPU; their energy rows are then not results. "
                         "Needs --allow-missing-energy too: on CPU there is no NVML (GPU) reading (R34)")
    ap.add_argument("--allow-missing-energy", action="store_true",
                    help="debugging only: write energy files even if NVML or CodeCarbon gave no reading (R27)")
    a = ap.parse_args(argv)
    if a.shortage_target is not None and not 0 < a.shortage_target < 1:   # R96: before any model run or file
        raise SystemExit(f"--shortage-target must be in (0, 1), got {a.shortage_target}")
    root = Path(root or ROOT)
    if root.resolve() != Path(simulator.ROOT).resolve():          # R32: margins and runs.csv use simulator.ROOT
        raise SystemExit(f"runner root {root} differs from simulator.ROOT {simulator.ROOT}; "
                         "tune_margin and simulate would read and write another tree")
    versions = [v.strip() for v in a.versions.split(",") if v.strip()]
    unknown = sorted(set(versions) - set(ALL_VERSIONS))
    if unknown or not versions or a.repeats < 1:
        raise SystemExit(f"Unknown versions {unknown} or bad --repeats")
    if "control_hod" in versions and "naive_yday" not in versions and not forecast_path(
            root, "naive_yday", a.series, a.fold, a.lead).exists():
        raise SystemExit("control_hod needs naive_yday forecasts: run naive_yday first or with it")
    for v in versions:                                            # R40: a 99% version reads its twin's file
        twin = TWIN_FILE.get(v)
        if twin and twin not in versions and not forecast_path(root, twin, a.series, a.fold, a.lead).exists():
            raise SystemExit(f"{v} takes point_tokens from {twin}'s saved forecasts (D52): run {twin} first or with it")

    commit = simulator.code_commit(root)                          # R07: refuse a dirty tree before any work
    note = f"commit {commit[:12]}; approval {a.approval}; {platform.node()}"
    device = None
    if any(v in GPU_VERSIONS for v in versions):
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", CUBLAS_WORKSPACE)   # R33: before torch, any version order
        import torch
        if torch.cuda.is_available():
            device = "cuda"
        elif not a.allow_cpu_for_gpu_versions:
            raise SystemExit("GPU versions need a CUDA GPU (interfaces section 5); none found")
        else:
            device, note = "cpu", note + "; DEBUG: GPU version run on CPU, not a result"
            os.environ[ALLOW_CPU_ENV] = "1"                       # R56: the modules' only CPU path (debug)
    if a.allow_missing_energy:
        note += "; DEBUG: missing energy components allowed, not a result"
    debug = "DEBUG" in note
    for v in versions:                                            # R68: check a twin from an earlier run now
        twin = TWIN_FILE.get(v)
        if twin and twin not in versions:
            check_twin(root, twin, a.series, a.fold, a.lead, commit, debug)

    modules, written, loaded = modules or {}, [], {}
    for call, produced in plan(versions):                         # R81: refuse unregistered versions up front
        loaded[call] = modules.get(MODULE_OF[call]) or load_module(call)
        if call not in getattr(loaded[call], "VERSIONS", {}):     # the call computes every version in `produced`
            raise SystemExit(f"{call} is not registered in src/models/{MODULE_OF[call]}.py (VERSIONS) yet; "
                             "nothing was run or written. Leave it out with --versions (review R81)")
    try:
        for call, produced in plan(versions):
            targets = [forecast_path(root, v, a.series, a.fold, a.lead) for v in produced]
            targets += [energy_path(root, v, a.series, a.fold, a.lead) for v in produced]
            if any(p.exists() for p in targets):
                raise SystemExit(f"Refusing to overwrite results for {produced}: "
                                 f"{[str(p) for p in targets if p.exists()]}")
            mod = loaded[call]
            call_note = note
            if call in TWIN_FILE:                                 # R68: twin written at this code, recorded
                call_note += "; " + check_twin(root, TWIN_FILE[call], a.series, a.fold, a.lead, commit, debug)
            fc, rows = run_group(call, a.series, a.fold, a.lead, a.repeats, call_note, module=mod, meter=meter,
                                 idle=idle, device=device if call in GPU_VERSIONS else None,
                                 strict_energy=not a.allow_missing_energy)
            for v in produced:
                out = fc.copy()
                if not v.endswith("_q99"):
                    out["q99_tokens"] = np.nan
                write_new(forecast_path(root, v, a.series, a.fold, a.lead), out)
                written.append(forecast_path(root, v, a.series, a.fold, a.lead))
                written.append(write_meta(written[-1], commit, a.approval, debug))
                energy = pd.DataFrame([{**row, "version": v} for row in rows], columns=ENERGY_COLUMNS)
                write_new(energy_path(root, v, a.series, a.fold, a.lead), energy)
                written.append(energy_path(root, v, a.series, a.fold, a.lead))
                print(f"{v}: forecasts and {len(energy)} energy rows written")
    except MissingEnergy:                                          # R34: say what an earlier version left behind
        print("Energy check failed. Files already written (runs.csv has no rows for them): "
              + (", ".join(str(p) for p in written) or "none"))
        raise

    for v in versions:                                            # margins from the tune day only (T5)
        margin = simulator.tune_margin(a.series, a.fold, v, a.lead, margin_mode(v), a.capacity_scale,
                                       a.shortage_target)                          # D52, R45; D67, R85
        row = simulator.simulate(a.series, a.fold, v, a.lead, margin, a.capacity_scale, a.shortage_target)
        print(f"{v}: runs.csv row {row['run_id']} written")
    print("Commit results/ now (contract checkpoint: one (module, fold) at a time).")


if __name__ == "__main__":
    main()
