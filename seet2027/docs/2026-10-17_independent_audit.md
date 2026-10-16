# SEET research audit — 17 October 2026

Title: Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback.

## Verified technical evidence
The deterministic synthetic source was rerun: 128 original artifacts (32 specifications, 8 defect families, 2 mirrored languages, correct and defective controls), 5,248 independent Java-versus-Python execution comparisons, 64 rendered Java candidate compilations, seven unit tests passed. The regenerated pilot summary had SHA256 d06c263f701cc7daf468eb16ccba6975387c38c81efaecae012d85745dfaa86a, identical to the original package.

At three probes the original 48 mirrored mutant outcomes reduce to 24 distinct specification groups: boundary heuristic 19/24 versus seeded uniform 16/24. Boundary-only=7; uniform-only=4. Template/family dependence is substantial. These are not model results.

A separate external-source technical feasibility slice uses 20 independent task IDs from Google Research sanitized MBPP, source Git blob a999d25df7e489e4c183cadfa5c0ecf557a702b6, licensed CC-BY-4.0 (https://github.com/google-research/google-research/tree/master/mbpp). On 60 published tests, all 20 source reference programs pass and all 20 deliberately test-detectable mutants fail at least one test. This developer-curated check is not a blinded or representative research sample; no learner or model effectiveness is inferred.

## Remaining scientific issues
Real LLM output comparisons have NOT RUN. No accessible model weights, GPU, or authorized paid model experiment was verified in this working environment. The educational contribution is measurable feedback evidence quality, NOT measured verification learning. Full Research Paper soundness/significance remains at risk without real, paired model results and robust unseen-source benchmarks. Original parameter variation is not an unseen family holdout.

Related work to compare: CREF (ISSTA 2024), TraceMate (VL/HCC 2025), ProgFeed (PMLR 2026), Qian et al. (2026). Avoid claims of AI-plus-tests novelty.

Anonymous IEEE manuscript is not uploaded to this public research branch. This document is a reproducibility-status report only.
