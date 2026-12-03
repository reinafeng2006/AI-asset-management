"""What this file is for: slide 10: BurstGPT idle MWh by level for LightGBM and Chronos-2 (results/f1_shaped levels) and 99% bars under the hour-of-day and share-of-forecast buffers (D106 exploration levels). New for the deck: Chronos-2 and the D106 test on one slide.
Run from cloud-forecasting/: python checks/deck_charts_3dec/s10.py OUT.png (Reina's AI, 3 Dec 2026; to be checked by David)."""
import sys,pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTED,GRID="#17233f","#64708a","#dde3ee"
plt.rcParams.update({"font.size":17,"axes.edgecolor":GRID,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED,"text.color":INK})
f='levels_burstgpt_burstgpt_conv_c4.561e-05.csv'
h=pd.read_csv('results/f1_shaped/'+f); e=pd.read_csv('results/exploration/f1_pct_burstgpt/'+f)
C={'lgbm':'#2f5fd0','chronos2':'#e07b00'}; N={'lgbm':'LightGBM','chronos2':'Chronos-2'}
fig,(a1,a2)=plt.subplots(1,2,figsize=(19,6),dpi=200,gridspec_kw={'width_ratios':[1.5,1],'wspace':.25})
lv=[0.9,0.95,0.99,0.999,1.0]; xs=np.arange(5)
for v in ('lgbm','chronos2'):
    d=h[(h.version==v)&h.idle_kwh.notna()]
    m=d.groupby('reliability').idle_kwh.mean().reindex(lv)/1000
    a1.plot(xs,m.values,marker='o',ms=10,lw=3,color=C[v],label=N[v])
    for r,g in d.groupby('reliability'):
        a1.scatter([lv.index(r)+(-.07 if v=='lgbm' else .07)]*len(g),g.idle_kwh/1000,s=25,color=C[v],alpha=.35)
a1.set_xticks(xs); a1.set_xticklabels(['90%','95%','99%','99.9%','100%'])
a1.set_ylabel('Idle electricity (MWh a day)'); a1.set_title('Same buffer rule: the two forecasters cost the same',loc='left',fontweight='bold',fontsize=19)
a1.legend(frameon=False,loc='upper left')
a1.text(1,-.16,'line = mean of like days with a value; dots = single days',transform=a1.transAxes,ha='right',color=MUTED,fontsize=14)
vals=[]
for i,(lab,src) in enumerate([('Hour-of-day buffer\n(ours)',h),('Share-of-forecast\nbuffer (test)',e)]):
    for j,v in enumerate(('lgbm','chronos2')):
        m=src[(src.version==v)&(src.reliability==0.99)].idle_kwh.mean()/1000
        b=a2.bar(i+(j-.5)*.36,m,width=.34,color=C[v])
        a2.text(i+(j-.5)*.36,m+.8,f"{m:.1f}",ha='center',fontsize=16)
a2.set_xticks([0,1]); a2.set_xticklabels(['Hour-of-day buffer\n(ours)','Share-of-forecast\nbuffer (test)'])
a2.set_ylabel('MWh a day at 99%'); a2.set_title('A different buffer: far costlier, no gain',loc='left',fontweight='bold',fontsize=19)
for ax in (a1,a2):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    ax.grid(axis='y',color=GRID); ax.set_axisbelow(True)
fig.savefig(sys.argv[1],bbox_inches='tight')
