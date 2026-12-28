# ARS — Affective-Relational Significance

**Candela García · Independent research project · 2026**

ARS is a psychocomputational research prototype investigating affective-relational significance across human and conversational AI referents. This repository presents its technical architecture and selected executable methods. The accompanying scientific portfolio details the theoretical framework, mathematical specification and research design.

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

HMT is a subjective reference criterion, not objective ground truth. ARS is a theory-driven score with a finite attainable set; ARP is an ordinal estimate. HMT is not an input to ARS or frozen ARP inference.

The implementation separates assessment and visualisation, data management, the Python computational engine and offline calibration.

## 2. Research environments

The **Participant Workspace** supports relational mapping and assessment. The **Researcher Workspace** provides six views:

| View | Purpose |
| --- | --- |
| Research Overview | Sample characteristics and assessment coverage. |
| Relational Analysis | Human–AI comparisons of magnitude, positioning, configuration and applicability/evaluability. |
| Model Evaluation | HMT–ARP correspondence, discrepancies, uncertainty, calibration and transfer framework. |
| Longitudinal Analysis | Individual and population trajectories across observed occasions. |
| Participants | Individual assessments and synchronised HMT, ARS and ARP maps. |
| Data Workspace | Data quality, traceability, authorised CSV/JSON export and MATLAB import script. |

AI interaction profiles describe context of use, not scoring inputs. Predominantly instrumental use does not imply exclusive instrumental use.

**Demonstration scope.** Descriptive exploration; empirical calibration and inferential analysis are not enabled. Assessments can be revised within their original seven-day window; submission is not formal research assessment completion, and study-length retention is not guaranteed. Please do not enter personal or sensitive information in the public demonstration.

## 3. Computational methods

| Path | Purpose |
| --- | --- |
| [`ars_methods/normalization.py`](ars_methods/normalization.py) | Exact normalisation of numerical responses. |
| [`ars_methods/partition.py`](ars_methods/partition.py) | Deterministic participant-level partitioning for human calibration, human evaluation and held-out AI observations. |
| [`ars_methods/calibration.py`](ars_methods/calibration.py) | Direct grid-search adaptation of participant-balanced ordinal loss minimisation. |
| [`tests/`](tests/) | Automated checks using synthetic technical fixtures. |
| [`notebooks/`](notebooks/) | Experiment summaries and reproducible aggregate metric calculations. |

The calibration adaptation uses precomputed scores, caller-supplied threshold domains and ceilings, exact arithmetic and deterministic tie-breaking. It accepts synthetic human calibration records only. Participant-level partitioning keeps repeated observations together and excludes development AI observations from fitting. The original implementation uses a faster algebraic optimisation.

## 4. Run and verify

Python 3.12. Public methods use only the standard library. Run the tests from the repository root:

```bash
python -m unittest discover -s tests -v
```

Ten checks passed in the recorded verification on Python 3.12.16; see the [automated verification history](https://github.com/candelagarcia177/ARS-Portfolio/actions/workflows/verify-notebook.yml).

[Open the computational notebook](notebooks/ARS_Computational_Experiments.ipynb). It reports controlled model checks, synthetic calibration and independent evaluation, and recalculates metrics from included aggregate outputs.

```bash
python -m pip install -r requirements-notebook.txt
python -m nbconvert --to notebook --execute notebooks/ARS_Computational_Experiments.ipynb --output ARS_Computational_Experiments.executed.ipynb
```

No external data or private modules are needed for the public calculations.

## 5. Scope and authorship

The complete instrument, original scoring engine, undisclosed parameter configurations and detailed classification constraints remain reserved. Synthetic verification does not establish empirical validity.

Independent research project by Candela García. Further details on the development process and authorship are provided in the accompanying scientific portfolio. ARS is a research prototype, not a diagnostic instrument.

Copyright © 2026 Candela García. All rights reserved. Selected computational methods are provided for academic evaluation; the complete ARS instrument and scientific model are not distributed.
