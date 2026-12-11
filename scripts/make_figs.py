from pathlib import Path
REPO=Path(__file__).resolve().parents[1]
import os; os.chdir(REPO)
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'Liberation Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,
    'axes.edgecolor':'#c2c2c2','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666','pdf.fonttype':42})
plt.rcParams.update({'mathtext.fontset': 'custom', 'mathtext.rm': 'Liberation Sans', 'mathtext.it': 'Liberation Sans:italic', 'mathtext.bf': 'Liberation Sans:bold'})
s=pd.read_csv('results/15min/station_means_combined.csv'); d=s[s.subset=='day']
C=['#257de0','#f47230','#00b894','#f2a600','#ee7fac','#008a17']; M=['o','s','^','D','v','P']
def dots(ax,metric,methods,labels,scale=100,ref=None):
    k=len(methods); off=np.linspace(-0.3,0.3,k)
    for i,(m,l) in enumerate(zip(methods,labels)):
        v=d[d.experiment==m].sort_values('station')
        ax.scatter(v.station+off[i],v[metric]*scale,s=26,marker=M[i],color=C[i],edgecolor='white',linewidth=0.6,label=l,zorder=3)
    if ref is not None: ax.axhline(ref,color='#666666',ls='--',lw=1,zorder=1)
    ax.set_xticks(range(10)); ax.set_xticklabels([f'{i:02d}' for i in range(10)]); ax.set_xlabel('Station')
    ax.grid(axis='y',color='#e7e7e7',lw=0.6); ax.set_axisbelow(True)
    for x in np.arange(0.5,9.5,1): ax.axvline(x,color='#f3f3f3',lw=0.6,zorder=0)
P=['Persistence','SmartPersistence','LGB','GRU','TCN_PowerOnly','E1']
PL=['Persistence','Smart persistence','LightGBM','GRU','TCN–BiGRU–Att. (power only)','TCN–BiGRU–Att. (E1, full input)']
fig,ax=plt.subplots(1,2,figsize=(10,3.6))
dots(ax[0],'nMAE',P,PL); ax[0].set_ylabel('Daytime nMAE (% of capacity)'); ax[0].set_title('(a) Normalized MAE',loc='left',fontsize=9)
dots(ax[1],'nRMSE',P,PL); ax[1].set_ylabel('Daytime nRMSE (% of capacity)'); ax[1].set_title('(b) Normalized RMSE',loc='left',fontsize=9)
h,l=ax[0].get_legend_handles_labels(); fig.legend(h,l,ncol=3,frameon=False,loc='lower center',bbox_to_anchor=(0.5,0.97),fontsize=8.5)
fig.tight_layout(); fig.savefig('figures/Fig_point_15min_day.pdf',bbox_inches='tight'); fig.savefig('figures/Fig_point_15min_day.png',dpi=200,bbox_inches='tight')
Q=['E2_cal','E2_solar_cal','LGB_QR','LGB_CQR_S']; QL=['NGBoost, global scaling (E2-G)','NGBoost, solar-grouped scaling (E2-S)','LightGBM-QR','LightGBM-QR + solar-grouped CQR']
fig,ax=plt.subplots(1,3,figsize=(12,3.6))
dots(ax[0],'nCRPS_q',Q[:3],QL[:3]); ax[0].set_ylabel('Daytime nCRPS (% of capacity)'); ax[0].set_title('(a) Quantile-based CRPS',loc='left',fontsize=9)
dots(ax[1],'PICP_90',Q,QL,ref=90); ax[1].set_ylabel('Coverage of 90% interval (%)'); ax[1].set_title('(b) Interval coverage',loc='left',fontsize=9)
dots(ax[2],'nMPIW_90',Q,QL); ax[2].set_ylabel('Mean 90% interval width (% of capacity)'); ax[2].set_title('(c) Interval width',loc='left',fontsize=9)
h,l=ax[1].get_legend_handles_labels(); fig.legend(h,l,ncol=4,frameon=False,loc='upper center',bbox_to_anchor=(0.5,1.06),fontsize=8.5)
fig.tight_layout(); fig.savefig('figures/Fig_prob_15min_day.pdf',bbox_inches='tight'); fig.savefig('figures/Fig_prob_15min_day.png',dpi=200,bbox_inches='tight')
