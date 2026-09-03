# ModelAI — EAAI-27 Model AI Assignment Development

Development repository for an EAAI-27 Special Track: Model AI Assignments submission.

> **Current stage:** candidate selection. Full assignment development intentionally waits until one concept is selected.

## Official-track constraints verified (2026-09-03)

- Model AI Assignments are submitted as an **anonymous assignment archive** plus an **anonymous 200-word AAAI-format abstract**.
- Assignment materials must be packaged in a directory containing `index.html`, then zipped and emailed according to the Model AI Assignments instructions.
- The archive emphasizes assignments that are **adoptable, engaging, and flexible/scalable**.
- EAAI-27 Model AI Assignment deadline: **September 8, 2026, 11:59 PM UTC-12**.
- Accepted assignments require an in-person EAAI presentation.
- The submission copy must remain anonymous for blind review; this development repository should therefore **not be linked from the anonymous review package**.

## Candidate assignments

### A. Know When Not to Answer: Calibrating AI for Selective Prediction — RECOMMENDED

Students turn raw model scores into trustworthy decisions. Starting from a compact classification task with provided predictions, they measure accuracy versus confidence, build reliability diagrams, compute Brier score / ECE, apply post-hoc calibration, and implement an abstention policy. A final challenge asks them to maximize a transparent utility score where confident mistakes cost more than abstentions.

**Core AI concepts:** probabilistic prediction, uncertainty, calibration, model evaluation, decision thresholds, selective prediction, risk–coverage trade-offs.

**Audience:** undergraduate Introduction to AI / Machine Learning; optional early-graduate extensions.

**Estimated student time:** 5–8 hours core; 2–4 hours advanced extension.

**Why it stands out:** the current public Model AI archive contains LLM prompting/ranking activities but no assignment centered on calibration, confidence, uncertainty, or abstention. The assignment is API-free in its core form, deterministic, lightweight, autogradable, and easy to adopt.

**Advanced extensions:** temperature scaling, distribution shift, class-wise calibration, optional LLM-confidence audit using cached outputs.

### B. Hallucination Hunt: Auditing LLM Confidence Without Trusting the LLM

Students receive a reproducible bank of questions and cached outputs from one or more LLMs. They compare verbalized confidence, self-consistency across samples, and a simple learned calibrator; then design an answer/abstain policy. Live API calls are optional, never required.

**Core AI concepts:** LLM evaluation, stochastic sampling, uncertainty elicitation, calibration, failure prediction, reproducibility.

**Audience:** intermediate undergraduate AI/NLP or early graduate AI.

**Estimated student time:** 6–9 hours core.

**Strength:** highly timely and engaging; directly teaches why fluent explanations and stated confidence should not be equated with correctness.

**Risk:** slightly less reusable than Candidate A because LLM outputs and APIs evolve; cached outputs mitigate this.

### C. Shift Happens: Detecting Distribution Shift Through Model Uncertainty

Students train or use a lightweight classifier on a familiar dataset, then confront corrupted and out-of-distribution examples. They compare maximum probability, entropy, and calibrated confidence as warning signals, visualize failures, and build a reject option that trades coverage for reliability.

**Core AI concepts:** generalization, distribution shift, OOD detection, predictive uncertainty, calibration, selective prediction.

**Audience:** undergraduate machine learning / Introduction to AI.

**Estimated student time:** 6–8 hours core.

**Strength:** visually compelling, API-free, robustly reproducible, and bridges standard ML concepts with modern trustworthy-AI practice.

**Risk:** OOD detection is broader and can become technically diffuse unless carefully scoped.

## Differentiation from the 2024 IEEE CSEE&T paper

The prior paper, *Navigating the AI Frontier: A Critical Literature Review on Integrating Artificial Intelligence into Software Engineering Education* (CSEE&T 2024, DOI 10.1109/CSEET62301.2024.10663054), is a literature review about incorporating AI/LLMs into software-engineering education. The proposed Model AI Assignment is intentionally different: it is a hands-on AI-learning artifact whose central intellectual content is uncertainty/calibration/selective decision-making, not curriculum integration, software-engineering pedagogy, or a review of AI-in-education practices. Continuity is limited to the broad motivation that students should understand modern AI systems responsibly; no prior text, figures, taxonomy, methods, or empirical claims will be reused.

## Selection recommendation

**Choose Candidate A.** It best balances novelty in the Model AI archive, educational depth, low setup friction, deterministic evaluation, broad course adoption, and feasibility for a complete submission-quality package on a one-day build schedule.
