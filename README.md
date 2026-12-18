# ARS — Affective-Relational Significance

**A psychology-led computational research prototype for human–AI relationships.**

## Research question

Can a conversational AI agent acquire psychological significance within a person's relational network, and can this significance be estimated computationally using a common framework for human and artificial referents?

ARS investigates this question through an assessment instrument, mathematical model and interactive prototype based on the Convoy Model of Social Relations.

## Scientific foundation

The Convoy Model describes personal relationships as a dynamic network shaped by closeness, importance and individual and contextual factors. Research using the Hierarchical Mapping Technique (HMT) informs the multidimensional representation.

ARS distinguishes three complementary representations:

- **ARS — Affective-Relational Significance:** the estimated magnitude of a referent's personal significance, beyond interaction frequency or instrumental utility.
- **ARP — Affective-Relational Position:** the estimated ordinal position within or outside the personal convoy.
- **HMT — Hierarchical Mapping Technique:** the participant's self-reported relational position, used as a declared comparison criterion rather than objective ground truth.

ARS does not assume that psychological significance entails a positive relationship, mutual emotion or dependency.

## System architecture

Conceptual workflow of the full research prototype:

```text
Relational assessment
         |
         v
Validation --> ARS estimation --> ARP classification --> Research analysis

Offline calibration:
Human development assessments + declared HMT
         |
         v
Constrained threshold search --> Experimental ARP candidate
                                      |
                                      v
                          Held-out human and AI evaluation
```

The prototype also handles incomplete-information bounds and longitudinal records. Experimental calibration does not activate a new model. The full scientific engine is reserved.

## Repository contents

| Component | Purpose |
| --- | --- |
| [normalization.py](ars_methods/normalization.py) | Exact normalization of numerical responses |
| [partition.py](ars_methods/partition.py) | Deterministic participant-level partitioning, separating human calibration, human evaluation and held-out AI observations |
| [calibration.py](ars_methods/calibration.py) | Participant-balanced ordinal loss minimization over caller-supplied ordered threshold domains |
| [tests/](tests/) | Reproducible checks of the selected methods with artificial inputs |

Calibration uses a readable direct-search adaptation of the private optimized algorithm, with precomputed scores and caller-supplied ordinal constraints. It does not compute ARS, derive those constraints or contain the instrument and actual model parameters.

## Reproduce the selected methods

Python 3.12. No external dependencies.

From the repository root:

```bash
python -m unittest discover -s tests -v
```

A simple example:

```python
from ars_methods.normalization import normalize_response

print(normalize_response(3))  # 1/2
```

Ten automated checks pass on Python 3.12.16. Internal comparisons with the original implementation also matched five normalization levels, 20 partition seeds and 30 synthetic optimization datasets. The private audit inputs are not distributed.

## Scientific notebook and interactive demo

**[Computational notebook](notebooks/ARS_Computational_Experiments.ipynb).** Presents selected synthetic experimental findings and reproduces evaluation metrics from included aggregate data. The reserved scoring engine and threshold optimisation are not rerun.

To run the notebook locally with Python 3.12, install its dependencies and open it in Jupyter:

```bash
python -m pip install notebook pandas matplotlib
python -m notebook notebooks/ARS_Computational_Experiments.ipynb
```

Run all cells in order. The notebook requires no external data files or private modules.

**[Interactive demo](https://ars-project-dnyy.onrender.com/).** Explore the Participant Workspace and Researcher Workspace with fictional inputs. Do not enter real personal or psychological information into the demonstration.

## Limitations

No empirical or psychometric validation has been conducted. Synthetic tests verify selected computational properties, not research hypotheses or equivalence between human and AI relationships. ARS is not a clinical or diagnostic tool.

## Contribution

**Candela García — Project author.** Research question, psychology-led conceptual framework, construct operationalization and scientific design. AI-assisted programming, documentation and computational verification were used in developing and preparing the prototype and its portfolio. Responsibility for the scientific decisions and interpretation remains with the project author.

## Selected references

- Antonucci, T. C., Ajrouch, K. J., & Birditt, K. S. (2014). The convoy model: Explaining social relations from a multidisciplinary perspective. *The Gerontologist, 54*(1), 82–92. [DOI](https://doi.org/10.1093/geront/gnt118)
- Fuller, H. R., Ajrouch, K. J., & Antonucci, T. C. (2020). The convoy model and later-life family relationships. *Journal of Family Theory & Review, 12*(2), 126–146. [DOI](https://doi.org/10.1111/jftr.12376)
- Töpfer, T., & Hollstein, B. (2021). Order of recall and meaning of closeness in collecting affective network data. *Social Networks, 65*, 124–140. [DOI](https://doi.org/10.1016/j.socnet.2020.12.006)

## Licensing

Copyright © 2026 Candela García. All rights reserved. This repository presents selected computational methods for academic evaluation. The complete ARS instrument and scientific model are not distributed.
