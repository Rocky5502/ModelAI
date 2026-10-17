# SEET Stage 7 — adversarial manuscript review (2026-10-17)

**Locked title:** Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback.

## What changed in the anonymous manuscript (not committed here)

A **100-check simulated multi-disciplinary review** (ten panels; not 100 actual professors) identified failures of construct validity, oracle adequacy, decision-evidence asymmetry, task independence, feedback baseline fairness and educational scope. The resulting anonymous IEEE research draft:
- Reframes deferral as *decision restraint* and reserves numeric calibration claims for genuine probability forecasts and outcomes.
- Formalizes an evidence ladder: well-formed check -> oracle-valid expected output -> refuting witness -> scope-justified accept/reject/defer.
- Adds a five-row table of machine-detectable feedback mistakes and **hypothetical, unmeasured** instructional risks.
- Clarifies Python/Java mirrors only belong to the original synthetic probe pilot; the proposed four-arm externally sourced MBPP feedback experiment is Python only.
- Corrects response-ledger policy: every scheduled model call must have a terminal record, even when parse fails or inference times out.
- Distinguishes oracle-relative agreement from a verified natural-language specification, test-suite success from whole-program proof, and historical OpenCoderX records from SEET-specific measurements.
- Rewrites the Discussion around falsifiable comparisons against a strong *test-aware* baseline, not rhetorical superiority.

## Reproduction status

Stage 7 cold offline reproduction: **31/31 unit tests passed** (7 synthetic + 24 external); 20 developer-curated MBPP problems, 60 published checks, 11 passing and 49 failing on selected deliberately defective candidates, seven mixed-failure mutants. Archived code-generation aggregates pass arithmetic checks only; no provider inference rerun. The anonymous IEEEtran PDF and pure Overleaf source compile to **10 main pages + 1 references page** with zero overfull text boxes or unresolved citations.

**Observed LLM feedback responses in the new four-arm experiment: 0.** Human participants: none. No claimed model superiority, educational intervention effect or learner improvement. Prior TOSEM/journal-result reuse must not be republished as a new independent effect. A 20-case, public, curated pilot is not a credible generalization sample. Research Paper significance and soundness remain blocked.

The anonymous manuscript and reviewer materials are supplied separately from this author-identifiable GitHub branch. No GreenUTest/UGreen components are part of this work.
