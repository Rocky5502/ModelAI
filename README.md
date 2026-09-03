# ModelAI — EAAI-27 Model AI Assignment

Selected project: **Know When Not to Answer: Calibrating AI for Selective Prediction**.

## Current status
A complete anonymous review package has been built under `anonymous_submission/Anonymous-KnowWhenNotToAnswer/`, including the archive index, student handout, starter notebook/code, deterministic data, reference implementation, instructor guide, rubric, tests, reproducibility scripts, extensions, and 200-word anonymous abstract materials.

## Research/pedagogical design
The core intentionally uses a frozen, lightweight handwritten-digit classifier so class time is spent on AI reliability rather than GPU training. Students discover that the model is strongly underconfident, fit temperature scaling only on a held-out calibration split, and then use calibrated confidence in a cost-sensitive answer/abstain policy.

Reference snapshot (seed 27): raw test accuracy 0.9685, raw ECE 0.2876, calibrated ECE 0.0255, fitted temperature about 0.3125. At the cost-derived 0.85 threshold, calibrated coverage is about 0.8889 with selective risk about 0.0042.

## Blind-review boundary
Do **not** put author identity, this GitHub URL, or `development/DIFFERENTIATION_FROM_2024_IEEE.md` into the email review ZIP. The anonymous archive is self-contained.

## Validation
```bash
cd anonymous_submission/Anonymous-KnowWhenNotToAnswer
pip install -r requirements.txt
python scripts/generate_data.py
python scripts/validate_package.py
```

See `development/TRACK_CHECKLIST.md` for submission-administration status.