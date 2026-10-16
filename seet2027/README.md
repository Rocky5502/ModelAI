# ICSE 2027 SEET | Verification Literacy Research

Status: study design only, 16 October 2026. No participant data and no SEET results have been collected or claimed.

Working title: **Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback**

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

## Literature-grounded revision — October 16, 2026
The research question is **not** whether AI plus tests is a new tool. TraceMate (VL/HCC 2025), CREF (ISSTA 2024), and ProgFeed (PMLR 2026) already address important parts of that design space. The distinct *hypothesis* is that requiring learners to produce and justify diagnostic counterexamples improves subsequent independent, no-AI verification of both plausible wrong code and unfamiliar correct code. The hypothesis is falsifiable through a participant-randomized A/B/C comparison and blinded 0–12 transfer rubric. Do not claim novelty for ordinary hints, testing, or answer withholding alone.

Five ICSE SEET criteria: Relevance—software-engineering verification skills; Significance—difference between assisted completion and unassisted critique; Soundness—ethics-approved trial, blinded rating, preregistered primary contrast; Verifiability—public exemplar and locked method; Presentation—clear educational mechanism and evidence boundaries. Current blockers: *no approved human experiment or observed transfer outcomes*. Technical tests are not evidence of instructional efficacy.

The anonymous IEEE review manuscript and participant records remain **outside public GitHub**. Reference sources: https://proceedings.mlr.press/v339/heickal26a.html ; https://doi.org/10.1109/VL-HCC65237.2025.00035 ; https://doi.org/10.1016/j.caeai.2025.100537 .
