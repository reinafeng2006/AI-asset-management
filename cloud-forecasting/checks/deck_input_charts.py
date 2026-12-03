"""What this file is for: draws the input and problem charts for the final talk deck (slide 4, Azure chat demand over the
week with the two like test days marked; slide 6, the hourly carbon-intensity profiles of ERCOT and PJM; slide 2, servers busy vs servers kept on at 90% and 99% on 15 May, to show the problem), asked for by
Reina on 3 Dec 2026. Slides 4 and 6 use input data only; slide 2 uses two checked fold-1 runs. Colours match the deck (ERCOT #d10f58, PJM #2f5fd0).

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


def problem(out):
    """Slide 2: idle servers hour by hour on one real day (LightGBM, Azure chat, 15 May, scale 0.1), for the runs
    tuned for 90% and 99%. Read from results/runs_shaped_hourly.csv (spare_server_hours = idle servers on average
    over the hour). Colours checked with the dataviz validator (teal #2a9d8f vs deck red #d10f58: all checks pass)."""
    h = pd.read_csv(ROOT / "results/runs_shaped_hourly.csv")
    h = h[h.clock == "utc"].copy()
    h["hour_start"] = pd.to_datetime(h.hour_start, utc=True)
    runs = {"90%": "lgbm_chat_f1_L10_c0.1_t0.1_pct", "99%": "lgbm_chat_f1_L10_c0.1_t0.01_pct"}
    d = {k: h[h.run_id == v].sort_values("hour_start").reset_index(drop=True) for k, v in runs.items()}
    kwh = {k: v.spare_server_hours.sum() * 1.86 for k, v in d.items()}
    col = {"90%": "#2a9d8f", "99%": "#d10f58"}
    plt.rcParams.update({"font.size": 20})
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
    for k in ("99%", "90%"):
        x, y = d[k].hour_start.dt.hour, d[k].spare_server_hours
        ax.fill_between(x, 0, y, step="mid", color=col[k], alpha=0.85 if k == "90%" else 0.35, lw=0)
        ax.step(x, y, where="mid", color=col[k], lw=2.5, label=f"aiming for {k}")
    y99, y90 = d["99%"].spare_server_hours, d["90%"].spare_server_hours
    ax.text(11.5, y99.max() * 1.04, f"Aiming for 99%: {kwh['99%']:.0f} kWh of idle electricity",
            ha="center", va="bottom", fontsize=19, color=INK, fontweight="bold")
    ax.text(11.5, y90.mean() * 0.45, f"Aiming for 90%: {kwh['90%']:.0f} kWh",
            ha="center", va="center", fontsize=19, color="white", fontweight="bold")
    ax.set_xlim(-0.5, 23.5)
    ax.set_xticks([0, 6, 12, 18, 23])
    ax.set_ylim(0, y99.max() * 1.25)
    ax.set_xlabel("Hour of 15 May 2024 (UTC)")
    ax.set_ylabel("Idle servers left on")
    ax.legend(frameon=False, loc="upper right", fontsize=15, ncol=2, bbox_to_anchor=(1.0, 1.13))
    style(ax)
    fig.tight_layout()
    fig.savefig(out / "slide2-idle-servers.png", facecolor="white")
    plt.rcParams.update({"font.size": 15})
    print("idle kWh from hourly file:", {k: round(v, 1) for k, v in kwh.items()})


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    demand(out)
    carbon(out)
    problem(out)
