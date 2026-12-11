import pandas as pd, numpy as np
from scipy.stats import wilcoxon
DEEP=['E1','E2','E2_cal','E2_solar_cal','GRU','TCN_PowerOnly','TCN_WeatherOnly']
SIMPLE=['Persistence','SmartPersistence','LGB','LGB_QR','LGB_CQR','LGB_CQR_S']
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'results'
MH=ROOT/'multihorizon'; OUT=MH/'merged'; OUT.mkdir(exist_ok=True)
ma=pd.read_csv(MH/'run_A_gpu'/'metrics_all.csv');mb=pd.read_csv(MH/'run_B_cpu'/'metrics_all.csv')
m=pd.concat([ma[ma.experiment.isin(DEEP)],mb[mb.experiment.isin(SIMPLE)]],ignore_index=True)
K=['horizon','station','seed','experiment','subset'];assert not m.duplicated(K).any()
m.to_csv(OUT/'metrics_all_merged.csv',index=False)
cov=m.groupby(['horizon','experiment']).agg(st=('station','nunique'),sd=('seed','nunique'));print(cov.T.to_string())
m['cov_abs_err_90']=(m.PICP_90-0.9).abs()
cols=['nMAE','nRMSE','nCRPS','nCRPS_q','NLL','PICP_90','nMPIW_90','cov_abs_err_90']
st=m.groupby(['horizon','station','experiment','subset'])[cols].mean().reset_index()
st.to_csv(OUT/'station_means_merged.csv',index=False)
POINT=['Persistence','SmartPersistence','LGB','GRU','TCN_PowerOnly','TCN_WeatherOnly','E1','E2']
PROB=['E2_cal','E2_solar_cal','LGB_QR','LGB_CQR','LGB_CQR_S']
def table(h,sub,exps,mets):
    s=st[(st.horizon==h)&(st.subset==sub)];rows=[]
    for e in exps:
        r=s[s.experiment==e];row={'Method':e,'n':len(r)}
        for k in mets:
            v=r[k]*100;row[k]=f'{v.mean():.3f} ± {v.std(ddof=1):.3f}'
        rows.append(row)
    return pd.DataFrame(rows)
for h in [4,16]:
    for sub in ['day','all']:
        t=table(h,sub,POINT,['nMAE','nRMSE']);print(f'\n== h={h} point {sub}\n',t.to_string(index=False));t.to_csv(OUT/f'table_point_h{h:02d}_{sub}.csv',index=False)
        t=table(h,sub,PROB,['nCRPS_q','PICP_90','nMPIW_90','cov_abs_err_90']);print(f'== h={h} prob {sub}\n',t.to_string(index=False));t.to_csv(OUT/f'table_prob_h{h:02d}_{sub}.csv',index=False)
def holm(p):
    p=np.asarray(p);o=np.argsort(p);n=len(p);a=np.minimum(1,np.maximum.accumulate(p[o]*(n-np.arange(n))));r=np.empty(n);r[o]=a;return r
rng=np.random.default_rng(20261205)
def paired(h,mo,b,met):
    s=st[(st.horizon==h)&(st.subset=='day')].pivot(index='station',columns='experiment',values=met)
    d=(s[b]-s[mo]).dropna().to_numpy();p=float(wilcoxon(d).pvalue)
    bt=d[rng.integers(0,len(d),(5000,len(d)))].mean(1);lo,hi=np.quantile(bt,[.025,.975])
    return dict(horizon=h,model=mo,baseline=b,metric=met,improvement_pp=d.mean()*100,ci_low=lo*100,ci_high=hi*100,wins=f'{(d>0).sum()}/{len(d)}',p=p)
res=[]
for h in [4,16]:
    A=[paired(h,'E1',b,k) for b in ['SmartPersistence','LGB','GRU','TCN_PowerOnly','TCN_WeatherOnly'] for k in ['nMAE','nRMSE']]
    B=[paired(h,'E2_cal','LGB_QR','nCRPS_q'),paired(h,'E2_solar_cal','LGB_QR','nCRPS_q')]
    for fam,rows in [('A',A),('B',B)]:
        df=pd.DataFrame(rows);df['family']=fam;df['p_holm']=holm(df.p);res.append(df)
stats=pd.concat(res);stats.to_csv(OUT/'paired_tests_merged.csv',index=False)
print('\n',stats.round(4).to_string(index=False))
# horizon summary incl 15-min
s15=pd.read_csv(ROOT/'15min'/'station_means_combined.csv');s15=s15[s15.subset=='day'].copy();s15['horizon']=1
cols3=['nMAE','nRMSE','nCRPS_q','PICP_90','cov_abs_err_90']
long=pd.concat([s15[['horizon','station','experiment']+[c for c in cols3 if c in s15]],st[st.subset=='day'][['horizon','station','experiment']+cols3]])
hz=long.groupby(['horizon','experiment'])[cols3].mean().reset_index();hz.to_csv(OUT/'horizon_summary_day_merged.csv',index=False)
print('\n',(hz.pivot(index='experiment',columns='horizon',values='nMAE')*100).round(3).to_string())
print((hz.pivot(index='experiment',columns='horizon',values='nRMSE')*100).round(3).to_string())
print((hz.pivot(index='experiment',columns='horizon',values='nCRPS_q')*100).round(3).to_string())
# per-station best nMAE/nRMSE
for h in [4,16]:
    d=st[(st.horizon==h)&(st.subset=='day')&st.experiment.isin(POINT[:-1])]
    for k in ['nMAE','nRMSE']:
        print(h,k,'best per station:',d.pivot(index='station',columns='experiment',values=k).idxmin(axis=1).value_counts().to_dict())
