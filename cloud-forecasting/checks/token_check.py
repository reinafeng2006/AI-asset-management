"""What this file is for: descriptive check (A1, 6 Nov 2026) of whether input and output token demand move together in the Azure LLM Inference Trace 2024, used to choose which tokens measure demand; no models are run.

Usage: python3 -I token_check.py <dir with azure_code.csv, azure_conv.csv> <output dir>
Inputs: AzureLLMInferenceTrace_{code,conv}_1week.csv from github.com/Azure/AzurePublicDataset releases (dataset-llm-2024), saved as azure_code.csv / azure_conv.csv.
sha256 code 71de5c55cbc35f8f1ed0b6b7806b4cd1e9764b0058469725a6aac98023a1448f, conv a0cc9b969a9bbf0fd811802cbf4323edd3a209ace791e3799ad4f9207f213941.
"""
import sys, pandas as pd, numpy as np
out=[]
for name in ['code','conv']:
    df=pd.read_csv(f'{sys.argv[1]}/azure_{name}.csv')
    df['t']=pd.to_datetime(df.TIMESTAMP, format='ISO8601', utc=True)
    n=len(df)
    print(f'== {name}: {n:,} requests, {df.t.min()} -> {df.t.max()}')
    print('  per request  input: median %d mean %.0f p95 %d | output: median %d mean %.0f p95 %d' % (
        df.ContextTokens.median(), df.ContextTokens.mean(), df.ContextTokens.quantile(.95),
        df.GeneratedTokens.median(), df.GeneratedTokens.mean(), df.GeneratedTokens.quantile(.95)))
    print('  token totals: input/output = %.1f' % (df.ContextTokens.sum()/df.GeneratedTokens.sum()))
    g=df.set_index('t').resample('5min').agg({'ContextTokens':'sum','GeneratedTokens':'sum','TIMESTAMP':'count'})
    g.columns=['inp','outp','req']
    g=g[(g.req>0)]
    # keep full days only
    g=g[(g.index>=g.index.min().floor('D'))&(g.index<g.index.max().floor('D')+pd.Timedelta('1D'))]
    print('  5-min intervals (full days): %d, %s -> %s' % (len(g), g.index.min(), g.index.max()))
    r=g.inp/g.outp
    print('  ratio input/output per interval: median %.1f, p5 %.1f, p95 %.1f, CV %.2f' % (r.median(), r.quantile(.05), r.quantile(.95), r.std()/r.mean()))
    c=lambda a,b: np.corrcoef(a,b)[0,1]
    print('  corr levels: in~out %.3f | in~req %.3f | out~req %.3f' % (c(g.inp,g.outp), c(g.inp,g.req), c(g.outp,g.req)))
    d=g.diff().dropna()
    print('  corr 5-min changes: in~out %.3f | in~req %.3f | out~req %.3f' % (c(d.inp,d.outp), c(d.inp,d.req), c(d.outp,d.req)))
    # residual after same-time-last-day/weekly profile: deviation from time-of-day mean
    tod=g.groupby(g.index.time).transform('mean')
    res=g-tod
    print('  corr deviations from time-of-day mean: in~out %.3f' % c(res.inp,res.outp))
    # tail: top 1% intervals by each measure overlap
    k=max(1,int(len(g)*0.01))
    ti=set(g.inp.nlargest(k).index); to=set(g.outp.nlargest(k).index)
    print('  top-1%% peak intervals shared by input and output: %d of %d' % (len(ti&to), k))
    # peak-to-mean
    print('  peak/mean: input %.2f, output %.2f, requests %.2f' % (g.inp.max()/g.inp.mean(), g.outp.max()/g.outp.mean(), g.req.max()/g.req.mean()))
    g.to_csv(f'{sys.argv[2]}/agg5_{name}.csv')
