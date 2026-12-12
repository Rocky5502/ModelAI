# Know When Not to Answer
### Calibrating AI for Selective Prediction

[![EAAI-27](https://img.shields.io/badge/EAAI--27-Model%20AI%20Assignment-233E58)](https://modelai.gettysburg.edu/)
[![Validation](https://github.com/Rocky5502/ModelAI/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Rocky5502/ModelAI/actions/workflows/validate.yml)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB)](assignment/requirements-reproducibility.txt)
[![MIT code license](https://img.shields.io/badge/Code%20license-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0002--4017--7970-A6CE39)](https://orcid.org/0009-0002-4017-7970)

**Chandan Kumar Sah** · Beihang University, Beijing, China

Accepted Model AI Assignment · 17th Symposium on Educational Advances in Artificial Intelligence (EAAI-27), co-located with AAAI-27 · Montréal, Canada · 2027

[Assignment overview](assignment/index.html) · [Abstract and LaTeX](paper/README.md) · [Student notebook](assignment/student/assignment_starter.ipynb) · [Instructor guide](assignment/instructor/guide.md) · [Cite this work](#citation)

## Overview

Accuracy alone does not establish whether a model's confidence deserves a probabilistic interpretation. This hands-on laboratory teaches students to audit prediction probabilities, calibrate a classifier on held-out data, and decide when to answer or abstain under asymmetric costs.

| Teaching profile | Details |
| --- | --- |
| Audience | Undergraduate introductory AI or machine learning |
| Prerequisites | Python, arrays, probability, supervised classification |
| Duration | 5–8 hours; optional model comparison 30–45 minutes |
| Hardware | Standard CPU laptop; no GPU or paid API |
| Data | scikit-learn handwritten digits (1,797 examples) |
| Assessment | Eleven implementation tasks, visual analysis and a short reliability memo |

**Instructor note:** this repository includes reference solutions and expected results. For graded coursework, distribute the student-only archive rather than the complete repository.

## Learning pathway

```mermaid
flowchart LR
    A["Audit predictions"] --> B["Measure calibration"]
    B --> C["Fit temperature"]
    C --> D["Analyze risk & coverage"]
    D --> E["Answer or abstain"]
    E --> F["Reflect on limitations"]
```

Students implement ECE, multiclass Brier score and NLL; construct reliability diagrams; fit temperature scaling on a calibration partition; distinguish within-example class-label invariance from cross-example confidence ranking; and derive a cost-sensitive decision threshold.

## Quick start

The pinned reproducibility environment uses Python 3.13. The repository regenerates the prediction tables from scikit-learn; no external dataset download is needed after dependency installation.

```bash
git clone https://github.com/Rocky5502/ModelAI.git
cd ModelAI/assignment
python -m venv .venv
```

Activate the environment: on macOS/Linux run `source .venv/bin/activate`; on Windows PowerShell run `.venv\Scripts\Activate.ps1`.

```bash
python -m pip install -r requirements.txt -r requirements-reproducibility.txt
python scripts/prepare_data.py
jupyter notebook student/assignment_starter.ipynb
```

Complete the TODO functions in `student/student_code.py`. Restart and run all notebook cells after implementing the functions. Run the student tests from the assignment directory:

```bash
python -m pytest -q tests/test_student.py
```

The unmodified starter deliberately raises `NotImplementedError`; failing student tests are expected until the tasks are completed.

## Teaching materials

| Resource | Purpose |
| --- | --- |
| [Student handout](assignment/student/assignment.md) | Tasks and deliverables |
| [Guided Jupyter notebook](assignment/student/assignment_starter.ipynb) | Explanations, scaffolding and checkpoints |
| [Starter code](assignment/student/student_code.py) | Eleven assessed functions |
| [Instructor guide](assignment/instructor/guide.md) | Teaching sequence and adoption advice |
| [Rubric](assignment/instructor/rubric.md) | 100-point assessment |
| [Reference implementation](assignment/instructor/reference_solution.py) | Instructor solutions |
| [Model comparison](assignment/extensions/model_comparison.md) | Underconfidence versus overconfidence |
| [Ranking counterexample](assignment/extensions/ranking_counterexample.md) | Multiclass temperature-scaling insight |
| [Further reading](assignment/REFERENCES.md) | Technical background |

## Reference results

Frozen camera-ready reference values (540 held-out test examples, seed 27). RF = Random Forest; LR = logistic regression.

| Metric | RF raw | RF calibrated | LR raw | LR calibrated |
| --- | ---: | ---: | ---: | ---: |
| Accuracy ↑ | 96.85% | 96.85% | 95.00% | 95.00% |
| Mean confidence | 68.09% | 94.86% | 98.03% | 94.46% |
| ECE ↓ | 0.2876 | **0.0256** | 0.0303 | **0.0183** |
| Brier ↓ | 0.1788 | **0.0510** | 0.0772 | **0.0671** |
| NLL ↓ | 0.4502 | **0.1057** | 0.1736 | **0.1358** |
| Utility per case ↑ | −0.1194 | **0.7963** | 0.7343 | **0.7935** |

Utility uses +1 for a correct answer, −9 for an incorrect answer and −0.5 for abstention. The decision threshold is 0.85 under the calibrated-probability assumption.

The Random Forest core is retained from the accepted assignment. Logistic regression is an optional teaching contrast. Positive temperature scaling preserves the predicted class within each example, but need not preserve the ranking of maximum confidence across multiclass examples. The constructed ranking reversal illustrates this distinction; it is not a real-data performance claim.

## Validation and instructor distribution

From the `assignment/` directory after preparing data:

```bash
python scripts/validate_package.py
python scripts/reproduce_results.py
python scripts/check_notebook.py
python scripts/build_student_release.py
```

The notebook check executes a temporary copy with reference functions, leaving the student notebook and starter code unchanged. The student-only archive is created at `student_release.zip` in the repository root. Successful GitHub Actions runs also provide it as a workflow artifact, subject to artifact retention and GitHub download requirements.

See [reproducibility instructions](assignment/REPRODUCIBILITY.md), [data provenance](assignment/data/DATA_PROVENANCE.md) and [frozen expected results](assignment/instructor/expected_results.json). Regenerated results may differ slightly across environments. This repository is the editable source edition, not a mirror of every PDF or binary in the frozen camera-ready archive.

## Limitations

- Small handwritten-digit dataset, not a comprehensive evaluation of deployment reliability.
- The two-model contrast was selected for teaching; it is not a confirmatory benchmark.
- Calibration quality depends on metrics, bins and distribution; test-set improvement is not guaranteed.
- No classroom learning-effect study has been conducted.

## Citation

Please cite the accepted assignment when adapting the materials, and cite the repository using [CITATION.cff](CITATION.cff).

```bibtex
@misc{sah2027know,
  author       = {Sah, Chandan Kumar},
  title        = {Know When Not to Answer: Calibrating AI for Selective Prediction},
  year         = {2027},
  howpublished = {Accepted Model AI Assignment, EAAI-27},
  url          = {https://github.com/Rocky5502/ModelAI}
}
```

This is a provisional citation until official publication metadata becomes available. No DOI or proceedings pagination is asserted.

## License and contributions

Original software is distributed under the [MIT License](LICENSE). Educational prose, manuscript text and third-party materials have separate terms; see [licensing and attribution](assignment/LICENSE_NOTES.md). Dataset attribution is in [DATA_PROVENANCE.md](assignment/data/DATA_PROVENANCE.md).

Contributions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md), [CHANGELOG.md](CHANGELOG.md) and [SUPPORT.md](SUPPORT.md).

**Contact:** Chandan Kumar Sah · [sahchandan98@buaa.edu.cn](mailto:sahchandan98@buaa.edu.cn) · [ORCID](https://orcid.org/0009-0002-4017-7970).
