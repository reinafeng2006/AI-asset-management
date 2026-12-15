"""What this file is for: Figure 2 of the final report, slide 10 (checks/deck_charts_3dec/s10.py, 'left' panel)
redrawn for one ACM column (3.33 in wide, 8 pt serif, vector PDF): BurstGPT idle electricity (thousand kWh a day) by
level for LightGBM and Chronos-2 (results/f1_shaped levels); the 'right' and 'both' modes keep the 99% bars under the
hour-of-day and share-of-forecast margins (D106 exploration levels). Only figure sizes, font sizes, line, marker and
text offsets and output format differ from s10.py; data, computation and the plotted numbers are unchanged (s10.py
prints nothing; the bar values and line means are the same).
Run from cloud-forecasting/: python report/figures/fig2_bursty.py report/figures/fig2_bursty.pdf left
(David's AI session, 11 Dec 2026)."""
import sys,pandas as pd,numpy as np,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
INK,MUTED,GRID="#17233f","#64708a","#dde3ee"
# report size: 8 pt serif, as figures 3-4 (was font.size 17 on a 15 x 7 in slide)
plt.rcParams.update({"font.size":8,"font.family":"serif","pdf.fonttype":42,"axes.edgecolor":GRID,"axes.labelcolor":MUTED,"xtick.color":MUTED,"ytick.color":MUTED,"text.color":INK})
f='levels_burstgpt_burstgpt_conv_c4.561e-05.csv'
h=pd.read_csv('results/f1_shaped/'+f); e=pd.read_csv('results/exploration/f1_pct_burstgpt/'+f)
C={'lgbm':'#2f5fd0','chronos2':'#e07b00'}; N={'lgbm':'LightGBM','chronos2':'Chronos-2'}
mode=sys.argv[2] if len(sys.argv)>2 else 'both'   # 3 Dec (D109): 'left' for slide 10, 'right' for the backup slide
if mode=='both': fig,(a1,a2)=plt.subplots(1,2,figsize=(7,2.6),gridspec_kw={'width_ratios':[1.5,1],'wspace':.25})
elif mode=='left': fig,a1=plt.subplots(figsize=(3.33,2.3)); a2=plt.figure().add_subplot()
else: fig,a2=plt.subplots(figsize=(3.33,2.3)); a1=plt.figure().add_subplot()
lv=[0.9,0.95,0.99,0.999,1.0]; xs=np.arange(5)
for v in ('lgbm','chronos2'):
    d=h[(h.version==v)&h.idle_kwh.notna()]
    m=d.groupby('reliability').idle_kwh.mean().reindex(lv)/1000
    a1.plot(xs,m.values,marker='o',ms=3.5,lw=1.2,color=C[v],label=N[v])
    for r,g in d.groupby('reliability'):
        a1.scatter([lv.index(r)+(-.07 if v=='lgbm' else .07)]*len(g),g.idle_kwh/1000,s=5,color=C[v],alpha=.35)
a1.set_xticks(xs); a1.set_xticklabels(['90%','95%','99%','99.9%','100%'])
a1.set_ylabel('Idle electricity (thousand kWh a day)'); a1.set_title('' if mode=='left' else 'Same margin rule: both forecasters cost the same',loc='left',fontweight='bold',fontsize=8)
a1.legend(frameon=False,loc='upper left')
a1.text(1,-.2,'line = mean of like days with a value; dots = single days',transform=a1.transAxes,ha='right',color=MUTED,fontsize=8)
vals=[]
for i,(lab,src) in enumerate([('Margin set by\nhour of day (our BurstGPT rule)',h),('Margin as a share\nof forecast (our Azure rule)',e)]):
    for j,v in enumerate(('lgbm','chronos2')):
        m=src[(src.version==v)&(src.reliability==0.99)].idle_kwh.mean()/1000
        b=a2.bar(i+(j-.5)*.36,m,width=.34,color=C[v])
        a2.text(i+(j-.5)*.36,m+.8,f"{m:.1f}",ha='center',fontsize=8)
a2.set_xticks([0,1]); a2.set_xticklabels(['Margin set by\nhour of day (our BurstGPT rule)','Margin as a share\nof forecast (our Azure rule)'])
a2.set_ylabel('Thousand kWh a day at 99%'); a2.set_title('Share-of-forecast margin: far costlier',loc='left',fontweight='bold',fontsize=8)
for ax in (a1,a2):
    for s in ("top","right"): ax.spines[s].set_visible(False)
    ax.grid(axis='y',color=GRID,lw=0.6); ax.set_axisbelow(True)
fig.savefig(sys.argv[1],bbox_inches='tight')
