# Know When Not to Answer: Calibrating AI for Selective Prediction

**Chandan Kumar Sah · Beihang University** · [ORCID: 0009-0002-4017-7970](https://orcid.org/0009-0002-4017-7970)

[Assignment abstract and LaTeX source](paper/README.md) · [Plain-text abstract](paper/abstract.txt)

Accepted Model AI Assignment, 17th Symposium on Educational Advances in Artificial Intelligence (EAAI-27), co-located with AAAI-27, Montréal, Canada.

A CPU-only undergraduate AI/ML laboratory connecting probability quality to decisions. Students audit a digit classifier, implement calibration metrics, fit a temperature without test leakage, and decide when a model should answer or abstain.

## Start here

- **Students:** read the [assignment](assignment/student/assignment.md) and open the [guided notebook](assignment/student/assignment_starter.ipynb). Complete the eleven TODOs in [student_code.py](assignment/student/student_code.py).
- **Instructors:** read the [instructor guide](assignment/instructor/guide.md), [rubric](assignment/instructor/rubric.md), and [reference implementation](assignment/instructor/reference_solution.py). Distribute the student-only ZIP rather than this repository if you do not want to share solutions.
- **Researchers and adopters:** see [data provenance](assignment/data/DATA_PROVENANCE.md), [reference results](assignment/instructor/expected_results.json), [further reading](assignment/REFERENCES.md), and [reproducibility](assignment/REPRODUCIBILITY.md).

## Learning objectives

1. Distinguish accuracy from calibration.
2. Implement ECE, multiclass Brier score, NLL, and reliability diagrams.
3. Fit post-hoc temperature scaling on a held-out calibration split.
4. Distinguish within-example class-label invariance from cross-example confidence ranking and evaluate selective risk at different coverages.
5. Derive an answer/abstain threshold from explicit costs and evaluate deployment utility.
6. Critique probability quality, distribution shift, and the limits of abstention.

Core: 5–8 hours; optional model comparison: 30–45 minutes. No GPU, paid API, or external data download is required after installation.

## Quick start (source checkout)

Python 3.11–3.13 is recommended. The Git repository is source-based; generate the data once before opening the notebook. In the separate frozen camera-ready archive, this generation step is unnecessary.

```bash
git clone https://github.com/Rocky5502/ModelAI.git
cd ModelAI/assignment
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/prepare_data.py
python scripts/validate_package.py
jupyter notebook student/assignment_starter.ipynb
```

Student tests initially fail because the assessed functions are incomplete. After implementing them, run `python -m pytest -q tests/test_student.py`. Instructor validation runs reference tests only.

## At a glance

Frozen camera-ready reference results (540 test examples; seed 27):

| Metric | RF raw | RF calibrated | LR raw | LR calibrated |
| --- | ---: | ---: | ---: | ---: |
| Accuracy | 96.85% | 96.85% | 95.00% | 95.00% |
| Mean confidence | 68.09% | 94.86% | 98.03% | 94.46% |
| ECE (10 bins) | 0.2876 | 0.0256 | 0.0303 | 0.0183 |
| Brier | 0.1788 | 0.0510 | 0.0772 | 0.0671 |
| NLL | 0.4502 | 0.1057 | 0.1736 | 0.1358 |
| Utility per case at p=0.85 | -0.1194 | 0.7963 | 0.7343 | 0.7935 |

The accepted Random Forest lab is retained; logistic regression provides an optional naturally overconfident contrast on the identical split. The comparison is pedagogical, not a confirmatory benchmark. The constructed ranking reversal is an illustration, not a real-data performance claim. No classroom learning-effect study is claimed.

## Instructor distribution

From the assignment directory:

```bash
python scripts/prepare_data.py
python scripts/build_student_release.py
```

This builds a student-only archive without instructor solutions. Use the frozen camera-ready ZIP for exact grading artifacts; regenerated floating-point results may vary across software versions.

## Citation

Sah, Chandan Kumar. *Know When Not to Answer: Calibrating AI for Selective Prediction*. Accepted Model AI Assignment, EAAI-27 (2027). Publication details and official archive URL should be added once available.

## Licensing and history

See [licensing notes](assignment/LICENSE_NOTES.md). The earlier anonymous submission and internal planning documents remain in Git history and are not the current teaching edition. This repository's visibility is managed by its owner.
