import numpy as np
from instructor.reference_solution import expected_calibration_error,brier_score,temperature_scale,selective_metrics,cost_sensitive_threshold

P=np.array([[0.8,0.2],[0.6,0.4],[0.4,0.6],[0.1,0.9]],float)
y=np.array([0,1,1,1])

def test_temperature_identity_and_rows():
    q=temperature_scale(P,1.0)
    assert np.allclose(q,P,atol=1e-9)
    assert np.allclose(q.sum(axis=1),1.0)

def test_temperature_preserves_argmax():
    assert np.array_equal(temperature_scale(P,0.5).argmax(1),P.argmax(1))

def test_brier_fixture():
    target=np.eye(2)[y]
    expected=np.mean(np.sum((P-target)**2,axis=1))
    assert abs(brier_score(P,y)-expected)<1e-10

def test_ece_fixture():
    val=expected_calibration_error(P,y,n_bins=2)
    assert 0<=val<=1
    assert abs(val-0.025)<1e-10

def test_selective_fixture():
    m=selective_metrics(P,y,0.75)
    assert abs(m['coverage']-0.5)<1e-12
    assert abs(m['selective_risk']-0.0)<1e-12

def test_cost_threshold():
    assert abs(cost_sensitive_threshold(1.0,9.0,0.5)-0.85)<1e-12
