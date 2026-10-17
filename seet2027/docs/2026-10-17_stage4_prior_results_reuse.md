# Stage 4 — Pre-existing code-generation results as context (2026-10-17)

**Research title:** Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback.

Our previous completed code-generation and uncertainty campaigns contain empirical evidence that is relevant to the *motivation* for verification-supporting feedback. We must not disguise those results as a new human-free SEET experiment.

## Previously measured technical outcomes

- ExecRepoBench-120: four coding models and four methods, 1,920 model × method × task cells (120 distinct underlying tasks). Selected executable correctness under **RAG + Verify/Repair** versus **uncertainty-guided control**:
  - GPT-4o-mini: 39/120 versus 37/120, -1.7 percentage points (previous 95% CI [-5.0, 1.7]).
  - Gemini 2.5 Flash: 42/120 versus 44/120, +1.7 points ([-4.2, 7.5]).
  - Claude Sonnet 5: 88/120 versus 89/120, +0.8 points ([-4.2, 5.8]).
  - Qwen3-Coder-Plus: 73/120 versus 72/120, -0.8 points ([-4.2, 2.5]).
  - All paired intervals include zero. Previous uncertainty AUROCs ranged 0.596–0.692.
- CrossCodeEval-100, four languages: native completion exact match and edit/identifier metrics (not functional execution) are available from the original archived study; they are not treated as SEET feedback results.
- Separate coding-agent calibration development study: each of two clients resolved 20/30 candidates, a constant 0.35 risk score achieved failure AUROC 0.5, and a registered threshold routed 30/30 per client to abstain. No held-out effectiveness is inferred.

## Current SEET evidence, strictly separate

- 128 prior synthetic executable Python/Java pilot artifacts; 24 independent held-out specification groups across language mirrors, not 48 independent examples.
- A 20-task developer-curated MBPP executable feasibility tier; 20 deliberately detectable mutants do not constitute a representative test set.
- Four-mode feedback protocol prepared with 160 masked prompts but **zero real LLM teaching-feedback outputs obtained so far**.
- No student recruitment, no human annotations, no pedagogical learning outcome claims.

## Overlap and anonymity gate

Prior results are already reported in a distinct journal manuscript, and overlapping numerical tables may violate substantially overlapping submission policies even when explicitly described as historical. Do not claim them as a new SEET contribution. A separate author-only source map exists outside the anonymous Overleaf ZIP; the public project branch does not host the reviewer manuscript or author mapping. Check venue policy and disclose related work where required. A useful SEET contribution would be a **new secondary analysis** of archived code and feedback or a **new verified model-feedback comparison** using independent tasks and strong baselines, rather than simply reprinting the earlier correctness table.

**Working manuscript status:** IEEE 10+1 pages, archived-results context labeled historical, no new SEET model inference; full Research Paper Soundness remains blocked until targeted evidence exists.
