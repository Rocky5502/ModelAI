"""Student starter functions. Complete each TODO; keep signatures unchanged."""
from __future__ import annotations
import numpy as np

def accuracy(probs,y_true):
    # TODO 1
    raise NotImplementedError

def confidence_and_correctness(probs,y_true):
    # TODO 2
    raise NotImplementedError

def expected_calibration_error(probs,y_true,n_bins=10):
    # TODO 3: equal-width confidence bins, weighted by bin frequency.
    raise NotImplementedError

def multiclass_brier_score(probs,y_true):
    # TODO 4
    raise NotImplementedError

def negative_log_likelihood(probs,y_true,eps=1e-12):
    # TODO 5
    raise NotImplementedError

def apply_temperature(probs,temperature,eps=1e-12):
    # TODO 6: q_k proportional to p_k**(1/T).
    raise NotImplementedError

def fit_temperature(probs_cal,y_cal,low=.08,high=4.,steps=1600):
    # TODO 7: choose T using calibration-set NLL only.
    raise NotImplementedError

def reliability_table(probs,y_true,n_bins=10):
    # TODO 8
    raise NotImplementedError

def decision_threshold(reward_correct=1.,cost_wrong=9.,cost_abstain=.5):
    # TODO 9: derive from expected utility before coding.
    raise NotImplementedError

def selective_policy(probs,y_true,threshold,reward_correct=1.,cost_wrong=9.,cost_abstain=.5):
    # TODO 10
    raise NotImplementedError

def risk_coverage_curve(probs,y_true):
    # TODO 11: sort by decreasing confidence and compute prefix risk/coverage.
    raise NotImplementedError
