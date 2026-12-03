"""What this file is for: slide 4: Azure chat week and 16 BurstGPT days, each divided by its own average, like test days shaded; input data only. New for the deck: shows steady vs bursty traffic on one scale.
Run from cloud-forecasting/: python checks/deck_charts_3dec/s4.py OUT.png (Reina's AI, 3 Dec 2026; to be checked by David)."""
import sys,pandas as pd,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates
INK,MUTED,GRID="#17233f","#64708a","#dde3ee"
plt.rcParams.update({"font.size":17,"axes.edgecolor":GRID,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED,"text.color":INK})
a=pd.read_csv('data/processed/chat_5min.csv',parse_dates=['interval_start_utc'])
b=pd.read_csv('data/burstgpt/conversation/burstgpt_conv_5min.csv',parse_dates=['interval_start_utc'])
b=b[(b.interval_start_utc>='2001-02-02')&(b.interval_start_utc<'2001-02-18')]
fig,axs=plt.subplots(1,2,figsize=(19,4.6),dpi=200,sharey=True,gridspec_kw={'wspace':.06})
for ax,d,days,title,colr in [(axs[0],a,["2024-05-15","2024-05-16"],"Azure chat: one week, steady","#2f5fd0"),
                        (axs[1],b,["2001-02-04","2001-02-08","2001-02-13","2001-02-16"],"BurstGPT: 16 of 121 days, bursty","#d10f58")]:
    y=d.demand_tokens/d.demand_tokens.mean()
    for day in days:
        s=pd.Timestamp(day,tz='UTC'); ax.axvspan(s,s+pd.Timedelta(days=1),color='#eef1f7',lw=0)
    ax.plot(d.interval_start_utc,y,color=colr,lw=.8)
    ax.set_title(title,loc='left',fontsize=19,color=INK,fontweight='bold')
    for s_ in ("top","right"): ax.spines[s_].set_visible(False)
    ax.grid(axis='y',color=GRID); ax.set_axisbelow(True)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b'))
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=1 if len(days)==2 else 3))
axs[0].set_ylabel("Demand ÷ its average")
d0=pd.Timestamp('2001-01-03',tz='UTC')
tk=[d0+pd.Timedelta(days=k) for k in range(31,48,3)]
axs[1].set_xticks(tk); axs[1].set_xticklabels([f"day {k}" for k in range(31,48,3)])
axs[1].text(1,1.02,"shaded = like test days",transform=axs[1].transAxes,ha="right",va="bottom",color=MUTED,fontsize=15)
fig.savefig(sys.argv[1],bbox_inches='tight'); print(a.demand_tokens.max()/a.demand_tokens.mean(), b.demand_tokens.max()/b.demand_tokens.mean())
