# Stage 8 — executable evidence and model-ledger hardening (17 October 2026)

**Research title:** Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback.

**Status:** Research methods / deterministic feasibility technically audited; core four-arm LLM feedback comparison **NOT RUN**. No human participants or human-learning outcomes.

## Implemented technical corrections

1. The independent reference oracle determines whether a proposed expected output is valid regardless of whether the candidate succeeds. A captured candidate-language exception on an input where the reference returns normally is now a separately labeled **exception witness**; a return-value mismatch is a **value witness**. Process timeout, unsupported source, and infrastructure failures are excluded as witnesses.
2. The model runner now preserves malformed raw responses and prevents model-generated JSON from forging provider metadata, elapsed timing, token usage or run identities.
3. Each observed model row must record the SHA-256 of its exact frozen prompt text. Missing or stale hashes invalidate trial completeness and cannot be mixed into a resumed experiment.
4. Eleven new regression tests validate exceptional behavior, integrity and frozen prompt hashes. Combined offline check: **42/42 unit tests** passed.
5. Anonymous IEEEtran paper rebuilt: **10 main-text pages + 1 bibliography page**. Page images inspected; no unresolved citations, overfull boxes or author identifiers identified.
6. Deterministic legacy audit preserved: 20 developer-curated MBPP tasks; 60 published checks on deliberately chosen mutants (11 pass, 49 fail, seven mixed). Archived coding-campaign aggregates checked arithmetically, **not** rerun against providers.

## Evidence and submission boundary

The new four-arm matrix still has 160 planned prompts per model trial and **zero** observed LLM responses. The benchmark is too small/curated to infer broader educational effectiveness. Earlier code-generation work remains historical context and could overlap the existing TOSEM submission; do not reclassify prior task cells as new SEET feedback outcomes.

No paid Hugging Face job was initiated (Jobs are metered) and no local LLM endpoint/weights were found in the ChatGPT working container. This does not establish that models are unavailable on the user's separate workstation.

The anonymous Overleaf submission and research source ZIP remain separate from this author-linked GitHub status record. Full empirical Research Paper readiness remains **NO-GO** pending meaningful paired model results and external validity checks.
