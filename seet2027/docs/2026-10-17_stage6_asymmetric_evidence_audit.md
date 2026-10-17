# SEET Stage 6 technical revision — 2026-10-17

**Title (locked):** Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback.

## Changes supported by newly executed technical evidence

- Fixed the Stage 5 manuscript's residual three-arm methods contradiction. The **prospective** MBPP model protocol is exactly **four arms**: answer-first, explanation-first, test-aware, and evidence-first. There are 160 masked model-facing prompts across 20 underlying source tasks and two correct/defective candidate states. **No observed model replies**.
- Implemented an important **asymmetric evidence-certification safeguard**: a valid, specification-consistent counterexample can support rejecting a defective candidate, but a few passing examples cannot certify acceptance of an unbounded program. The MBPP scorer explicitly marks all acceptances as **uncertified**, while distinguishing a verdict that is correct on the published tests from its submitted evidence. Uncertified does not mean factually incorrect.
- Ran a fresh *retrospective*, deterministic published-test audit of a 20-task **developer-curated** MBPP slice: 60 published assertions tested on the manually chosen detectable mutants yielded **11 surviving passing checks and 49 defect-exposing checks**. **7/20** mutants had at least one of each. Because published assertions and mutants were preselected, this is an illustrative engineering feasibility result, **not a representative fault prevalence, LLM score, or educational outcome**.
- Source includes fail-closed tests for correct controls, invalid expected values, duplicates and contradictory acceptance. **31 automated tests passed** in the Stage 6 reproduction. Historical OpenCoderX aggregate arithmetic separately reproduces, but the original provider logs were not rerun here.
- The anonymous IEEE manuscript compiled to 10 main-text pages and 1 references page, with no overfull boxes or unresolved citations. The anonymous source and PDF are **not** published on the author-linked repository; preserved separately in the Overleaf deliverable.
- Human participants and human annotations: none. Excluded GreenUTest/UGreen entirely.

## Publication and evidence boundaries

A new, comparative, model-generated educational-feedback outcome has **not** been observed. The earlier 1,920 coding-campaign cells and their uncertainty diagnostics belong to previous research and cannot be copied as a new SEET result. The prospective primary endpoint remains valid diagnostic witness@3 for evidence-first vs a strong test-aware control on independent tasks, with false acceptance/rejection, deferral, and compute-cost safeguards. The 20 public MBPP tasks are too few and too selected for broad claims; there is no human learning measurement.

**SEET full Research Paper readiness is still blocked primarily on Significance and Soundness**, not typography or compilation. A new model experiment with real outputs, source-independent held-out tasks, and close-prior-art controls is essential. This document records a verified technical milestone, not research acceptance or superiority.

Last Stage 5 technical status commit: a117759317c1023334685415c347486579b3cb26.
