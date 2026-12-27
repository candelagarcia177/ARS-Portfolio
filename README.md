# ARS — Affective-Relational Significance

**Candela García · Independent research project · 2026**

ARS is a psychology-led psychocomputational research prototype investigating affective-relational significance across human and conversational AI referents. The accompanying scientific portfolio explains the theoretical rationale, mathematical formulation and proposed empirical research. This repository documents the technical architecture and provides selected executable computational methods.

[Interactive prototype](https://ars-project-dnyy.onrender.com/) · [Computational experiments](notebooks/ARS_Computational_Experiments.ipynb)

## 1. Architecture

```mermaid
flowchart TD
    Q["Research question: human–AI relational significance"] --> T["Convoy Model of Social Relations"]
    T --> H["HMT: participant-reported position"]
    T --> P["Structured assessment: 15 items / 10 properties"]
    P --> S["ARS: significance score"]
    P --> C["Central psychological constraints"]
    S --> A["ARP: ordinal classification"]
    C --> A
    H -. "Human reference labels for calibration only" .-> L["Constrained threshold learning"]
    S -. "Human development scores" .-> L
    C -. "Fixed constraints" .-> L
    L -->|"Frozen thresholds"| A
    H --> Y["Psychological investigation"]
    P --> Y
    S --> Y
    H --> M["Methodological investigation"]
    P --> M
    S --> M
    A --> M
    Y --- D["Longitudinal research design"]
    M --- D
    D --- R["Interactive research environment"]
    classDef psych fill:#fff,stroke:#b786a0,color:#222
    classDef comp fill:#fff,stroke:#9983b2,color:#222
    classDef neutral fill:#fff,stroke:#999,color:#222
    class Q,T,H,P,Y psych
    class S,C,A,L,M comp
    class D,R neutral
```

The diagram represents the scientific and computational architecture, not a deployment topology. HMT is a subjective reference criterion, not objective ground truth. ARS is a theory-driven score with a finite attainable set; ARP is an ordinal estimate. HMT is not an input to ARS or to frozen ARP inference.

The implementation separates assessment and visualisation, data management, the Python computational engine and offline calibration. The public repository contains selected adaptations rather than the complete application.

## 2. Research environments

| Workspace | Function |
| --- | --- |
| Participant | Interactive relational mapping and structured assessment. |
| Researcher | Descriptive exploration, model evaluation, longitudinal visualisation and structured export. |

The researcher workspace contains six views:

| View | Purpose |
| --- | --- |
| Research Overview | Sample characteristics, relational composition and assessment coverage. |
| Relational Analysis | Psychological comparison across human and AI referents and AI interaction profiles. |
| Model Evaluation | HMT–ARP correspondence, discrepancies, uncertainty, calibration and transfer evaluation. |
| Longitudinal Analysis | Temporal evolution of psychological and methodological outcomes at individual and population levels. |
| Participants | Individual relational networks, synchronised HMT, ARS and ARP maps, and assessment details. |
| Data Workspace | Structured datasets, data quality, traceability and authorised CSV/JSON export, with a MATLAB import script. |

Longitudinal analysis distinguishes psychological outcomes from methodological outcomes, with individual referent trajectories and population comparisons across observed occasions.

The comparative analysis framework is organised around four psychological dimensions: magnitude, reported positioning, configuration, and applicability/evaluability. AI interaction profiles describe context of use and are not scoring inputs. Predominantly instrumental use does not imply exclusive instrumental use.

**Demonstration scope.** Use fictional inputs, not real personal or psychological information. Assessments can be revised during their original seven-day window; submission is not formal research assessment completion. Empirical calibration is not displayed because the demonstration sample is insufficient for meaningful fitting. The demo does not perform inferential hypothesis testing or empirical validation. Longitudinal visualisation does not guarantee study-length data retention.

## 3. Repository and computational methods

| Path | Purpose |
| --- | --- |
| [`ars_methods/normalization.py`](ars_methods/normalization.py) | Exact normalisation of numerical responses. |
| [`ars_methods/partition.py`](ars_methods/partition.py) | Deterministic participant-level partitioning for human calibration, human evaluation and held-out AI observations. |
| [`ars_methods/calibration.py`](ars_methods/calibration.py) | Direct grid-search adaptation of participant-balanced ordinal loss minimisation using precomputed scores and caller-supplied thresholds and ceilings. |
| [`tests/`](tests/) | Automated verification using synthetic technical fixtures. |
| [`notebooks/`](notebooks/) | Computational experiment summaries and reproducible aggregate metric calculations. |

The public calibration method uses exact rational arithmetic, ordered threshold domains and deterministic tie-breaking. It rejects non-human calibration records and non-technical provenance labels. Participant partitioning keeps repeated observations of a participant together and excludes development AI observations from fitting. The original implementation uses a faster algebraic optimisation; the public adaptation evaluates candidates directly.

These modules do not reproduce the reserved scoring engine, psychological constraints or original parameter configuration.

## 4. Installation and verification

Python 3.12. The selected computational methods use only the standard library. From the repository root:

```bash
python -m unittest discover -s tests -v
```

The previously recorded verification reported ten passing automated checks on Python 3.12.16. See the [automated verification history](https://github.com/candelagarcia177/ARS-Portfolio/actions/workflows/verify-notebook.yml).

```python
from ars_methods.normalization import normalize_response

print(normalize_response(3))  # 1/2
```

## 5. Computational experiments

[Open the computational notebook](notebooks/ARS_Computational_Experiments.ipynb)

The notebook documents controlled mathematical behaviour, incomplete information, synthetic calibration and independent evaluation with a controlled synthetic label perturbation. It recalculates selected metrics from included aggregate synthetic outputs.

```bash
python -m pip install -r requirements-notebook.txt
python -m nbconvert --to notebook --execute notebooks/ARS_Computational_Experiments.ipynb --output ARS_Computational_Experiments.executed.ipynb
```

Run all cells in order. No external data or private modules are required. The notebook does not rerun the reserved scoring engine, generate the original dataset or fit the original thresholds. The proposed empirical comparison of three classifiers is distinct from the existing synthetic comparison of theoretical and calibrated ARP.

## 6. Reproducibility and authorship

The public methods and notebook calculations are independently executable within their stated scope. The complete instrument, original scoring engine, undisclosed parameter configurations and detailed classification constraints remain reserved. The scientific portfolio discloses selected mathematical specifications. Synthetic verification does not establish psychological validity, empirical predictive accuracy or cross-domain measurement equivalence.

Independent research project by Candela García. AI tools assisted mathematical formalisation, software development and technical verification, and supported learning and examination of alternative approaches. ARS is a research prototype, not an empirically validated or diagnostic instrument.

Copyright © 2026 Candela García. All rights reserved. Selected computational methods are provided for academic evaluation; the complete ARS instrument and scientific model are not distributed.
