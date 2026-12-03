"""What this file is for: slide 2: two hours of 15 May (Azure chat, fold 1, LightGBM, scale 0.1): real minute demand in servers against servers on for the checked 90% (c=0.072) and 99% (c=0.162) runs, recomputed with the unchanged simulator.interval_metrics; reproduces 144 and 8 short minutes and 222/423 kWh. New for the deck: shows where short minutes happen.
Run from cloud-forecasting/: python checks/deck_charts_3dec/s2.py OUT.png (Reina's AI, 3 Dec 2026; to be checked by David)."""
import sys,numpy as np,pandas as pd,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'.')
from src import simulator
p=simulator._params(); cap=p['capacity']*0.1
days,five,minutes,fc,ch=simulator._day_inputs('chat',1,'lgbm',10,'test_day',p)
f=fc[ch].to_numpy()
INK,MUTED,GRID="#17233f","#64708a","#dde3ee"
col={'90':"#2a9d8f",'99':"#d10f58"}
plt.rcParams.update({"font.size":20,"axes.edgecolor":GRID,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED,"text.color":INK})
M={k:simulator.interval_metrics(f,minutes,c*f,cap,p['idle_kw']) for k,c in [('90',0.072),('99',0.162)]}
need=(minutes/(cap*60)).ravel()
t=np.arange(len(need))/60.0
a,b=22*60,24*60
fig,ax=plt.subplots(figsize=(13,8),dpi=200)
tt=t[a:b]; nd=need[a:b]
for k in ('99','90'):
    sv=np.repeat(M[k]['servers_on'],5)[a:b]
    ax.step(tt,sv,where='post',color=col[k],lw=3,label=f"Servers on, aiming for {k}%")
    sh=nd>sv
    ax.scatter(tt[sh],nd[sh],s=70 if k=='90' else 130,facecolor='none' if k=='90' else col['99'],edgecolor=col[k],lw=2.5,zorder=5)
s9=np.repeat(M['99']['servers_on'],5)[a:b]; s0=np.repeat(M['90']['servers_on'],5)[a:b]
ax.fill_between(tt,s0,s9,step='post',color=col['99'],alpha=.13,lw=0,label="Extra servers kept on for 99% (idle most of the time)")
ax.plot(tt,nd,color=INK,lw=1.6,label="Real demand (servers needed, each minute)")
ax.set_xlim(22,24); ax.set_xticks([22,22.5,23,23.5,24]); ax.set_xticklabels(["22:00","22:30","23:00","23:30","24:00"])
ax.set_ylabel("Servers"); ax.set_xlabel("15 May 2024 (UTC), a two-hour close-up")
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.grid(axis='y',color=GRID); ax.set_axisbelow(True)
n90=int(M['90']['short_by_interval'][a//5:b//5].sum()); n99=int(M['99']['short_by_interval'][a//5:b//5].sum())
ax.legend(loc='upper left',frameon=False,fontsize=17,bbox_to_anchor=(0,1.22),ncol=1)
ax.text(1.0,1.2,f"Circles = minutes short\naiming for 90%: {n90} here (144 all day)\naiming for 99%: {n99} here (8 all day)",transform=ax.transAxes,ha='right',va='top',fontsize=17)
fig.tight_layout(); fig.savefig(sys.argv[1]); print(n90,n99,M['90']['short_minutes'],M['99']['short_minutes'])
