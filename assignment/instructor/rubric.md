# Analytic rubric (100 points)

| Component | Points | Full-credit evidence |
|---|---:|---|
| 1. Baseline audit | 10 | Correct accuracy, confidence, correctness, five error examples and interpretation |
| 2. ECE, Brier, NLL | 12 | Correct computations and interpretation |
| 2. Reliability diagram | 8 | Correct axes, diagonal, nonempty bins and diagnosis |
| 3. Calibration protocol | 15 | Fit T using calibration split only; report raw and calibrated test results |
| 3. Calibration interpretation | 5 | Explain unchanged predicted labels and probability quality |
| 4. Selective prediction | 8 | Correct prefix coverage/risk and explicit tie handling |
| 4. Ranking insight | 7 | Distinguish within-example class order from cross-example confidence; demonstrate constructed reversal and interpret small real-data change |
| 5. Cost threshold | 10 | Derivation yielding p=0.85 |
| 5. Deployment analysis | 15 | Coverage, risk, utility and justified recommendation |
| 6. Confidence Detective memo | 10 | Distinguishes metrics and ranking; addresses limitations, shift and abstention |

Optional model comparison is ungraded by default (30–45 min); instructors may substitute it or award bonus credit. Do not award full credit for hard-coded outputs. Test-label fitting requires correction and receives no calibration-protocol credit until corrected. Deduct for reporting risk without coverage, equating label invariance with ranking invariance, or claiming low ECE guarantees reliability. Risk at zero coverage is undefined; stable prefix tie-breaking need not equal a threshold policy.
