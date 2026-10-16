# ICSE 2027 SEET — Verification-Supporting AI Feedback Research

**Working title:** *Beyond Correct Code: Understanding Verification Literacy with Uncertainty-Aware AI Feedback*

**Current evidence boundary (16 October 2026):** Human-free, fully executable **feedback-quality benchmark** and deterministic technical pilot. No human recruitment or participant study is needed. No observed human learning gains or model-comparison outcomes are claimed.

## Scientific positioning
The title names *verification literacy* as an educational target, but the directly measured unit is the **AI-produced feedback artifact**. Machine-verifiable questions include: Are proposed expected outputs specification-correct? Do tests expose a real defect? Does the verdict mistakenly accept defective code or reject correct code? Does the model defer when uncertain? These technical outcomes **cannot establish changes in student skills**.

## Human-free study
* RQ1: Can feedback quality be automatically audited with executable reference semantics and balanced correct/defective controls?
* RQ2: Do evidence-first feedback instructions improve valid diagnostic evidence versus answer-first and explanation-first prompting on paired tasks? **LLM executions pending.**
* RQ3: Are results robust across programming languages, mutation families, limited test budgets, and parameter changes? **LLM executions pending.**

## Observed deterministic technical pilot
The internally checked task bank consists of eight semantic defect families, four seeded parameter variations, two programming languages (Python and Java), and paired correct/defective candidates: **128 artifacts**, including **64 correct controls** and **64 mutants**. The bounded domain is the 41 integers from -20 through 20.

Cross-implementation checking completed **5,248 Java-runner/Python-reference observations**; **64 rendered Java candidate snippets compiled**; generated Python sources were checked over all bounded inputs. At three probes, the held-out deterministic methods exposed: repeated-zero **14/48**, seeded uniform **32/48**, specification-boundary heuristic **38/48**, and a **privileged** hidden-oracle upper bound **48/48** mutant mirrors. The boundary heuristic failed all six absolute-distance mutant mirrors, demonstrating an important negative case. These values are **test-harness/probe-selection results only**, not LLM feedback, teaching effectiveness, or independent statistical samples across mirrored languages.

## Ethical, reproducibility and anonymity boundaries
This independent benchmark needs no participants, recruitment, questionnaires, human annotations, classroom access, or human-subject study. The remaining experiment uses purely automated model prompts, reference oracles, and measured outputs. LLM comparisons remain unexecuted until actual model access is provisioned. This public status page does not publish a reviewer PDF, submission link, or identifying manuscript metadata. The anonymous manuscript and full controlled benchmark source are packaged separately for submission.

Nearest comparisons that must be acknowledged: CREF/TutorCode (ISSTA 2024), TraceMate (VL/HCC 2025), and ProgFeed (PMLR 2026). AI plus tests is not itself the claimed innovation. No GreenUTest components or results are used.

## Current acceptance-critical work
Run controlled, resource-bounded model comparisons and commit **actual** machine-verifiable output records before claiming RQ2/RQ3 effects. Otherwise, the package remains a technical benchmark/pilot, and a full Research Paper faces substantial soundness/significance risk.
