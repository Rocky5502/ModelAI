# ICSE 2027 SEET | Verification Literacy Research

Status: study design only, 16 October 2026. No participant data and no SEET results have been collected or claimed.

Working title: **Beyond Correct Code: Teaching Verification Literacy with Uncertainty-Aware AI Feedback**

## Scientific focus
Code-generation performance is NOT a measure of learning. Study whether evidence-aware AI feedback improves independent software-engineering verification skills on plausible but wrong AI-generated patches.

## Independent research questions
RQ1: Does evidence-aware tutoring improve held-out **no-AI verification transfer** over answer-first AI help?
RQ2: How does tutoring affect defect identification, discriminating-test design, and confidence calibration?
RQ3: Are differences moderated by experience or language, and what is the instructional cost?

## Methods
Three randomized conditions, common task inventory and base model:
* A: Answer-first AI helper.
* B: Explanation-first AI helper.
* C: Evidence-aware tutor: predict behavior, locate uncertain assumption, propose discriminating test, examine evidence, only then view possible correction.

Recruit learners only after required ethics clearance and informed consent. Pretest, training session, balanced unseen **no-AI** transfer items. Primary measurement 0–12 blinded rubric: behavioral contract reasoning, defect localization, discriminating test choice, evidence-based acceptance (each 0–3). Have independent educators validate task difficulty and grade rubric reliability. Intention-to-treat difference between C and A adjusted for baseline; interval estimates; task and participant clustering, sensitivity to attrition. Secondary: misleading-patch false acceptance, Brier score for learners' own confidence, appropriate evidence selection, latency.

Start with Python and Java. Only add TypeScript if controlled task matching and statistical power permit. Five to seven languages is not a substitute for sufficient human evidence.

Freeze allocation, task bank, hidden executable oracles, rubric, prompt variants and analysis script before the main study. Collect real data; publish positive, null or negative findings fairly. Do not reuse prior project's outcome measures as human learning outcomes. Keep paper anonymous.

## Reuse inventory
* ModelAI: existing education-assignment development and rubric infrastructure (different core student task; do not claim this is the intervention).
* OCX_Uncertainty / OpenCoderX: uncertainty and verification concepts, candidate patch and executable evidence infrastructure. Reuse with attribution and adaptation.
* OpenCoderX-E: candidate verification design, but pilot pending; do not adopt its unverified claims.
* GreenUTest: test-quality and oracle concepts, not validated educational outcomes.

## Prior work to verify/cite
* DOI 10.1016/j.caeai.2025.100537 — performance-learning dissociation, controlled comparison.
* DOI 10.1016/j.caeai.2025.100527 — guided vs unrestricted AI assistance.
* DOI 10.1109/AIware69974.2025.00016 — novice/intermediate AI-assisted programming.
* DOI 10.1186/s41239-024-00446-5 — empirical study of ChatGPT programming behavior.

## Go/no-go gate by October 23 AoE
Without ethical permission, participants, measured outcomes and validation, DO NOT submit a paper claiming gains in student learning. Pivot to an appropriately scoped empirical benchmark of *feedback quality* with independently reviewed labels and real data, or defer submission.

## Paper format
IEEEtran 10pt conference, 10 pages text + up to 2 references, double-anonymous; data availability statement and verified bibliography mandatory.
