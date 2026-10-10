"""Check common initialization, controller coverage and spectral certificates."""

from fractions import Fraction
import json
from pathlib import Path
import tempfile
import unittest

from certificates.robust_preparations import verify, verify_shared_seed
from certificates.robust_spectral import verify as verify_spectral

BASE = Path(__file__).resolve().parents[1] / "experiments/round6"


class RobustPreparationCertificateTests(unittest.TestCase):
    def reject(self, filename, checker, mutate):
        data = json.loads((BASE / filename).read_text())
        mutate(data)
        with tempfile.TemporaryDirectory(prefix="robust-corruption-") as folder:
            path = Path(folder) / "bad.json"
            path.write_text(json.dumps(data))
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                checker(path)

    def test_common_encoder_and_adaptive_extrema(self):
        result = verify(BASE / "certificate.json")
        self.assertEqual(result["preparation_laws_verified"], 15)
        self.assertEqual(result["controlled_extrema_verified"], 3)
        self.assertTrue(result["nondivisible_case"]["strict_entropy_gap"])

    def test_reject_missing_preparation(self):
        self.reject("certificate.json", verify, lambda d: d["cyclic_cases"][0]["preparations"].pop())

    def test_reject_missing_model(self):
        self.reject("certificate.json", verify, lambda d: d["cyclic_cases"].pop())

    def test_reject_separate_kernels_for_preparations(self):
        self.reject("certificate.json", verify, lambda d: d["cyclic_cases"][0].__setitem__(
            "shared_kernels_for_all_preparations", False))

    def test_reject_encoder_outside_partition_contract(self):
        self.reject("certificate.json", verify, lambda d: d["cyclic_cases"][0]["encoder"][0].__setitem__(0, "0"))

    def test_reject_wrong_memory_update(self):
        self.reject("certificate.json", verify, lambda d: d["cyclic_cases"][0]["kernels"][0][0][0].__setitem__(1, 99))

    def test_reject_false_controlled_bound(self):
        self.reject("certificate.json", verify, lambda d: d["cyclic_cases"][1]["controlled_lift"][
            "maximum_policy_distances"].__setitem__(0, "1/2"))

    def test_reject_wrong_algebraic_root(self):
        self.reject("certificate.json", verify, lambda d: d["nondivisible_case"].__setitem__(
            "optimum_success_interval", ["1/4", str(Fraction(1, 4) + Fraction(1, 2**80))]))

    def test_shared_seed_has_separate_resource_contract(self):
        result = verify_shared_seed(BASE / "shared_seed_certificate.json")
        self.assertEqual(result["successes"], ["2/3"] * 3)
        self.assertEqual(result["private_benchmark_success"], "1/4")

    def test_reject_free_seed_classified_as_private_memory(self):
        self.reject("shared_seed_certificate.json", verify_shared_seed, lambda d: d.__setitem__(
            "admissible_in_private_two_state_class", True))

    def test_reject_changed_common_seed_law(self):
        self.reject("shared_seed_certificate.json", verify_shared_seed, lambda d: d["branches"][0].__setitem__(
            "weight", "1/2"))

    def test_reject_missing_seed_branch(self):
        self.reject("shared_seed_certificate.json", verify_shared_seed, lambda d: d["branches"].pop())

    def test_spectral_matrix_and_complete_laws(self):
        result = verify_spectral(BASE / "spectral_certificate.json")
        self.assertEqual(result["preparation_laws_verified"], 13)
        self.assertEqual(result["primary_success"], "1/3")
        self.assertEqual(result["bonus_rational_success"], "1000/3247")

    def test_reject_wrong_gram_matrix(self):
        self.reject("spectral_certificate.json", verify_spectral, lambda d: d["primary"]["gram_matrix"][0].__setitem__(0, 99))

    def test_reject_nonpositive_perron_vector(self):
        self.reject("spectral_certificate.json", verify_spectral, lambda d: d["primary"]["right_vector"].__setitem__(0, "0"))

    def test_reject_false_spectral_bracket(self):
        self.reject("spectral_certificate.json", verify_spectral, lambda d: d["bonus"].__setitem__(
            "largest_eigenvalue_interval", ["7/2", str(Fraction(7, 2) + Fraction(1, 2**80))]))


if __name__ == "__main__":
    unittest.main()
