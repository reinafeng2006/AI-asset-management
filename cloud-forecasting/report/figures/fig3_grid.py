"""What this file is for: Figure 3 of the final report: average carbon intensity by local hour on a typical May 2024
weekday for ERCOT and PJM (data/carbon/profiles.csv, built from EIA-930 and EIA 2023 factors, checked 30 Nov 2026),
with each grid's 6 dirtiest hours marked. Run from cloud-forecasting/: python report/figures/fig3_grid.py
(Reina's AI, 11 Dec 2026)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

d = pd.read_csv("data/carbon/profiles.csv")
d = d[d.day_type == "weekday"]
COL = {"ERCOT": "#257de0", "PJM": "#f47230"}
INK, MUTED, GRID = "#191919", "#666666", "#e3e3e3"
plt.rcParams.update({"font.size": 8, "axes.edgecolor": GRID, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "font.family": "serif"})
fig, ax = plt.subplots(figsize=(3.33, 2.1))
for g in ("ERCOT", "PJM"):
    x = d[d.grid == g].sort_values("local_hour")
    ax.plot(x.local_hour, x.kg_per_mwh, color=COL[g], lw=2)
    top = x.nlargest(6, "kg_per_mwh")
    ax.scatter(top.local_hour, top.kg_per_mwh, s=16, color=COL[g], edgecolor="white", lw=0.8, zorder=3)
    ax.text(23.3, x.kg_per_mwh.iloc[-1], g, color=INK, va="center", fontsize=8)
ax.set_xlim(0, 25.5); ax.set_xticks([0, 6, 12, 18, 23])
ax.set_xlabel("Local hour (weekday, May 2024)"); ax.set_ylabel("kg CO$_2$ per MWh")
ax.grid(color=GRID, lw=0.6); ax.set_axisbelow(True)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
fig.tight_layout()
fig.savefig("report/figures/fig3_grid.pdf"); fig.savefig("report/figures/fig3_grid.png", dpi=200)
print(d.groupby("grid").kg_per_mwh.agg(["min", "max", "mean"]).round(0))
