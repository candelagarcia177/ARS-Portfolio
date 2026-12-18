"""Reproducible technical checks using artificial inputs only."""

from dataclasses import replace
from fractions import Fraction as F
import unittest

from ars_methods.normalization import normalize_response
from ars_methods.partition import Assessment, partition
from ars_methods.calibration import Profile, fit_thresholds, participant_weights, prediction


class NormalizationTests(unittest.TestCase):
    def test_exact_scale(self):
        self.assertEqual([normalize_response(x) for x in range(1, 6)],
                         [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)])

    def test_invalid_inputs(self):
        for value in (True, 1.0, "1", 0, 6, "NA", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                normalize_response(value)


def fixture():
    return [Assessment(f"S{p}", ref, wave, nature)
            for p in range(6) for wave in range(2)
            for ref, nature in (("H1", "HUMAN"), ("H2", "HUMAN"), ("A1", "AI"))]


class PartitionTests(unittest.TestCase):
    def test_order_invariant_and_no_leakage(self):
        rows = fixture()
        split = partition(rows, calibration_count=3, seed="example")
        self.assertEqual(split, partition(reversed(rows), calibration_count=3, seed="example"))
        self.assertFalse(set(split.calibration_ids) & set(split.evaluation_ids))
        self.assertTrue(all(r.nature == "HUMAN"
                            for r in split.calibration + split.human_evaluation))
        self.assertTrue(all(r.nature == "AI" and r.participant_id in split.evaluation_ids
                            for r in split.ai_transfer))
        self.assertEqual(len(split.calibration), 12)
        self.assertEqual(split.excluded_calibration_ai_count, 6)

    def test_duplicate_rejected(self):
        rows = fixture()
        with self.assertRaises(ValueError):
            partition(rows + rows[:1], calibration_count=3, seed="example")

    def test_nontechnical_provenance_rejected(self):
        rows = fixture()
        rows[0] = replace(rows[0], provenance="empirical")
        with self.assertRaises(PermissionError):
            partition(rows, calibration_count=3, seed="example")


class CalibrationTests(unittest.TestCase):
    def test_participant_balance(self):
        rows = (Profile("S1", F(1, 3), 0, 1),
                Profile("S1", F(2, 3), 1, 1),
                Profile("S2", F(2, 3), 1, 1))
        self.assertEqual(participant_weights(rows), (F(1, 4), F(1, 4), F(1, 2)))

    def test_known_minimum_and_tie_break(self):
        # Invented ordinal task with two levels; not the ARS classification.
        rows = (Profile("S1", F(1, 6), 0, 2),
                Profile("S1", F(5, 6), 2, 2),
                Profile("S2", F(1, 2), 1, 1),
                Profile("S3", F(5, 6), 1, 1))
        domains = ((F(1, 6), F(1, 3)), (F(2, 3), F(5, 6)))
        reference = (F(1, 3), F(5, 6))
        fit = fit_thresholds(rows, domains, reference)
        # Both candidates starting at 1/3 have zero loss. The reference
        # selects one of them. Starting at 1/6 misclassifies the first row.
        self.assertEqual(fit.loss, F(0))
        self.assertEqual(fit.candidate_count, 4)
        self.assertEqual(fit.minimizer_count, 2)
        self.assertEqual(fit.thresholds, reference)

    def test_ceiling_limits_prediction(self):
        self.assertEqual(prediction(Profile("S", F(1), 0, 0), (F(1, 3), F(2, 3))), 0)

    def test_ai_and_empirical_profiles_rejected(self):
        row = Profile("S", F(1, 2), 1, 1)
        domains = ((F(1, 3),),)
        reference = (F(1, 3),)
        with self.assertRaises(ValueError):
            fit_thresholds((replace(row, nature="AI"),), domains, reference)
        with self.assertRaises(PermissionError):
            fit_thresholds((replace(row, provenance="empirical"),), domains, reference)

    def test_invalid_domains(self):
        with self.assertRaises(ValueError):
            fit_thresholds((Profile("S", F(1, 2), 1, 1),), ((0.5,),), (F(1, 2),))


if __name__ == "__main__":
    unittest.main()
