# Student laboratory

**Know When Not to Answer: Calibrating AI for Selective Prediction** — Chandan Kumar Sah, Beihang University (EAAI-27).

## Scenario and setup

A digit classifier is accurate, but its reported confidence may not represent the probability of correctness. Your task is to audit the probabilities, calibrate them using held-out data, and design an answer-or-abstain policy. Plan 5–8 hours. Prerequisites: basic supervised classification, probability, Python and arrays. Open the guided [notebook](assignment_starter.ipynb) and implement all eleven TODOs in [student_code.py](student_code.py). Use the calibration split to fit T and the test split only for final reporting.

## Tasks (100 points)

1. **Baseline audit (10):** Compute accuracy, top confidence, correctness and inspect five highest-confidence errors. Explain why accuracy does not imply calibrated confidence.
2. **Calibration metrics (20):** Implement ten-bin equal-width ECE, multiclass Brier (sum over classes), NLL (clip at epsilon) and reliability table. Include confidence 1 in the last bin; ignore empty bins. Plot empirical accuracy against average confidence.
3. **Calibrate (20):** Apply q_k proportional to p_k^(1/T) using stable log normalization. Fit T by calibration NLL on the supplied grid, then compare untouched test metrics. Explain label invariance and why test leakage invalidates evaluation.
4. **Selective prediction (15):** Compute rank-prefix coverage and risk, use stable input order for ties, and plot both real-data curves. Complete the [constructed ranking exercise](../extensions/ranking_counterexample.md). A strictly monotone scalar transformation preserves rank, but a multiclass vector transform need not preserve cross-example maximum-confidence ordering.
5. **Deployment (25):** Utility is +1 correct, −9 wrong, −0.5 abstain. Derive the threshold from expected utility before applying it. Compare coverage, selective risk and utility over all test rows. Risk is undefined if nothing is accepted.
6. **Confidence Detective memo (10):** In 150–250 words, explain what calibration fixes and cannot fix, why ECE is insufficient, how shift can affect conclusions and why abstention needs a cost model.

Optional: [two-model comparison](../extensions/model_comparison.md), [class-wise calibration](../extensions/classwise_calibration.md), [distribution shift](../extensions/distribution_shift.md).

Submit completed notebook, starter file, plots, checkpoint responses and memo. Restart and run all. Run `python -m pytest -q tests/test_student.py` from the assignment root. Tests initially fail until TODOs are implemented.
