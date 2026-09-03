# Teaching Notes and Learning Objectives

Target: undergraduate Intro AI/ML or Responsible AI; 5-8 student hours; 20-40 minutes instructor preparation.

Students should be able to: (1) distinguish discrimination from calibration; (2) compute and critique ECE and Brier score; (3) read reliability diagrams; (4) fit calibration only on held-out calibration data; (5) implement answer/abstain selective prediction; (6) derive cost-sensitive thresholds; and (7) identify limits from binning, ranking preservation, and distribution shift.

Concept map: `classification -> probabilities -> calibration audit -> post-hoc calibration -> selective prediction -> cost-sensitive decision`.

The fixed-model design is intentional: training is not the learning bottleneck. Frozen predictions keep attention on probabilistic reasoning and make the lab CPU-only and easy to adopt.

Technical validation is deterministic. No participant recruitment, survey, or fabricated classroom outcome is required or claimed.
