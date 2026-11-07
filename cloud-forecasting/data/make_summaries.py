"""Sum the raw Azure traces into per-minute and per-5-minute demand series.

Usage: python cloud-forecasting/data/make_summaries.py  (after fetch_data.sh)
Output: summaries/{conv,code}_{1min,5min}.csv with columns
  interval_start_utc, requests, input_tokens, output_tokens
Intervals with no requests are kept as zeros.
"""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent
FILES = {"conv": "AzureLLMInferenceTrace_conv_1week.csv",
         "code": "AzureLLMInferenceTrace_code_1week.csv"}
(HERE / "summaries").mkdir(exist_ok=True)
for name, f in FILES.items():
    d = pd.read_csv(HERE / "raw" / f, header=0, names=["t", "input_tokens", "output_tokens"],
                    dtype={"input_tokens": "int64", "output_tokens": "int64"})
    d["t"] = pd.to_datetime(d["t"].str[:19])  # timestamps are UTC
    d["requests"] = 1
    g = d.set_index("t")[["requests", "input_tokens", "output_tokens"]]
    for rule, tag in [("1min", "1min"), ("5min", "5min")]:
        s = g.resample(rule).sum()
        s.index.name = "interval_start_utc"
        s.to_csv(HERE / "summaries" / f"{name}_{tag}.csv")
        print(name, tag, len(s), "intervals,", int(s.requests.sum()), "requests")
