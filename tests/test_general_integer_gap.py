"""Domain coverage and resource-independent rational spectral certificates."""

import json
from pathlib import Path
import unittest

from certificates.four_state_spectrum import verify as four_state
from certificates.rounded_spectral_gap import verify as rounded_gap

BASE = Path(__file__).resolve().parents[1]/"experiments/round8"


class GeneralIntegerGapTests(unittest.TestCase):
    def reject(self, filename, checker, mutate):
        data = json.loads((BASE/filename).read_text())
        mutate(data)
        with self.assertRaises((ValueError, TypeError, KeyError, IndexError)):
            checker(data)

    def test_three_optima_with_full_domain_coverage(self):
        result = four_state(BASE/"certificate.json")
        self.assertEqual(result["covered_integer_matrices"], 12302424)
        self.assertEqual(result["enumerated_fixed_margin_matrices"], 2103)
        self.assertEqual([c["minimal_types"] for c in result["cases"]], [1, 3, 1])
        self.assertEqual([c["minimizers"] for c in result["cases"]], [96, 648, 576])

    def test_reject_unjustified_margin_restriction(self):
        self.reject("certificate.json", four_state, lambda d: d["cases"][0].__setitem__(
            "unbalanced_margin_lower_bound", "100"))

    def test_reject_omitted_unbalanced_matrices(self):
        self.reject("certificate.json", four_state, lambda d: d["cases"][0].__setitem__(
            "unbalanced_rows_excluded", 0))

    def test_reject_omitted_cooptimal_type(self):
        self.reject("certificate.json", four_state, lambda d: d["cases"][1]["minimal_types"].pop())

    def test_reject_excluding_empty_states(self):
        self.reject("certificate.json", four_state, lambda d: d.__setitem__(
            "empty_rows_and_columns_included", False))

    def test_reject_incorrect_quartic_root(self):
        self.reject("certificate.json", four_state, lambda d: d["cases"][2][
            "optimal_polynomial_ascending"].__setitem__(0, 2))

    def test_five_rounded_constructions_and_direct_norm_bounds(self):
        result = rounded_gap(BASE/"gap_certificate.json")
        self.assertEqual(result["verified_rounded_gap_instances"], 5)
        self.assertEqual(result["equitable_exact_instances"], 1)
        self.assertEqual(sum(c["positive_leading_minors"] for c in result["cases"]), 35)
        self.assertEqual([c["eta"] for c in result["cases"]], [2, 3, 3, 2, 0])

    def test_reject_missing_high_dimension_instance(self):
        self.reject("gap_certificate.json", rounded_gap, lambda d: d["instances"].pop(3))

    def test_reject_asymmetric_rounding(self):
        self.reject("gap_certificate.json", rounded_gap, lambda d: d["instances"][0][
            "matrix"][0].__setitem__(2, 9))

    def test_reject_false_exact_relaxation_claim(self):
        self.reject("gap_certificate.json", rounded_gap, lambda d: d["instances"][0].__setitem__(
            "equitable_exact", True))

    def test_reject_zero_integrality_gap_bound(self):
        self.reject("gap_certificate.json", rounded_gap, lambda d: d["instances"][0].__setitem__(
            "norm_gap_upper", "0"))

    def test_reject_false_residual_cancellation(self):
        self.reject("gap_certificate.json", rounded_gap, lambda d: d["instances"][0].__setitem__(
            "residual_squared_upper", "0"))

    def test_reject_wrong_relaxation_polynomial(self):
        self.reject("gap_certificate.json", rounded_gap, lambda d: d["instances"][0][
            "lambda_polynomial_ascending"].__setitem__(0, "-322"))


if __name__ == "__main__":
    unittest.main()
