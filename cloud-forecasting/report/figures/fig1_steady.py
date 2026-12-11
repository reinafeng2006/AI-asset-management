"""What this file is for: Figure 1 of the final report, slide 2 (checks/deck_charts_3dec/s2.py) redrawn for one ACM
column (3.33 in wide, 8-9 pt serif, vector PDF): two hours of 15 May (Azure chat, fold 1, LightGBM, scale 0.1), real
minute demand in servers against servers on for the checked 90% (c=0.072) and 99% (c=0.162) runs, recomputed with the
unchanged simulator.interval_metrics. Only size, font sizes, line and marker sizes, x-axis room and label places for
the direct labels, and output format
differ from s2.py; data, computation and the printed numbers are unchanged (prints 27 3 144 8: short minutes in the
window at 90 and 99%, then for the whole day, as s2.py; the day's 144 and 8 match s2.py's docstring).
Run from cloud-forecasting/: python report/figures/fig1_steady.py report/figures/fig1_steady.pdf
(David's AI session, 11 Dec 2026)."""
import sys,numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'.')
from src import simulator
p=simulator._params(); cap=p['capacity']*0.1
days,five,minutes,fc,ch=simulator._day_inputs('chat',1,'lgbm',10,'test_day',p)
f=fc[ch].to_numpy()
INK,MUTED,GRID="#17233f","#64708a","#dde3ee"
col={'90':"#2a9d8f",'99':"#d10f58"}
# report size: 8 pt serif, as figures 3-4 (was font.size 20 on a 13 x 8 in slide)
plt.rcParams.update({"font.size":8,"font.family":"serif","pdf.fonttype":42,"axes.edgecolor":GRID,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED,"text.color":INK})
M={k:simulator.interval_metrics(f,minutes,c*f,cap,p['idle_kw']) for k,c in [('90',0.072),('99',0.162)]}
need=(minutes/(cap*60)).ravel()
t=np.arange(len(need))/60.0
a,b=22*60,24*60
fig,ax=plt.subplots(figsize=(3.33,2.5))
tt=t[a:b]; nd=need[a:b]
for k in ('99','90'):
    sv=np.repeat(M[k]['servers_on'],5)[a:b]
    ax.step(tt,sv,where='post',color=col[k],lw=1.4)
    sh=nd>sv
    ax.scatter(tt[sh],nd[sh],s=10,facecolor=col[k],edgecolor='white',lw=0.4,zorder=5)
ax.plot(tt,nd,color=INK,lw=0.6)
ax.set_xlim(22,25.15); ax.set_xticks([22,22.5,23,23.5,24]); ax.set_xticklabels(["22:00","22:30","23:00","23:30","24:00"])
ax.set_ylabel("Servers"); ax.set_xlabel("15 May 2024 (UTC), a two-hour close-up")
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.grid(axis='y',color=GRID,lw=0.6); ax.set_axisbelow(True)
n90=int(M['90']['short_by_interval'][a//5:b//5].sum()); n99=int(M['99']['short_by_interval'][a//5:b//5].sum())
# direct labels at the right end instead of a legend (3 Dec simplification)
for k,lab in (('99','Servers on,\naiming for 99%'),('90','Servers on,\naiming for 90%')):
    y=np.repeat(M[k]['servers_on'],5)[b-1]
    ax.text(24.04,y+(0.0 if k=='99' else -2.0),lab,color=col[k],fontsize=8,fontweight='bold',va='center')
ax.text(23.22,26.6,'Real demand (each minute)',color=INK,fontsize=8,va='center')
ax.text(0,1.03,'Dots = minutes with too few servers',color=MUTED,fontsize=8,va='bottom',transform=ax.transAxes)
fig.tight_layout(pad=0.3); fig.savefig(sys.argv[1]); print(n90,n99,M['90']['short_minutes'],M['99']['short_minutes'])
