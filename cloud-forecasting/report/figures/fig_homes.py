"""What this file is for: the report's "homes" figure, which shows the steady chatbot's idle electricity per day at
90, 95 and 99% reliability as average US homes' daily electricity use, so readers can feel the size of the waste.
Reads only the verified LightGBM like-day rows of results/f1_shaped/levels_azure_chat_c0.1.csv; the home figure is
EIA's 10,791 kWh a year per residential customer (2022, EIA FAQ id=97, read 11 Dec 2026). Run from cloud-forecasting/:
python report/figures/fig_homes.py   (Reina's AI, 11 Dec 2026)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import pandas as pd

HOME_KWH_DAY = 10791 / 365  # EIA: average US residential customer, 2022
d = pd.read_csv("results/f1_shaped/levels_azure_chat_c0.1.csv")
d = d[(d.version == "lgbm") & d.in_main_result & d.like_day & d.status.isin(["exact", "interpolated"])]
lv = d.groupby("reliability").idle_kwh.mean().loc[[0.90, 0.95, 0.99]]

BLUE, PALE, INK, INK2 = "#257de0", "#d6e6f8", "#1f1d1a", "#5b574f"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8})
fig, ax = plt.subplots(figsize=(3.4, 1.15), dpi=300)

def house(x, y, frac, w=0.82, h=0.78):
    """One house icon at (x, y); the part beyond `frac` of its width is pale (a partial home)."""
    for color, clip in [(PALE, 1.0), (BLUE, frac)]:
        if clip <= 0:
            continue
        roof = Polygon([[x - w * 0.02, y + h * 0.52], [x + w / 2, y + h], [x + w * 1.02, y + h * 0.52]], closed=True, fc=color, ec="none")
        body = Rectangle((x + w * 0.1, y), w * 0.8, h * 0.54, fc=color, ec="none")
        cl = Rectangle((x, y - 0.1), w * clip, h + 0.2, transform=ax.transData)
        door = Rectangle((x + w * 0.42, y), w * 0.16, h * 0.3, fc="white", ec="none")
        for p in (roof, body, door):
            ax.add_patch(p)
            p.set_clip_path(cl)

rows = list(lv.items())
for i, (r, kwh) in enumerate(rows):
    y = (len(rows) - 1 - i) * 1.2
    homes = kwh / HOME_KWH_DAY
    for k in range(int(homes) + 1):
        house(k, y, min(1.0, homes - k))
    ax.text(-0.3, y + 0.38, f"{r * 100:.0f}%", ha="right", va="center", fontsize=8.5, fontweight="bold", color=INK)
    ax.text(int(homes) + 1.2, y + 0.38, f"{kwh:,.0f} kWh ≈ {homes:.1f} homes", ha="left", va="center",
            fontsize=6.5, color=INK2)

ax.set_xlim(-1.6, 21.8)
ax.set_ylim(-0.1, (len(rows) - 1) * 1.2 + 0.9)
ax.set_aspect("equal")
ax.axis("off")
fig.tight_layout(pad=0.2)
fig.savefig("report/figures/fig_homes.pdf", bbox_inches="tight", pad_inches=0.02)
fig.savefig("report/figures/fig_homes.png", bbox_inches="tight", pad_inches=0.02)
print({f"{r:.2f}": round(v, 1) for r, v in lv.items()}, "homes:", {f"{r:.2f}": round(v / HOME_KWH_DAY, 2) for r, v in lv.items()})
