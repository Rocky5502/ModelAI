# Constructed ranking counterexample (core Part 4)

| Example | p0 | p1 | p2 | True class |
|---|---:|---:|---:|---:|
| A | 0.60 | 0.39 | 0.01 | 1 |
| B | 0.55 | 0.225 | 0.225 | 0 |

Both predict class 0. Apply T=0.5 (square and normalize each row). Compute top confidences, compare the rank order, and compute selective risk at 50% and 100% coverage before and after. Explain why label invariance does not imply rank invariance. T is illustrative, not fitted. Real-data rank effects may be small; this exercise does not show that calibration generally improves ranking.
