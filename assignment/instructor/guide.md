# Instructor guide

**Course placement:** undergraduate AI/ML after supervised classification and probability. Core 5–8 hours; optional comparison 30–45 minutes; instructor setup about 20–40 minutes after environment installation. Use the student-only archive for distribution.

## Teaching sequence

- Before the lab, ask whether confidence of 0.9 should correspond to 90% empirical correctness.
- Part 1–2: separate label accuracy, probability quality and discrimination; have students check metric definitions on a tiny example.
- Part 3: fit a global temperature with calibration NLL only. Test results are for reporting. Explain numerical stability and label invariance.
- Part 4: distinguish a monotone scalar score mapping from normalized multiclass temperature scaling. Real-data rank effects are small. The constructed example has two predictions for class 0; the wrong case initially ranks above the correct case. At T=0.5, the respective top probabilities are about 0.703 and 0.749, so the ordering reverses. Risk at 50% coverage moves from 1 to 0; full coverage risk remains 0.5. This is an illustration, not benchmark evidence.
- Part 5: expected answer utility is 10p−9; abstention utility is −0.5. The cost-derived threshold is 0.85. Report risk and coverage jointly; utility averages all decisions.
- Part 6: assess the memo for conceptual understanding, not just output similarity. Calibration is not a guarantee under distribution shift.

## Scaffolding and variants

For introductory courses provide metric pseudocode and a temperature-grid skeleton; for advanced courses remove scaffolding and ask students to compare binning schemes or quantify uncertainty. Use the optional logistic-regression comparison on the identical split to show overconfidence versus underconfidence. The high-C model was selected for teaching contrast, not confirmatory model comparison. Avoid generalizing to all classifiers.

## Grading and reproducibility

Use the [rubric](rubric.md) and [reference implementation](reference_solution.py). Frozen expected results are in [expected_results.json](expected_results.json); regenerate metrics with scripts/reproduce_results.py. Do not expose solutions if using the lab for assessment. Student tests are deliberately incomplete relative to conceptual grading; check leakage and written explanations separately. No classroom effectiveness study is claimed.
