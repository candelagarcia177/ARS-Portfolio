"""Readable direct-search adaptation of the ARP offline optimization method.

This module takes precomputed synthetic scores, ordinal targets and ceilings.
It cannot compute ARS, infer ceilings from questionnaire responses, or reproduce
the private configuration. All search domains and reference values are supplied
by the caller; no ARS parameters are included. The private implementation
uses a faster algebraic optimization; here we evaluate each candidate directly.
"""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import product


@dataclass(frozen=True)
class Profile:
    participant_id: str
    score: Fraction
    target: int
    ceiling: int
    nature: str = "HUMAN"
    provenance: str = "technical_test_case"


@dataclass(frozen=True)
class Fit:
    thresholds: tuple
    loss: Fraction
    candidate_count: int
    minimizer_count: int


def participant_weights(profiles):
    """Give each participant equal total weight."""
    if not profiles:
        raise ValueError("No paired numerical cases")
    counts = Counter(row.participant_id for row in profiles)
    weights = []
    for row in profiles:
        weights.append(Fraction(1, len(counts) * counts[row.participant_id]))
    return tuple(weights)


def prediction(profile, thresholds):
    """Evaluate an ordinal output with a caller-provided ceiling."""
    category = 0
    for level, threshold in enumerate(thresholds, 1):
        if profile.ceiling >= level and profile.score >= threshold:
            category += 1
    return category


def squared_loss(profiles, weights, thresholds):
    """Sum weighted squared differences between target and predicted category."""
    loss = Fraction(0)
    for row, weight in zip(profiles, weights):
        error = row.target - prediction(row, thresholds)
        loss += weight * error ** 2
    return loss


def fit_thresholds(profiles, domains, reference):
    """Minimize participant-balanced squared ordinal loss on an ordered grid."""
    profiles = tuple(profiles)
    domains = tuple(tuple(domain) for domain in domains)
    reference = tuple(reference)
    if not domains or any(not domain for domain in domains):
        raise ValueError("Nonempty domains required")
    levels = len(domains)
    if (len(reference) != levels
            or any(type(t) is not Fraction or not 0 < t < 1 for t in reference)
            or any(a >= b for a, b in zip(reference, reference[1:]))):
        raise ValueError("Reference thresholds must be strictly ordered inside (0, 1)")
    if any(type(t) is not Fraction or not 0 < t < 1
           for domain in domains for t in domain):
        raise ValueError("Thresholds must be exact fractions inside (0, 1)")
    domains = tuple(tuple(sorted(set(domain))) for domain in domains)
    budget = 1
    for domain in domains:
        budget *= len(domain)
    if budget > 1_000_000:
        raise ValueError("Offline technical search budget exceeded")
    for row in profiles:
        if not isinstance(row, Profile):
            raise ValueError("Expected Profile records")
        if not isinstance(row.participant_id, str) or not row.participant_id.strip():
            raise ValueError("Nonempty participant identifier required")
        if type(row.score) is not Fraction or not 0 <= row.score <= 1:
            raise ValueError("Score must be an exact fraction between 0 and 1")
        if type(row.target) is not int or not 0 <= row.target <= levels:
            raise ValueError("Invalid ordinal target")
        if type(row.ceiling) is not int or not 0 <= row.ceiling <= levels:
            raise ValueError("Invalid ordinal ceiling")
        if row.nature != "HUMAN":
            raise ValueError("Only human calibration inputs allowed")
        if row.provenance != "technical_test_case":
            raise PermissionError("Only synthetic technical fixtures are supported")

    weights = participant_weights(profiles)

    best = None
    best_loss = None
    count = 0
    ties = 0

    def distance(thresholds):
        # For equal losses, prefer the candidate closest to the reference.
        return sum((a - b) ** 2 for a, b in zip(thresholds, reference))

    for thresholds in product(*domains):
        if any(a >= b for a, b in zip(thresholds, thresholds[1:])):
            continue
        count += 1
        loss = squared_loss(profiles, weights, thresholds)
        if best_loss is None or loss < best_loss:
            best, best_loss, ties = thresholds, loss, 1
        elif loss == best_loss:
            ties += 1
            if (distance(thresholds), thresholds) < (distance(best), best):
                best = thresholds

    if best is None:
        raise ValueError("No ordered candidate")

    return Fit(best, best_loss, count, ties)
