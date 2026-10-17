# ICSE 2027 SEET — Stage 3 Scientific Status (2026-10-17)

**Locked title:** Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback.

The human-free project is now a technical audit and four-arm experimental design; it does **NOT** contain measured LLM-feedback superiority or learner outcomes. The central claim is limited to machine-verifiable evidence properties of feedback. This branch keeps a status summary only; the anonymous IEEE manuscript is intentionally not committed to an identity-linked repository.

## Completed and independently rechecked

- The original synthetic benchmark reproduces: 128 mirrored Python/Java code artifacts from 32 specifications and eight fault families; 5,248 Java–Python oracle comparisons, 64 Java snippet compilations, seven original test cases.
- A distinct developer-curated technical feasibility slice uses **20 unique source tasks** from Google Research's CC-BY-4.0 MBPP sanitized set, 20 correct source programs, 20 deliberately mutated candidates and 60 published tests. All 20 correct originals passed; each of 20 selected mutants was detected by a published test. These were *selected for detectability*, not representative of independent errors.
- Stage 3 adds a strong **test-aware** comparator to answer-first, explanation-first and evidence-first arms: **160 masked prompts** = 20 source tasks × two states × four modes.
- Stage 3 adds a localhost-only inference runner, a complete 160-cell fail-closed ledger, grounded-versus-unsupported verdict separation, task-grouped paired analysis, and 16 passing external-tier unit tests. Combined with seven original tests, **23/23 automated tests passed**.
- The anonymous IEEE manuscript compiled to **10 pages of main text + 1 page of references**, inside the SEET 10+2 bound.

## Still NOT RUN / blocked

- **0 actual LLM feedback responses have been collected in this session.** No local model server or model weights were available inside the ChatGPT working container. This does not imply that models are unavailable on the user's separate workstation.
- No student participants, no human annotation, no classroom study, and no measured learning outcomes. None are required for the computational protocol.
- 160 *planned* prompts are not 160 *observed* responses. No model claim, confidence interval, significance result or educational efficacy conclusion is reported.
- The 20-item MBPP feasibility slice is public, manually selected and evaluated using three published tests per task; stronger source-independent and oracle-validated confirmatory tasks would be needed for generalization.

## Primary future comparison

Evidence-first versus **test-aware** feedback on valid diagnostic witness@3, with matched task/model/budget and correct-code false rejection, defective-code false acceptance, grounded rejection, deferral, latency and token cost reported jointly. Unit of independence: original task ID. The full Stage 3 source, run receipts and anonymous paper remain in the locally generated Overleaf/artifact ZIP rather than in this author-identifying public branch.

Nearest relevant literature: [CREF (ISSTA 2024)](https://2024.issta.org/details/issta-2024-papers/71/CREF-An-LLM-based-Conversational-Software-Repair-Framework-for-Programming-Tutors), [TraceMate (VL/HCC 2025)](https://conf.researchr.org/details/vlhcc-2025/vlhcc-2025-research-papers/26/TraceMate-Collaborating-with-AI-in-Test-Driven-Programming), and [ProgFeed (PMLR 2026)](https://proceedings.mlr.press/v339/heickal26a.html).

**Publication gate:** Full SEET Research Paper soundness/significance cannot be judged satisfactory on this technical pilot without observed, paired model-level outcomes and stronger independent evaluations.
