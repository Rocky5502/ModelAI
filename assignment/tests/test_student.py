import sys
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'student'))
import student_code as s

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
