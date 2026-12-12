"""Recompute classroom metrics and the two-model reliability figure from prepared data."""
from pathlib import Path
import json,sys
import numpy as np,pandas as pd
from scipy.stats import spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'instructor'))
import reference_solution as s
cols=[f'p{i}' for i in range(10)]
def evaluate(path):
    d=pd.read_csv(path)
    ca=d[d.split=='calibration']; te=d[d.split=='test']
    p=te[cols].to_numpy(); y=te.label.to_numpy()
    T=s.fit_temperature(ca[cols].to_numpy(),ca.label.to_numpy())
    q=s.apply_temperature(p,T)
    def metrics(x):
        _,risk=s.risk_coverage_curve(x,y)
        return dict(accuracy=s.accuracy(x,y),mean_confidence=float(x.max(1).mean()),ece_10=s.expected_calibration_error(x,y),brier=s.multiclass_brier_score(x,y),nll=s.negative_log_likelihood(x,y),aurc_prefix_mean=float(risk.mean()),policy=s.selective_policy(x,y,.85))
    return dict(temperature=T,raw=metrics(p),calibrated=metrics(q),rank_spearman=float(spearmanr(p.max(1),q.max(1)).statistic)),(p,q,y)
rf,rfarr=evaluate(ROOT/'data/predictions.csv')
lr,lrarr=evaluate(ROOT/'data/comparison_predictions.csv')
toy=np.array([[.60,.39,.01],[.55,.225,.225]]); ty=np.array([1,0])
tq=s.apply_temperature(toy,.5)
c,r1=s.risk_coverage_curve(toy,ty); _,r2=s.risk_coverage_curve(tq,ty)
res=dict(random_forest=rf,logistic_regression=lr,synthetic=dict(probabilities=toy.tolist(),labels=ty.tolist(),temperature=.5,transformed=tq.tolist(),coverage=c.tolist(),raw_risk=r1.tolist(),calibrated_risk=r2.tolist()))
out=ROOT/'generated'; out.mkdir(exist_ok=True)
(out/'comparison_results.json').write_text(json.dumps(res,indent=2,allow_nan=False)+'\n')
fig,axs=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
for ax,(name,(p,q,y)) in zip(axs,[('Random Forest',rfarr),('Logistic regression (C=100)',lrarr)]):
    ax.plot([0,1],[0,1],':',color='gray',label='Ideal')
    for label,x,marker in [('Raw',p,'o'),('Calibrated',q,'s')]:
        a=pd.DataFrame(s.reliability_table(x,y))
        ax.plot(a.mean_confidence,a.empirical_accuracy,marker=marker,label=label)
    ax.set(xlim=(0,1.02),ylim=(0,1.02),xlabel='Mean confidence',ylabel='Empirical accuracy',title=name)
    ax.legend(fontsize=9); ax.grid(alpha=.2)
fig.savefig(out/'comparison_reliability.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(6,4),layout='constrained')
ax.plot(c,r1,'o-',label='Raw order');ax.plot(c,r2,'s--',label='After T=0.5')
ax.set(xlabel='Coverage',ylabel='Selective risk',xticks=[.5,1],ylim=(-.04,1.04),title='Constructed two-example ranking reversal')
ax.legend();ax.grid(alpha=.2);fig.savefig(out/'ranking_counterexample.png',dpi=180);plt.close(fig)
print(json.dumps(res,indent=2))
