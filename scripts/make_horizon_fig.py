from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
import os; os.chdir(REPO)
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'Liberation Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,
    'axes.edgecolor':'#c2c2c2','xtick.color':'#666666','ytick.color':'#666666','pdf.fonttype':42})
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.bf': 'Liberation Sans:bold'})
hz=pd.read_csv('results/multihorizon/merged/horizon_summary_day_merged.csv')
C=['#257de0','#f47230','#00b894','#f2a600','#ee7fac','#008a17']; M=['o','s','^','D','v','P']
X={1:15,4:60,16:240}
def panel(ax,metric,exps,labels,ylab,title,scale=100,ref=None):
    for i,(e,l) in enumerate(zip(exps,labels)):
        d=hz[hz.experiment==e].sort_values('horizon').dropna(subset=[metric])
        ax.plot([X[h] for h in d.horizon],d[metric]*scale,color=C[i],lw=2,marker=M[i],ms=6,mec='white',mew=0.8,label=l)
    ax.set_xscale('log');ax.set_xticks([15,60,240]);ax.set_xticklabels(['15 min','1 h','4 h']);ax.minorticks_off()
    ax.set_xlabel('Forecast horizon');ax.set_ylabel(ylab);ax.set_title(title,loc='left',fontsize=9)
    ax.grid(axis='y',color='#e7e7e7',lw=0.6);ax.set_axisbelow(True)
P=['SmartPersistence','LGB','GRU','TCN_PowerOnly','TCN_WeatherOnly','E1']
PL=['Smart persistence','LightGBM','GRU','TCN–BiGRU–Att. (power only)','TCN–BiGRU–Att. (weather only)','TCN–BiGRU–Att. (E1, full input)']
Q=['E2_cal','E2_solar_cal','LGB_QR','LGB_CQR','LGB_CQR_S']
QL=['E2-G','E2-S','LightGBM-QR','LightGBM-CQR','LightGBM-CQR-S']
fig,ax=plt.subplots(2,2,figsize=(10,7))
panel(ax[0,0],'nMAE',P,PL,'Daytime nMAE (% of capacity)','(a) Normalized MAE')
panel(ax[0,1],'nRMSE',P,PL,'Daytime nRMSE (% of capacity)','(b) Normalized RMSE')
panel(ax[1,0],'nCRPS_q',Q[:3],QL[:3],'Daytime nCRPS$_q$ (% of capacity)','(c) Quantile-based CRPS')
panel(ax[1,1],'cov_abs_err_90',Q,QL,'Daytime |PICP$_{90}$ − 90| (percentage points)','(d) 90% coverage error')
h,l=ax[0,0].get_legend_handles_labels();fig.legend(h,l,ncol=3,frameon=False,loc='lower center',bbox_to_anchor=(0.5,0.985),fontsize=8.5)
h,l=ax[1,1].get_legend_handles_labels();ax[1,1].legend(h,l,frameon=False,fontsize=8)
h,l=ax[1,0].get_legend_handles_labels();ax[1,0].legend(h,l,frameon=False,fontsize=8)
fig.tight_layout(h_pad=2.2)
fig.savefig('figures/Fig_horizon_day.pdf',bbox_inches='tight');fig.savefig('figures/Fig_horizon_day.png',dpi=200,bbox_inches='tight')
