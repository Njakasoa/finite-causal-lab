"""Adversarial checks for global coverage, spectral bounds and physical models."""

import json
from pathlib import Path
import tempfile
import unittest

from certificates.integer_matrix_spectrum import verify as spectrum
from certificates.integer_matrix_models import verify as operational

BASE = Path(__file__).resolve().parents[1]/"experiments/round7"


class IntegerMatrixCertificateTests(unittest.TestCase):
    def mutate_spectrum(self, change):
        data = json.loads((BASE/"certificate.json").read_text())
        change(data)
        with self.assertRaises((ValueError, KeyError, TypeError)):
            spectrum(data)

    def mutate_operational(self, change):
        data = json.loads((BASE/"operational_certificate.json").read_text())
        change(data)
        with tempfile.TemporaryDirectory(prefix="integer-matrix-corruption-") as folder:
            path = Path(folder)/"bad.json"
            path.write_text(json.dumps(data))
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                operational(path)

    def test_global_integer_and_binary_optima(self):
        report = spectrum(BASE/"certificate.json")
        self.assertEqual(report["covered_matrices"], 288925)
        self.assertEqual(report["verified_global_matrix_optima"], 6)
        self.assertEqual([case["types"] for case in report["cases"]], [1, 2, 5, 1, 1, 9])
        self.assertEqual(report["binary_n7"]["matrices"], 36)

    def test_reject_missing_global_instance(self):
        self.mutate_spectrum(lambda d: d["cases"].pop())

    def test_reject_excluding_empty_states(self):
        self.mutate_spectrum(lambda d: d.__setitem__("empty_rows_and_columns_included", False))

    def test_reject_missing_cooptimal_type(self):
        self.mutate_spectrum(lambda d: d["cases"][1]["minimal_types"].pop())

    def test_reject_altered_spectral_polynomial(self):
        self.mutate_spectrum(lambda d: d["cases"][0]["optimal_polynomial_ascending"].__setitem__(0, -15))

    def test_reject_fabricated_coverage_count(self):
        self.mutate_spectrum(lambda d: d["cases"][0].__setitem__("matrix_count", 6434))

    def test_reject_false_exclusion_histogram(self):
        self.mutate_spectrum(lambda d: d["cases"][0]["first_negative_minor_counts"].__setitem__("6", 0))

    def test_reject_binary_restriction_relabelled_as_general(self):
        self.mutate_spectrum(lambda d: d["binary_n7"].__setitem__("entry_domain", "nonnegative_integer"))

    def test_three_models_and_all_preparations(self):
        report = operational(BASE/"operational_certificate.json")
        self.assertEqual(report["models"], 3)
        self.assertEqual(report["preparation_laws_verified"], 23)
        self.assertEqual(report["cases"][0]["minimum_success"], "1000000000/5718709703")

    def test_reject_false_success_claim(self):
        self.mutate_operational(lambda d: d["cases"][0].__setitem__("witness_minimum_success", "1/5"))

    def test_reject_changed_intersection_multiplicity(self):
        self.mutate_operational(lambda d: d["cases"][0]["incidence_matrix"][0].__setitem__(2, 1))

    def test_reject_preparation_specific_kernels(self):
        self.mutate_operational(lambda d: d["cases"][0]["model"].__setitem__("shared_kernels_for_all_preparations", False))


if __name__ == "__main__":
    unittest.main()
