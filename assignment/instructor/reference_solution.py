"""Instructor reference implementation for Know When Not to Answer."""
from __future__ import annotations
import numpy as np
EPS=1e-12

def accuracy(probs, y_true):
    return float(np.mean(np.argmax(probs,axis=1)==y_true))

def confidence_and_correctness(probs, y_true):
    confidence=np.max(probs,axis=1)
    return confidence, np.argmax(probs,axis=1)==y_true

def expected_calibration_error(probs, y_true, n_bins=10):
    if n_bins < 1: raise ValueError("n_bins must be >= 1")
    confidence,correct=confidence_and_correctness(probs,y_true)
    edges=np.linspace(0.,1.,n_bins+1); out=0.
    for i in range(n_bins):
        lo,hi=edges[i],edges[i+1]
        mask=(confidence>=lo)&((confidence<hi) if i<n_bins-1 else (confidence<=hi))
        if np.any(mask):
            out += np.mean(mask)*abs(np.mean(correct[mask])-np.mean(confidence[mask]))
    return float(out)

def multiclass_brier_score(probs, y_true):
    onehot=np.eye(probs.shape[1])[y_true]
    return float(np.mean(np.sum((probs-onehot)**2,axis=1)))

def negative_log_likelihood(probs, y_true, eps=EPS):
    chosen=np.clip(probs[np.arange(len(y_true)),y_true],eps,1.)
    return float(-np.mean(np.log(chosen)))

def apply_temperature(probs, temperature, eps=EPS):
    if temperature<=0: raise ValueError("temperature must be > 0")
    logits=np.log(np.clip(probs,eps,1.))/temperature
    logits-=logits.max(axis=1,keepdims=True)
    exp=np.exp(logits)
    return exp/exp.sum(axis=1,keepdims=True)

def fit_temperature(probs_cal,y_cal,low=.08,high=4.,steps=1600):
    if low<=0 or high<=low or steps<2: raise ValueError("invalid temperature grid")
    candidates=np.geomspace(low,high,steps)
    losses=[negative_log_likelihood(apply_temperature(probs_cal,t),y_cal) for t in candidates]
    return float(candidates[int(np.argmin(losses))])

def reliability_table(probs,y_true,n_bins=10):
    confidence,correct=confidence_and_correctness(probs,y_true)
    edges=np.linspace(0.,1.,n_bins+1); rows=[]
    for i in range(n_bins):
        lo,hi=edges[i],edges[i+1]
        mask=(confidence>=lo)&((confidence<hi) if i<n_bins-1 else (confidence<=hi))
        if np.any(mask):
            rows.append({'lower':float(lo),'upper':float(hi),'count':int(mask.sum()),
                         'mean_confidence':float(confidence[mask].mean()),
                         'empirical_accuracy':float(correct[mask].mean())})
    return rows

def decision_threshold(reward_correct=1.,cost_wrong=9.,cost_abstain=.5):
    if reward_correct<0 or cost_wrong<0 or cost_abstain<0:
        raise ValueError("reward/cost magnitudes must be nonnegative")
    denom=reward_correct+cost_wrong
    if denom<=0: raise ValueError("reward_correct + cost_wrong must be positive")
    return float(np.clip((cost_wrong-cost_abstain)/denom,0.,1.))

def selective_policy(probs,y_true,threshold,reward_correct=1.,cost_wrong=9.,cost_abstain=.5):
    confidence,correct=confidence_and_correctness(probs,y_true)
    answer=confidence>=threshold
    utility=np.where(answer,np.where(correct,reward_correct,-cost_wrong),-cost_abstain)
    chosen=correct[answer]
    return {'coverage':float(answer.mean()),
            'selective_accuracy':float(chosen.mean()) if answer.any() else float('nan'),
            'selective_risk':float((~chosen).mean()) if answer.any() else float('nan'),
            'utility_per_case':float(utility.mean()),'accepted':int(answer.sum()),'abstained':int((~answer).sum())}

def risk_coverage_curve(probs,y_true):
    confidence,correct=confidence_and_correctness(probs,y_true)
    order=np.argsort(-confidence,kind='stable')
    k=np.arange(1,len(y_true)+1)
    return k/len(y_true),1.-np.cumsum(correct[order])/k
