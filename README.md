# ARS — Affective-Relational Significance

**Candela García · Independent research project · 2026**

ARS is a psychology-led computational research prototype for investigating how conversational AI becomes affectively and relationally significant to individuals, and how its position within their relational networks compares with that of human referents. Drawing on the Convoy Model of Social Relations, it connects a psychological research question with a formal computational model and an interactive research environment.

[**Explore the interactive prototype**](https://ars-project-dnyy.onrender.com/) · [**View the computational experiments**](notebooks/ARS_Computational_Experiments.ipynb)

## 1. Research framework

The project addresses two complementary questions:

- **Psychological:** To what extent can conversational AI acquire affective-relational significance and occupy positions comparable to human relationships?
- **Computational:** Can psychologically grounded relational properties be formalised to estimate significance and predict relational positioning?

The framework distinguishes three complementary measures:

| Measure | What it represents |
| --- | --- |
| **HMT — Hierarchical Mapping Technique** | Participant-reported positioning of a referent within the relational network. |
| **ARS — Affective-Relational Significance** | A continuous, theory-driven estimate of relational significance. |
| **ARP — Affective-Relational Position** | An ordinal model estimate of relational positioning. |

HMT provides a subjective reference for evaluating ARP, not an objective ground truth. ARS and ARP remain distinct outputs. The accompanying scientific portfolio documents the theoretical rationale, mathematical formalisation and proposed empirical study.

## 2. Interactive research prototype

[Open ARS](https://ars-project-dnyy.onrender.com/)

The **Participant Workspace** demonstrates relational mapping and assessment. The **Researcher Workspace** organises the resulting information into six descriptive views:

| View | Purpose |
| --- | --- |
| Overview | Summarise the available assessments and sample composition. |
| Participants | Inspect individual relational networks and assessments. |
| Comparative Analysis | Explore the four research hypotheses through descriptive comparisons. |
| Model Evaluation | Compare observed HMT positioning with estimated ARP. |
| Longitudinal Analysis | Explore changes across available assessment occasions. |
| Data & Export | Access structured CSV/JSON data and metadata within the authorised scope, with a MATLAB import script. |

### From hypotheses to analysis

| Research hypothesis | Descriptive evidence displayed |
| --- | --- |
| **H1 — Significance.** AI relationships extending beyond exclusively instrumental use exhibit greater ARS, potentially reaching levels comparable to those of certain human referents. | ARS distributions by referent type and AI interaction profile, including within-participant comparisons with human referents. |
| **H2 — Positioning.** Exclusively instrumental AI referents tend to remain outside the personal convoy, whereas AI referents involved in personal relationships may occupy its different circles, attaining more central positions than certain human referents. | Separate HMT and ARP position distributions and comparisons with the participant's human referents. |
| **H3 — Applicability.** Exclusively instrumental AI relationships exhibit a higher frequency of non-applicability of relational properties than personal AI relationships. | Frequencies and proportions of non-applicable responses (NA) across interaction profiles; non-evaluable (NE) and unrecorded responses are distinguished. |
| **H4 — Configuration.** Human and AI relationships may attain comparable levels of ARS through different configurations of psychological properties. | Comparisons of relational property profiles within selected ARS ranges, without assuming statistical equivalence. |

AI interaction profiles describe the context of use; they are not inputs to the scoring model. The predominantly instrumental profile does not establish exclusive instrumental use.

**Demonstration scope.** Use fictional inputs, not real personal or psychological information. Assessments can be revised during their original seven-day window; submission is not formal research assessment completion. Empirical model calibration is not displayed in this version because the small demonstration sample is insufficient for meaningful calibration. The calibration methodology and computational framework have been developed; the demo does not perform inferential hypothesis testing or empirical validation. Longitudinal visualisation does not guarantee study-length data retention.

## 3. Computational implementation

This repository provides selected, independently executable adaptations of the original implementation. The full instrument, scoring engine, actual model parameters and classification constraints are reserved.

| Component | Purpose |
| --- | --- |
| [`normalization.py`](ars_methods/normalization.py) | Exact normalisation of numerical responses. |
| [`partition.py`](ars_methods/partition.py) | Deterministic participant-level partitioning for human calibration, human evaluation and held-out AI observations. |
| [`calibration.py`](ars_methods/calibration.py) | Participant-balanced ordinal loss minimisation over externally supplied ordered threshold domains and constraints, using precomputed scores. |
| [`tests/`](tests/) | Automated verification of the selected methods with artificial inputs. |
| [`notebooks/`](notebooks/) | Standalone computational results analysis. |

The supervised calibration procedure separates participants across partitions and reserves AI observations for held-out evaluation. This illustrates the calibration methodology without disclosing the original parameters or fitting the model to demonstration responses.

### Run the technical repository

Python 3.12. The selected methods use only the standard library. From the repository root:

```bash
python -m unittest discover -s tests -v
```

All ten automated checks pass on Python 3.12.16.

```python
from ars_methods.normalization import normalize_response

print(normalize_response(3))  # 1/2
```

## 4. Computational experiments

[**Open the notebook — ARS Computational Experiments**](notebooks/ARS_Computational_Experiments.ipynb)

The notebook examines mathematical behaviour, synthetic calibration and generalisation under a changed label mechanism. It presents selected findings of the original computational experiments and reproduces evaluation metrics using included aggregate synthetic data. In particular, improvement under the synthetic generating rule does not necessarily transfer when that rule changes.

To execute locally:

```bash
python -m pip install notebook pandas matplotlib
python -m notebook notebooks/ARS_Computational_Experiments.ipynb
```

Run all cells in order. No external data or private modules are required. The notebook does not rerun the reserved scoring engine or fit the original thresholds. These computational checks are not empirical evidence for H1–H4 or validation of a psychological instrument.

## 5. Scope and authorship

Independent research project by Candela García, with AI-assisted software development and verification. ARS is a research prototype, not an empirically validated or diagnostic instrument.

Copyright © 2026 Candela García. All rights reserved. Selected computational methods are provided for academic evaluation; the complete ARS instrument and scientific model are not distributed.
