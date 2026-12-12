# Optional extension: when confidence is too high

Time: 30–45 minutes. Use data/comparison_predictions.csv, from StandardScaler + logistic regression (C=100) trained on the same 718 digits as the forest. The model is a pedagogical contrast; alternative configurations were inspected during development, and no artificial probability sharpening is used.

Audit accuracy, confidence, ECE, Brier, NLL and reliability bins. Fit a separate temperature using only this model's calibration rows; compare test metrics, risk–coverage and utility at p=0.85. Explain both directions of calibration and why results do not generalize to all model families. Discuss class-wise calibration or shift. Do not claim that either calibration or utility must improve universally.
