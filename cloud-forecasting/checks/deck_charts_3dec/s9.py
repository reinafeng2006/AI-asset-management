"""Slide 9 chart (Steven, 3 Dec 2026): share of each reliability step's extra CO2 in the grid's 6 dirtiest weekday hours,
against the flat benchmark (D103), from results/f1_shaped (in_main_result rows) and data/carbon/profiles.csv.
Committed outputs only; no new analysis. Usage (from cloud-forecasting/): python checks/deck_charts_3dec/s9.py OUT.png"""
import sys
import pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
p=pd.read_csv('data/carbon/profiles.csv')
flat={g:(lambda v:v.nlargest(6).sum()/v.sum())(p[(p.grid==g)&(p.day_type=='weekday')].kg_per_mwh) for g in ['ERCOT','PJM']}
rows=[]
for ds,tag in [('Azure chat','azure_chat_c0.1'),('BurstGPT','burstgpt_burstgpt_conv_c4.561e-05')]:
    d=pd.read_csv(f'results/f1_shaped/dirtiest_share_{tag}.csv'); d=d[d.in_main_result==True]; d['ds']=ds; rows.append(d)
d=pd.concat(rows)
L={0.9:'90',0.95:'95',0.99:'99',0.999:'99.9',1.0:'100'}
d['step']=[f"{L[round(a,3)]} → {L[round(b,3)]}%" for a,b in zip(d['from'],d['to'])]
order=[('Azure chat','90 → 95%'),('Azure chat','95 → 99%'),('BurstGPT','90 → 95%'),('BurstGPT','95 → 99%'),('BurstGPT','99 → 99.9%'),('BurstGPT','99.9 → 100%')]
ypos={k:i+(0.6 if k[0]=='BurstGPT' else 0) for i,k in enumerate(order)}
C={'lgbm':'#C8285A','chronos2':'#6A4CC9','naive_yday':'#B5651D'}; N={'lgbm':'LightGBM','chronos2':'Chronos-2','naive_yday':'Copy-yesterday'}
OFF={'lgbm':-0.17,'chronos2':0,'naive_yday':0.17}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12})
fig,axes=plt.subplots(1,2,figsize=(13,5.9),sharey=True)
for ax,g in zip(axes,['ERCOT','PJM']):
    x=d[d.grid==g]; f=100*flat[g]
    ax.axvspan(10,f,color='#2F7D5B',alpha=0.06,lw=0); ax.axvspan(f,40,color='#C8285A',alpha=0.06,lw=0)
    ax.axvline(f,color='#0E1A3A',lw=2.2)
    ax.text(f+0.25,-0.95,f'flat: {f:.0f}%',ha='left',va='bottom',fontsize=12,fontweight='bold',color='#0E1A3A')
    for _,r in x.iterrows():
        ax.scatter(100*r.dirtiest_share,ypos[(r.ds,r.step)]+OFF[r.version],s=70,color=C[r.version],edgecolor='white',lw=1.2,zorder=3)
    ax.set_xlim(15,36); ax.set_title(g,fontsize=15,fontweight='bold',loc='left',color='#0E1A3A')
    ax.text(15.3,6.3,'← leans to cleaner hours',fontsize=10.5,color='#2F7D5B',va='center')
    ax.text(35.7,6.3,'leans to dirtier hours →',fontsize=10.5,color='#9C1F46',va='center',ha='right')
    ax.axhline(1.8,color='#C9CFDD',lw=1)
    ax.grid(axis='x',color='#E3E7F0',lw=0.8); ax.set_axisbelow(True)
    for s in ['top','right','left']: ax.spines[s].set_visible(False)
    ax.tick_params(axis='y',length=0)
    ax.set_xticks([15,20,25,30,35]); ax.set_xticklabels(['15%','20%','25%','30%','35%'])
axes[0].set_yticks([ypos[k] for k in order]); axes[0].set_yticklabels([k[1] for k in order]); axes[0].set_ylim(6.8,-1.2)
for name,k in (('Azure chat',order[0]),('BurstGPT',order[2])):
    axes[0].annotate(name,xy=(0,ypos[k]-0.55),xycoords=('axes fraction','data'),xytext=(-118,0),textcoords='offset points',fontsize=12,fontweight='bold',color='#4B5675',va='center')
fig.text(0.5,0.055,"Share of each reliability step's extra CO₂ that falls in the grid's 6 dirtiest weekday hours. Each dot = one test day.",ha='center',fontsize=12,color='#4B5675')
fig.text(0.5,0.015,"Chronos-2 on BurstGPT: being checked by David. Average (not marginal) hourly intensity, May 2024.",ha='center',fontsize=10.5,color='#4B5675',style='italic')
h=[Line2D([],[],marker='o',ls='',markersize=9,markerfacecolor=C[v],markeredgecolor='white',label=N[v]) for v in C]+[Line2D([],[],color='#0E1A3A',lw=2.2,label='flat: what evenly spread extra electricity would give')]
fig.legend(handles=h,loc='upper center',ncol=4,frameon=False,bbox_to_anchor=(0.5,1.0),fontsize=11.5)
fig.tight_layout(rect=(0.02,0.08,1,0.93)); fig.subplots_adjust(left=0.13,wspace=0.08)
fig.savefig(sys.argv[1],dpi=200,facecolor='white')
