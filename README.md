# ARS — Affective-Relational Significance

**Technical companion to the ARS scientific portfolio — Candela García, 2026.**

ARS is a psychology-led computational research prototype for human–AI relationships. This repository presents selected, independently executable computational methods. The scientific rationale, mathematical model and proposed study are documented in the accompanying research portfolio.

## Repository contents

| Component | Purpose |
| --- | --- |
| [normalization.py](ars_methods/normalization.py) | Exact normalization of numerical responses |
| [partition.py](ars_methods/partition.py) | Deterministic participant-level partitioning for human calibration, human evaluation and held-out AI observations |
| [calibration.py](ars_methods/calibration.py) | Participant-balanced ordinal loss minimization over caller-supplied ordered threshold domains |
| [tests/](tests/) | Automated checks of the selected methods with artificial inputs |
| [notebooks/](notebooks/) | Standalone computational results analysis |

These methods are readable adaptations of selected components of the original implementation. The full instrument, ARS scoring engine, actual parameters and classification constraints are reserved. The calibration module operates on precomputed scores and externally supplied constraints.

## Run the technical repository

Python 3.12. The selected methods use only the standard library.

From the repository root:

```bash
python -m unittest discover -s tests -v
```

Ten automated checks pass on Python 3.12.16.

Example:

```python
from ars_methods.normalization import normalize_response

print(normalize_response(3))  # 1/2
```

## Computational notebook

[Open ARS_Computational_Experiments.ipynb](notebooks/ARS_Computational_Experiments.ipynb)

The notebook reproduces evaluation metrics using included aggregate synthetic data and presents selected findings from the original computational experiments. It does not rerun the reserved scoring engine or fit the original thresholds.

To execute locally:

```bash
python -m pip install notebook pandas matplotlib
python -m notebook notebooks/ARS_Computational_Experiments.ipynb
```

Run all cells in order. No external data or private modules are required.

## Interactive prototype

[Open ARS](https://ars-project-dnyy.onrender.com/)

Explore the Participant Workspace and Researcher Workspace with fictional inputs. Do not enter real personal or psychological information. The demo supports submission and revision during the original seven-day assessment window; this is not formal scientific assessment completion.

The Researcher Workspace provides six descriptive views: Overview, Participants, Comparative Analysis (H1–H4), Model Evaluation, Longitudinal Analysis, and Data & Export. It distinguishes self-reported positioning, computed significance and estimated positioning; AI interaction profiles are contextual descriptors, not scoring inputs. The export includes structured CSV/JSON and metadata within the authorised scope, with a MATLAB import script. The prototype does not perform inferential hypothesis testing or empirical calibration. Longitudinal visualisation is not a guarantee of study-length data retention; the public demo is not a formal longitudinal study.

## Scope and authorship

Independent research project by Candela García, with AI-assisted software development and verification. This is a research prototype, not an empirically validated or diagnostic instrument.

Copyright © 2026 Candela García. All rights reserved. Selected computational methods are provided for academic evaluation; the complete ARS instrument and scientific model are not distributed.
