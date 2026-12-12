import sys
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'instructor'))
import reference_solution as s

def test_accuracy_exact():
    p=np.array([[.8,.2],[.4,.6],[.7,.3]]); y=np.array([0,1,1])
    assert abs(s.accuracy(p,y)-2/3)<1e-12

def test_confidence_correctness():
    p=np.array([[.8,.2],[.4,.6]]); y=np.array([0,0])
    c,ok=s.confidence_and_correctness(p,y)
    assert np.allclose(c,[.8,.6]) and np.array_equal(ok,[True,False])

def test_ece_known_case():
    p=np.array([[.75,.25],[.75,.25],[.25,.75],[.25,.75]])
    y=np.array([0,1,1,0])
    assert abs(s.expected_calibration_error(p,y,4)-.25)<1e-12

def test_brier_known_case():
    assert abs(s.multiclass_brier_score(np.array([[.8,.2]]),np.array([0]))-.08)<1e-12

def test_temperature_identity_and_argmax():
    p=np.array([[.7,.2,.1],[.1,.2,.7]])
    assert np.allclose(s.apply_temperature(p,1.),p)
    assert np.array_equal(s.apply_temperature(p,.5).argmax(1),p.argmax(1))

def test_decision_threshold():
    assert abs(s.decision_threshold(1,9,.5)-.85)<1e-12

def test_policy_accounting():
    p=np.array([[.9,.1],[.6,.4],[.2,.8]]);y=np.array([0,1,0])
    out=s.selective_policy(p,y,.75,1,9,.5)
    assert out['accepted']==2 and out['abstained']==1 and abs(out['coverage']-2/3)<1e-12

def test_risk_coverage_shapes():
    p=np.array([[.9,.1],[.6,.4],[.2,.8]]);y=np.array([0,1,0])
    c,r=s.risk_coverage_curve(p,y)
    assert len(c)==len(y)==len(r) and np.isclose(c[-1],1.)

def test_nll():
    assert np.isclose(s.negative_log_likelihood(np.array([[.8,.2],[.25,.75]]),np.array([0,1])),-np.mean(np.log([.8,.75])))

def test_sharpen_soften():
    p=np.array([[.6,.3,.1]])
    assert s.apply_temperature(p,.5).max()>p.max()>s.apply_temperature(p,2.).max()

def test_invalid_temperature():
    import pytest
    with pytest.raises(ValueError): s.apply_temperature(np.array([[.5,.5]]),0)

def test_fit_temperature():
    p=np.array([[.55,.45],[.52,.48],[.45,.55],[.48,.52]]);y=np.array([0,0,1,1])
    t=s.fit_temperature(p,y,.08,4,500)
    assert s.negative_log_likelihood(s.apply_temperature(p,t),y)<s.negative_log_likelihood(p,y)

def test_generic_threshold():
    assert np.isclose(s.decision_threshold(2,8,0),.8)

def test_utility():
    p=np.array([[.9,.1],[.8,.2],[.55,.45]]);y=np.array([0,1,0])
    assert np.isclose(s.selective_policy(p,y,.75)['utility_per_case'],-8.5/3)

def test_frozen_reference_invariants():
    d=pd.read_csv(ROOT/'data/predictions.csv');t=d[d.split=='test']
    p=t[[f'p{i}' for i in range(10)]].to_numpy();y=t.label.to_numpy()
    assert abs(s.accuracy(p,y)-.9685185185185186)<1e-8
    assert abs(s.expected_calibration_error(p,y)-.2875931202571614)<2e-8

def test_real_data_ranking():
    d=pd.read_csv(ROOT/'data/predictions.csv');t=d[d.split=='test']
    p=t[[f'p{i}' for i in range(10)]].to_numpy();y=t.label.to_numpy()
    q=s.apply_temperature(p,.4)
    assert np.array_equal(p.argmax(1),q.argmax(1))
    c,r=s.risk_coverage_curve(p,y);d,v=s.risk_coverage_curve(q,y)
    assert np.allclose(c,d) and not np.allclose(r,v)

def test_constructed_ranking_reversal():
    p=np.array([[.60,.39,.01],[.55,.225,.225]]);y=np.array([1,0]);q=s.apply_temperature(p,.5)
    assert np.array_equal(p.argmax(1),q.argmax(1))
    assert p[0].max()>p[1].max() and q[0].max()<q[1].max()
    assert np.allclose(s.risk_coverage_curve(p,y)[1],[1,.5])
    assert np.allclose(s.risk_coverage_curve(q,y)[1],[0,.5])

def test_same_splits():
    a=pd.read_csv(ROOT/'data/predictions.csv');b=pd.read_csv(ROOT/'data/comparison_predictions.csv')
    assert a[['sample_id','split','label']].equals(b[['sample_id','split','label']])
    p=b[[f'p{i}' for i in range(10)]].to_numpy()
    assert np.isfinite(p).all() and (p>=0).all() and np.allclose(p.sum(1),1)

def test_comparison_direction():
    d=pd.read_csv(ROOT/'data/comparison_predictions.csv');ca=d[d.split=='calibration'];te=d[d.split=='test'];cols=[f'p{i}' for i in range(10)]
    p=te[cols].to_numpy();y=te.label.to_numpy()
    t=s.fit_temperature(ca[cols].to_numpy(),ca.label.to_numpy());q=s.apply_temperature(p,t)
    assert p.max(1).mean()>s.accuracy(p,y) and t>1
    assert np.array_equal(p.argmax(1),q.argmax(1))
    assert s.negative_log_likelihood(q,y)<s.negative_log_likelihood(p,y)
