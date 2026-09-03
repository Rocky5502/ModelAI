# Suggested Rubric (100 points)

| Component | Points | Evidence |
|---|---:|---|
| Accuracy vs. confidence audit | 10 | Correct summary statistics, confident-error table, conceptual distinction |
| ECE implementation | 10 | Correct bin membership/weighting; unit tests pass |
| Brier score + reliability diagram | 10 | Correct metric and interpretable visualization |
| Temperature scaling | 12 | Correct transformation and calibration-only fitting |
| No test leakage + comparison | 8 | Test used once for final evaluation; interpretation is correct |
| Selective prediction metrics | 12 | Coverage/risk implementation and tests |
| Risk-coverage plot and reasoning | 8 | Correct curves; understands calibration vs ranking |
| Cost-sensitive threshold derivation | 8 | Correct derivation and implementation |
| Deployment comparison/recommendation | 12 | Raw vs calibrated utility/risk/coverage with defensible policy |
| Reliability memo | 10 | Clear limitations: binning, shift, ranking/accuracy, metric dependence |

## Grading notes
- Deduct heavily for tuning temperature or decision rules on test labels.
- Do not reward a reliability diagram without numerical calibration evidence.
- Accept small floating-point differences.
- Strong answers note that monotonic temperature scaling preserves class ranking/argmax.
