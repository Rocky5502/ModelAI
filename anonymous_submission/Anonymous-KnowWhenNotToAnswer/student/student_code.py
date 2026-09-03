"""Functions students implement for Know When Not to Answer."""
from __future__ import annotations
import numpy as np

def expected_calibration_error(probs: np.ndarray, labels: np.ndarray, n_bins: int = 10) -> float:
    """Equal-width ECE over maximum predicted class confidence."""
    raise NotImplementedError

def brier_score(probs: np.ndarray, labels: np.ndarray) -> float:
    """Mean multiclass Brier score: sum_k (p_k - 1[y=k])^2, averaged over examples."""
    raise NotImplementedError

def temperature_scale(probs: np.ndarray, temperature: float) -> np.ndarray:
    """Return q_k proportional to p_k ** (1/temperature), normalized per row."""
    raise NotImplementedError

def selective_metrics(probs: np.ndarray, labels: np.ndarray, threshold: float) -> dict:
    """Return coverage and selective_risk when max probability >= threshold."""
    raise NotImplementedError

def cost_sensitive_threshold(correct_reward: float, wrong_cost: float, abstain_cost: float) -> float:
    """Derive c such that E[answer utility | confidence=c] equals -abstain_cost."""
    raise NotImplementedError
