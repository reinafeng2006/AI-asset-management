"""What this file is for: Figure 4 of the final report: in the demand-shift exploration (D111-D113), the change in
idle carbon at 99% reliability against the share of the day's demand actually moved, one point per scenario
(policy x share x wait x grid), Azure chat and BurstGPT side by side. Reads only the verified analysis files
(results/exploration/shift_v2/analysis_summary.csv and analysis_params.csv, checked 11 Dec 2026).
Run from cloud-forecasting/: python report/figures/fig4_shift.py  (Reina's AI, 11 Dec 2026)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

D = "results/exploration/shift_v2/"
s = pd.read_csv(D + "analysis_summary.csv")
p = pd.read_csv(D + "analysis_params.csv")
s = s[s.reliability == 0.99]
m = p.groupby(["series", "scenario"]).moved_share_of_day.mean().reset_index()
d = s.merge(m, on=["series", "scenario"])

COL = {"P1": "#257de0", "P2": "#f47230", "P3": "#00b894"}       # validated categorical slots 1-3
NAME = {"P1": "P1 busiest", "P2": "P2 dirtiest", "P3": "P3 busy x dirty"}
MK = {"ERCOT": "o", "PJM": "^"}
INK, MUTED, GRID = "#191919", "#666666", "#e3e3e3"
plt.rcParams.update({"font.size": 8, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "font.family": "serif"})
fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.5), sharey=True)
for ax, (ser, title) in zip(axes, [("chat", "Steady chatbot (Azure chat, 2 like days)"),
                                   ("burstgpt_conv", "Bursty chatbot (BurstGPT, 4 like days)")]):
    x = d[d.series == ser]
    for pol in ("P1", "P2", "P3"):
        for g in ("ERCOT", "PJM"):
            y = x[(x.policy == pol) & (x.grid == g)]
            ax.scatter(100 * y.moved_share_of_day, y.pct_d_kg_co2, s=34, marker=MK[g],
                       facecolor=COL[pol] if g == "ERCOT" else "white", edgecolor=COL[pol], linewidth=1.4, zorder=3)
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_title(title, fontsize=8.5, color=INK, loc="left")
    ax.set_xlabel("Share of the day's demand moved (%)")
    ax.grid(color=GRID, lw=0.6); ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
axes[0].set_ylabel("Change in idle carbon at 99% (%)")
h = [plt.Line2D([], [], marker="o", ls="", color=COL[k], label=NAME[k], markersize=6) for k in COL]
h += [plt.Line2D([], [], marker="o", ls="", markerfacecolor=MUTED, markeredgecolor=MUTED, label="ERCOT (filled)", markersize=6),
      plt.Line2D([], [], marker="^", ls="", markerfacecolor="white", markeredgecolor=MUTED, label="PJM (open)", markersize=6)]
fig.legend(handles=h, loc="lower center", ncol=5, frameon=False, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.1, 1, 1))
fig.savefig("report/figures/fig4_shift.pdf")
fig.savefig("report/figures/fig4_shift.png", dpi=200)
print("points:", len(d), "| ok at 99%:", int(d.pct_d_kg_co2.notna().sum()))
