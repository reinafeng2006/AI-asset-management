"""What this file is for: builds the figure for the talk's data page (sprint task D8, page 4 of the 3 Dec outline)
from input demand only: Azure chat's week with the like-day verdict per fold, and BurstGPT's daily demand by log
type, showing why only conversation traffic has like days. No simulation output is read. New (30 Nov 2026, David's AI).

Run from cloud-forecasting/:  python meetings/figures/demand_slide.py   (writes meetings/figures/demand-data-slide.png)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

CF = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "demand-data-slide.png"
LIKE = {1: "like", 2: "like", 3: "unlike (r 0.89)", 4: "unlike (Fri→Sat)"}   # v0.6 §5.1.2, chat folds


def main():
    chat = pd.read_csv(CF / "data/processed/chat_5min.csv", parse_dates=["interval_start_utc"])
    hourly = chat.set_index("interval_start_utc")["demand_tokens"].resample("1h").sum() / 1e9
    allb = pd.read_csv(CF / "data/burstgpt/all/burstgpt_5min.csv")["demand_tokens"].to_numpy()
    conv = pd.read_csv(CF / "data/burstgpt/conversation/burstgpt_conv_5min.csv")["demand_tokens"].to_numpy()
    days = 56
    a_day = allb[: days * 288].reshape(days, 288).sum(1) / 1e6
    c_day = conv[: days * 288].reshape(days, 288).sum(1) / 1e6
    like_conv = pd.read_csv(CF / "data/burstgpt/conversation/like_days.csv")
    like_conv = like_conv[(like_conv["like"]) & (like_conv["test_day"] < days)]["test_day"].tolist()

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7.5))
    ax1.plot(hourly.index, hourly.to_numpy(), color="#1f4e79", lw=1.6)
    for fold, verdict in LIKE.items():
        test = pd.Timestamp("2024-05-14") + pd.Timedelta(days=fold)
        ax1.axvspan(test, test + pd.Timedelta(days=1), color="#2e7d32" if verdict == "like" else "#bdbdbd",
                    alpha=0.18, lw=0)
        ax1.text(test + pd.Timedelta(hours=12), hourly.max() * 1.02, f"test day {fold}\n{verdict}",
                 ha="center", va="bottom", fontsize=9)
    ax1.set_ylim(0, hourly.max() * 1.25)
    ax1.set_ylabel("weighted tokens per hour (billions)")
    ax1.set_title("Azure chat, 12–18 May 2024 (UTC): only test days 1 and 2 look like the day before")
    ax1.spines[["top", "right"]].set_visible(False)

    x = np.arange(days)
    ax2.bar(x, a_day, color="#bdbdbd", label="all traffic (88% API calls)")
    ax2.bar(x, c_day, color="#1f4e79", label="conversation only")
    for d in like_conv:
        ax2.annotate("", xy=(d, c_day[d]), xytext=(d, c_day[d] + a_day.max() * 0.12),
                     arrowprops=dict(arrowstyle="->", color="#2e7d32"))
    ax2.axvline(27.5, color="black", lw=1, ls="--")
    ax2.text(13.5, a_day.max() * 1.02, "training days 0–27", ha="center", fontsize=9)
    ax2.text(41.5, a_day.max() * 1.02, "test days (arrows: like days, conversation only)", ha="center", fontsize=9)
    ax2.set_ylim(0, a_day.max() * 1.15)
    ax2.set_xlabel("trace day (BurstGPT, 121 days; first 56 shown)")
    ax2.set_ylabel("weighted tokens per day (millions)")
    ax2.set_title("BurstGPT: API traffic swings day to day; conversation traffic has a stable daily shape")
    ax2.legend(frameon=False, loc="upper left")
    ax2.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT, dpi=150)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
