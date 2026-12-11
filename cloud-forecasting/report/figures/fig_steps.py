"""What this file is for: the report's step-cost figure: idle electricity per percentage point of reliability for
each step up (LightGBM, like days), steady chatbot (Azure chat) and bursty chatbot (BurstGPT) in separate panels,
one dot per test day and a bar for the mean. Reads only the checked step files results/f1_shaped/steps_*.csv
(status "ok" rows). Run from cloud-forecasting/: python report/figures/fig_steps.py  (Reina's AI, 10 Dec 2026 CST)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

F = {"Steady (Azure chat)": "results/f1_shaped/steps_azure_chat_c0.1.csv",
     "Bursty (BurstGPT)": "results/f1_shaped/steps_burstgpt_burstgpt_conv_c4.561e-05.csv"}
BAR, DOT, INK, MUTED, GRID = "#9cc3f0", "#257de0", "#191919", "#666666", "#e3e3e3"
plt.rcParams.update({"font.size": 8, "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "xtick.color": MUTED,
                     "ytick.color": MUTED, "text.color": INK, "font.family": "serif"})
fig, axes = plt.subplots(1, 2, figsize=(3.33, 2.2), gridspec_kw={"width_ratios": [2, 3]})
lab = {(0.9, 0.95): "90→95", (0.95, 0.99): "95→99", (0.99, 0.999): "99→99.9"}
for ax, (title, f) in zip(axes, F.items()):
    d = pd.read_csv(f)
    d = d[(d.version == "lgbm") & (d.like_day == True) & (d.status == "ok")]
    steps = [k for k in lab if ((d["from"] == k[0]) & (d["to"] == k[1])).any()]
    for i, k in enumerate(steps):
        v = d[(d["from"] == k[0]) & (d["to"] == k[1])].d_idle_kwh_per_point
        ax.bar(i, v.mean(), width=0.6, color=BAR, edgecolor="white", linewidth=1)
        ax.scatter([i] * len(v), v, s=14, color=DOT, edgecolor="white", linewidth=0.6, zorder=3)
        ax.text(i, v.max() * 1.04, f"{v.mean():,.0f}", ha="center", va="bottom", fontsize=7, color=INK)
        print(title, lab[k], "days", len(v), "mean", round(v.mean(), 1), "range", round(v.min(), 1), round(v.max(), 1))
    ax.set_xticks(range(len(steps))); ax.set_xticklabels([lab[k] for k in steps])
    ax.set_title(title, fontsize=7.5, loc="left", color=INK)
    ax.set_ylim(0, ax.get_ylim()[1] * 1.12)
    ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
axes[0].set_ylabel("Idle kWh per point of reliability")
fig.supxlabel("Step up in reliability (%)", fontsize=8, color=MUTED, y=0.03)
fig.tight_layout()
fig.savefig("report/figures/fig_steps.pdf"); fig.savefig("report/figures/fig_steps.png", dpi=200)
