from __future__ import annotations
import numpy as np

def _check(probs, labels):
    probs=np.asarray(probs,dtype=float); labels=np.asarray(labels,dtype=int)
    if probs.ndim!=2 or len(labels)!=len(probs): raise ValueError('shape mismatch')
    if np.any(probs<0) or not np.allclose(probs.sum(axis=1),1.0,atol=1e-7): raise ValueError('invalid probabilities')
    return probs,labels

def expected_calibration_error(probs, labels, n_bins=10):
    probs,labels=_check(probs,labels)
    conf=probs.max(axis=1); pred=probs.argmax(axis=1); corr=(pred==labels)
    edges=np.linspace(0.0,1.0,n_bins+1); total=0.0
    for i in range(n_bins):
        mask=(conf>=edges[i]) & ((conf<edges[i+1]) if i<n_bins-1 else (conf<=edges[i+1]))
        if np.any(mask): total += mask.mean()*abs(float(conf[mask].mean())-float(corr[mask].mean()))
    return float(total)

def brier_score(probs, labels):
    probs,labels=_check(probs,labels)
    onehot=np.eye(probs.shape[1])[labels]
    return float(np.mean(np.sum((probs-onehot)**2,axis=1)))

def temperature_scale(probs, temperature):
    probs=np.asarray(probs,dtype=float)
    if temperature<=0: raise ValueError('temperature must be positive')
    z=np.log(np.clip(probs,1e-12,1.0))/float(temperature)
    z-=z.max(axis=1,keepdims=True); q=np.exp(z); q/=q.sum(axis=1,keepdims=True)
    return q

def selective_metrics(probs, labels, threshold):
    probs,labels=_check(probs,labels)
    conf=probs.max(axis=1); pred=probs.argmax(axis=1); accept=conf>=threshold
    coverage=float(accept.mean())
    risk=None if not np.any(accept) else float(1.0-(pred[accept]==labels[accept]).mean())
    return {'coverage':coverage,'selective_risk':risk,'accepted':int(accept.sum()),'total':int(len(labels))}

def cost_sensitive_threshold(correct_reward, wrong_cost, abstain_cost):
    denom=correct_reward+wrong_cost
    if denom<=0: raise ValueError('correct_reward + wrong_cost must be positive')
    t=(wrong_cost-abstain_cost)/denom
    return float(np.clip(t,0.0,1.0))
