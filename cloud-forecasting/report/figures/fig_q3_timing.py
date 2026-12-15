"""What this file is for: the report's figure for question 3 (when does the carbon land): the extra carbon of the
95 -> 99% step for the steady chatbot (Azure chat, LightGBM, scale 0.1, like days 15 and 16 May 2024), by local hour
on each grid, with the grid's six dirtiest hours marked. It only plots checked outputs: hourly idle kWh of the runs
tuned for the two targets (results/runs_shaped_hourly.csv) times the hour's intensity (src/f1_analysis.hour_intensity
on data/carbon/profiles.csv), the same inputs as the dirtiest-share metric. Prints each day's dirtiest share so it can
be compared with results/f1_shaped/dirtiest_share_azure_chat_c0.1.csv.
Run from cloud-forecasting/: python report/figures/fig_q3_timing.py  (Reina's AI, 11 Dec 2026)."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
sys.path.insert(0, ".")
from src.f1_analysis import hour_intensity, _azure_local, UTC_OFFSET

h = pd.read_csv("results/runs_shaped_hourly.csv")
prof = pd.read_csv("data/carbon/profiles.csv")
COL = {"ERCOT": "#257de0", "PJM": "#f47230"}
LIGHT = {"ERCOT": "#b9d6f6", "PJM": "#fbcfae"}
INK, MUTED, GRID = "#191919", "#666666", "#e3e3e3"
plt.rcParams.update({"font.size": 8, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "font.family": "serif"})
fig, axes = plt.subplots(2, 1, figsize=(3.33, 3.1), sharex=True)
for ax, g in zip(axes, ("ERCOT", "PJM")):
    per_day, shares = [], []
    for fold in (1, 2):
        lo = h[h.run_id == f"lgbm_chat_f{fold}_L10_c0.1_t0.05_pct"].reset_index(drop=True)
        hi = h[h.run_id == f"lgbm_chat_f{fold}_L10_c0.1_t0.01_pct"].reset_index(drop=True)
        assert len(lo) == len(hi) == 24 and (lo.hour_start == hi.hour_start).all()
        inten = hour_intensity(hi, prof, g)
        dk = (hi.idle_kwh - lo.idle_kwh) / 1000 * inten
        hours = [_azure_local(s, UTC_OFFSET[g])[0] for s in hi.hour_start]
        s = pd.Series(dk.values, index=hours).sort_index()
        prof_day = pd.Series(inten.values, index=hours).sort_index()
        dirty = prof_day.nlargest(6).index
        shares.append(s[dirty].sum() / s.sum())
        per_day.append(s)
    m = pd.concat(per_day, axis=1).mean(axis=1)
    cols = [COL[g] if hr in dirty else LIGHT[g] for hr in m.index]
    ax.bar(m.index, m.values, color=cols, width=0.8)
    flat = {"ERCOT": 27.8, "PJM": 26.3}[g]
    ax.set_title(f"{g}: {100*sum(shares)/2:.0f}% in the 6 dirtiest hours (dark); even spread {flat}%",
                 loc="left", fontsize=7, color=INK, pad=3)
    ax.set_ylabel("kg CO$_2$")
    ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    print(g, "dirtiest share per day:", [round(x, 4) for x in shares], "dirty hours:", sorted(dirty))
axes[1].set_xticks([0, 6, 12, 18, 23]); axes[1].set_xlabel("Local hour (each grid's own time zone)")
fig.tight_layout(pad=0.4)
fig.savefig("report/figures/fig_q3_timing.pdf", bbox_inches="tight"); fig.savefig("report/figures/fig_q3_timing.png", dpi=200, bbox_inches="tight")
