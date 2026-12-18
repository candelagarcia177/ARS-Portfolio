"""Participant-level split adapted from the ARS calibration framework.

The record format contains only synthetic identifiers and referent type.
No questionnaire responses, model configuration or scientific results are needed.
"""

from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class Assessment:
    participant_id: str
    referent_id: str
    wave_index: int
    nature: str
    provenance: str = "technical_test_case"

    @property
    def key(self):
        return self.participant_id, self.referent_id, self.wave_index


@dataclass(frozen=True)
class Partition:
    calibration: tuple
    human_evaluation: tuple
    ai_transfer: tuple
    calibration_ids: tuple
    evaluation_ids: tuple
    excluded_calibration_ai_count: int
    dataset_fingerprint: str
    seed: str


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=True).encode()).hexdigest()


def checked_dataset(records):
    rows = tuple(records)
    if any(not isinstance(row, Assessment) for row in rows):
        raise TypeError("Expected Assessment records")
    for row in rows:
        if not all(isinstance(value, str) and value.strip()
                   for value in (row.participant_id, row.referent_id)):
            raise ValueError("Nonempty identifiers required")
        if type(row.wave_index) is not int or row.wave_index < 0:
            raise ValueError("Invalid wave index")
        if row.nature not in ("HUMAN", "AI"):
            raise ValueError("Invalid referent nature")
        if row.provenance != "technical_test_case":
            raise PermissionError("Only synthetic technical fixtures are supported")
    rows = tuple(sorted(rows, key=lambda row: row.key))
    if not rows or len({row.key for row in rows}) != len(rows):
        raise ValueError("Nonempty dataset with unique assessment keys required")
    natures = {}
    for row in rows:
        identity = row.participant_id, row.referent_id
        if identity in natures and natures[identity] != row.nature:
            raise ValueError("Referent nature must be stable across waves")
        natures[identity] = row.nature
    return rows


def partition(records, *, calibration_count, seed):
    """Split by participant; AI observations never enter calibration."""

    rows = checked_dataset(records)
    if not isinstance(seed, str) or not seed:
        raise ValueError("Explicit nonempty seed required")
    ids = {row.participant_id for row in rows}
    if type(calibration_count) is not int or not 1 <= calibration_count < len(ids):
        raise ValueError("Both participant partitions must be nonempty")

    ordered = sorted(ids, key=lambda pid: (digest([seed, pid]), pid))
    cal_ids = tuple(sorted(ordered[:calibration_count]))
    eval_ids = tuple(sorted(ordered[calibration_count:]))

    calibration = []
    human_evaluation = []
    ai_transfer = []
    excluded = 0
    for row in rows:
        if row.participant_id in cal_ids:
            if row.nature == "HUMAN":
                calibration.append(row)
            else:
                excluded += 1
        elif row.nature == "HUMAN":
            human_evaluation.append(row)
        else:
            ai_transfer.append(row)

    if not calibration or not human_evaluation:
        raise ValueError("Both partitions require human assessments")

    # This fingerprint covers the reduced public record, not the private dataset.
    fingerprint = digest([(row.key, row.nature, row.provenance) for row in rows])
    return Partition(tuple(calibration), tuple(human_evaluation), tuple(ai_transfer),
                     cal_ids, eval_ids, excluded, fingerprint, seed)
