"""What this file is for: slide 7 mini chart: how a level is read (metric M4). The five LightGBM runs on 15 May (Azure
chat, scale 0.1) are plotted at the reliability they achieved, and 95% and 99% are read on the straight line between
the two runs around them, as src/f1_analysis.py does (278.7 and 406.1 kWh). Committed results only.
Run from cloud-forecasting/: python checks/deck_charts_3dec/s7.py OUT.png (Reina's AI, 3 Dec 2026; to be checked by David)."""
import sys,pandas as pd,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTED,GRID="#17233f","#64708a","#dde3ee"
plt.rcParams.update({"font.size":17,"axes.edgecolor":GRID,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED,"text.color":INK})
r=pd.read_csv('results/runs_shaped.csv')
r=r[(r.run_id.str.startswith('lgbm_chat_f1_L10_c0.1_'))&(r.margin_mode=='pct')].copy()
r['R']=100*(1-r.short_minute_pct); r=r.sort_values('R').drop_duplicates('R')
l=pd.read_csv('results/f1_shaped/levels_azure_chat_c0.1.csv'); l=l[(l.version=='lgbm')&(l.fold==1)&l.idle_kwh.notna()]
fig,ax=plt.subplots(figsize=(6.4,4.6),dpi=220)
ax.plot(r.R,r.idle_kwh,color=MUTED,lw=1.5,zorder=1)
ax.scatter(r.R,r.idle_kwh,s=70,color=INK,zorder=3,label='a run (what it achieved)')
first=True
for _,x in l.iterrows():
    L=100*x.reliability
    ax.vlines(L,150,x.idle_kwh,color='#d10f58',ls=':',lw=1.6)
    ax.scatter([L],[x.idle_kwh],s=130,marker='D',color='#d10f58',zorder=4,label='read at the level' if first else None); first=False
    ax.text(L-0.25,x.idle_kwh+14,f"{x.idle_kwh:.0f}",ha='right',color='#d10f58',fontsize=16,fontweight='bold')
ax.set_xlim(89,100.4); ax.set_ylim(150,600)
ax.set_xticks([90,95,99]); ax.set_xticklabels(['90%','95%','99%'])
ax.set_ylabel('Idle kWh a day'); ax.set_xlabel('Reliability reached, 15 May')
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.grid(axis='y',color=GRID); ax.set_axisbelow(True)
ax.legend(frameon=False,loc='upper left',fontsize=14)
fig.savefig(sys.argv[1],bbox_inches='tight')
