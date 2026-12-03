"""What this file is for: draws the two input-data charts for the final talk deck (slide 4, Azure chat demand over the
week with the two like test days marked; slide 6, the hourly carbon-intensity profiles of ERCOT and PJM), asked for by
Reina on 3 Dec 2026. Input data only, no results; colours match the deck (ERCOT #d10f58, PJM #2f5fd0).

python checks/deck_input_charts.py OUT_DIR
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, GRID = "#17233f", "#64708a", "#dde3ee"
GRIDC = {"ERCOT": "#d10f58", "PJM": "#2f5fd0"}
NAME = {"ERCOT": "ERCOT (Texas)", "PJM": "PJM (Mid-Atlantic)"}

plt.rcParams.update({"font.size": 15, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK})


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)


def demand(out):
    d = pd.read_csv(ROOT / "data/processed/chat_5min.csv", parse_dates=["interval_start_utc"])
    t, y = d.interval_start_utc, d.demand_tokens / 1e6
    fig, ax = plt.subplots(figsize=(17, 3.5), dpi=200)
    for day in ("2024-05-15", "2024-05-16"):
        a = pd.Timestamp(day, tz="UTC")
        ax.axvspan(a, a + pd.Timedelta(days=1), color="#eef1f7", lw=0)
    ax.plot(t, y, color=INK, lw=1.4)
    ax.text(pd.Timestamp("2024-05-16", tz="UTC"), y.max() * 1.02, "like test days: 15 and 16 May (UTC)",
            ha="center", va="bottom", color=MUTED, fontsize=14)
    ax.set_ylabel("Weighted tokens\nper 5 min (millions)")
    ax.set_ylim(0, y.max() * 1.15)
    ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%a %d May"))
    style(ax)
    fig.tight_layout()
    fig.savefig(out / "slide4-azure-chat-demand.png", facecolor="white")


def carbon(out):
    p = pd.read_csv(ROOT / "data/carbon/profiles.csv")
    lo, hi = p.kg_per_mwh.min() * 0.95, p.kg_per_mwh.max() * 1.03
    for g in ("ERCOT", "PJM"):
        fig, ax = plt.subplots(figsize=(7.5, 3.0), dpi=200)
        wk = p[(p.grid == g) & (p.day_type == "weekday")].sort_values("local_hour")
        nw = p[(p.grid == g) & (p.day_type == "nonweekday")].sort_values("local_hour")
        dirty = wk.nlargest(6, "kg_per_mwh").local_hour
        for h in dirty:
            ax.axvspan(h - 0.5, h + 0.5, color="#eef1f7", lw=0)
        ax.plot(wk.local_hour, wk.kg_per_mwh, color=GRIDC[g], lw=2.2, label="weekday")
        ax.plot(nw.local_hour, nw.kg_per_mwh, color=GRIDC[g], lw=1.6, ls="--", label="other days")
        ax.axhline(wk.kg_per_mwh.mean(), color=MUTED, lw=1, ls=":",
                   label=f"weekday mean {wk.kg_per_mwh.mean():.0f}")
        ax.set_ylim(lo, hi)
        ax.set_xlim(-0.5, 23.5)
        ax.set_xticks([0, 6, 12, 18, 23])
        ax.set_xlabel("Local hour (shaded: 6 dirtiest weekday hours)")
        ax.set_ylabel("kg CO₂ / MWh")
        ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=12, ncol=3)
        style(ax)
        fig.tight_layout()
        fig.savefig(out / f"slide6-intensity-{g.lower()}.png", facecolor="white")


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    demand(out)
    carbon(out)
