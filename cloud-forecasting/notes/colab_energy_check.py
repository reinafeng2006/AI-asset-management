"""What this file is for: a 5-minute Colab check (checklist item 11) that records which energy numbers are
measured and which are only estimated on the GPU runtime Colab assigns.

How to run (Colab, GPU runtime):
    !pip install -q codecarbon pynvml
    !python -u colab_energy_check.py
Paste the printed summary into data-review-checklist.md item 11 and keep the CSV it writes.
"""
import csv, datetime, subprocess, threading, time

import pynvml

pynvml.nvmlInit()
h = pynvml.nvmlDeviceGetHandleByIndex(0)
name = pynvml.nvmlDeviceGetName(h)
name = name.decode() if isinstance(name, bytes) else name
limit_w = pynvml.nvmlDeviceGetEnforcedPowerLimit(h) / 1000
driver = pynvml.nvmlSystemGetDriverVersion()
print(f"GPU: {name} | power limit {limit_w:.0f} W | driver {driver}")


def sample(seconds, out):
    t_end = time.time() + seconds
    while time.time() < t_end:
        out.append((time.time(), pynvml.nvmlDeviceGetPowerUsage(h) / 1000))  # watts, from the GPU sensor
        time.sleep(0.5)


def kwh(samples):
    e = sum((t2 - t1) * (p1 + p2) / 2 for (t1, p1), (t2, p2) in zip(samples, samples[1:]))
    return e / 3.6e6


idle = []
sample(60, idle)
print(f"Idle 60 s: mean {sum(p for _, p in idle) / len(idle):.1f} W, {kwh(idle):.6f} kWh")

import torch  # load test: matrix multiplies on the GPU
load = []
th = threading.Thread(target=sample, args=(60, load))
th.start()
x = torch.randn(8192, 8192, device="cuda")
t0 = time.time()
while time.time() - t0 < 58:
    y = x @ x
    torch.cuda.synchronize()  # wait for each multiply, so the queue cannot run on past 60 s
torch.cuda.synchronize()
th.join()
print(f"Load 60 s: mean {sum(p for _, p in load) / len(load):.1f} W, {kwh(load):.6f} kWh")

from codecarbon import OfflineEmissionsTracker  # see what CodeCarbon says it measures
tr = OfflineEmissionsTracker(country_iso_code="USA", log_level="info", save_to_file=False)
tr.start(); time.sleep(20); tr.stop()
d = tr.final_emissions_data
print(f"CodeCarbon 20 s: gpu {d.gpu_energy:.6f} kWh, cpu {d.cpu_energy:.6f} kWh, ram {d.ram_energy:.6f} kWh")
print("Read CodeCarbon's log lines above: 'RAPL' = CPU measured; 'TDP' or 'constant' = CPU estimated; RAM is always estimated.")

stamp = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
with open(f"colab_check_{stamp}.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["phase", "seconds", "kwh", "method", "hardware"])
    w.writerow(["idle_baseline", 60, kwh(idle), "measured", f"{name}|gpu"])
    w.writerow(["load_test", 60, kwh(load), "measured", f"{name}|gpu"])
print(f"Wrote colab_check_{stamp}.csv")
print(subprocess.run(["nvidia-smi"], capture_output=True, text=True).stdout)
