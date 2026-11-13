"""What this file is for: the one-cell check (review R22) that the pinned requirements.txt installs and imports
on the Colab T4 runtime every reported run uses, and that the GPU, NVML and CodeCarbon work there. New (review
round 2, 12 Nov, David's AI): written for a person to run; it trains and forecasts nothing, so it needs no
run approval. Paste the output into data/README.md, "Colab environment check". New (13 Nov, relay leg 10, R74):
the setup below removes Colab's preinstalled torchvision and torchaudio, which break `import chronos` under
torch 2.8.0.

In a fresh Colab T4 GPU runtime, from the repository root:
    !pip install -q -r cloud-forecasting/requirements.txt
    !pip uninstall -y torchvision torchaudio
    (then restart the session: Runtime > Restart session, and run the next line)
    !python cloud-forecasting/data/colab_env_check.py
"""
import importlib
import platform
import sys

PINS = {"numpy": "2.2.6", "pandas": "2.2.3", "statsforecast": "2.0.3", "lightgbm": "4.6.0", "torch": "2.8.0",
        "chronos": "2.3.2", "codecarbon": "3.0.7", "yaml": "6.0.3", "transformers": "4.57.1",
        "accelerate": "1.11.0"}

print(f"python {sys.version.split()[0]} on {platform.platform()}")
ok = True
for name, pin in PINS.items():
    try:
        version = getattr(importlib.import_module(name), "__version__", "?")
    except Exception as exc:                                   # noqa: BLE001 - reported
        version, ok = f"IMPORT FAILED: {exc}", False
    match = str(version).split("+")[0] == pin
    ok &= match
    print(f"{name:14s} {version:24s} pin {pin} {'ok' if match else 'MISMATCH'}")

import torch                                                    # noqa: E402
print("cuda available:", torch.cuda.is_available(), "| torch CUDA build:", torch.version.cuda)
if torch.cuda.is_available():
    print("gpu:", torch.cuda.get_device_name(0))
    x = torch.randn(1024, 1024, device="cuda")
    print("cuda matmul ok:", bool(torch.isfinite(x @ x).all()))
else:
    ok = False
try:
    import pynvml
    pynvml.nvmlInit()
    h = pynvml.nvmlDeviceGetHandleByIndex(0)
    print("nvml power now (W):", pynvml.nvmlDeviceGetPowerUsage(h) / 1000)
except Exception as exc:                                       # noqa: BLE001
    print("NVML FAILED:", exc)
    ok = False
try:
    import time
    from codecarbon import OfflineEmissionsTracker
    cc = OfflineEmissionsTracker(country_iso_code="USA", log_level="warning", save_to_file=False)
    cc.start()
    time.sleep(10)
    cc.stop()
    e = cc.final_emissions_data
    print(f"codecarbon 10 s: cpu {e.cpu_energy:.3g} kWh, ram {e.ram_energy:.3g} kWh, "
          f"cpu {cc._conf.get('cpu_model')} x{cc._conf.get('cpu_count')} threads "
          "(read the CPU tracking mode in the log lines above: review R13)")
except Exception as exc:                                       # noqa: BLE001
    print("CODECARBON FAILED:", exc)
    ok = False
print("RESULT:", "all checks passed" if ok else "SOMETHING FAILED, see above")
