"""Check independent certificates, including adversarial coverage/root changes."""

from copy import deepcopy
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def checker(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "certificates" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


WITNESS = checker("nonuniform")
OPTIMA = checker("nonuniform_optima")


class NonuniformCertificateTests(unittest.TestCase):
    def reject(self, filename, verifier, mutate):
        data = json.loads((ROOT / "experiments/round5" / filename).read_text())
        mutate(data)
        with tempfile.TemporaryDirectory(prefix="nonuniform-corruption-") as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps(data))
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                verifier(path)

    def reject_witness(self, mutate):
        self.reject("certificate.json", WITNESS.verify, mutate)

    def reject_optimum(self, mutate):
        self.reject("optimal_counts.json", OPTIMA.verify, mutate)

    def test_exact_witnesses_and_complete_balanced_exclusion(self):
        result = WITNESS.verify(ROOT / "experiments/round5/certificate.json")
        self.assertEqual(result["verified_witnesses"], 81)
        self.assertEqual(result["balanced_exclusion"]["dual_witnesses"], 9)
        self.assertEqual(Fraction(result["balanced_exclusion"]["witness_distance"]), Fraction(393, 1600))

    def test_global_optima_separate_static_and_dynamic_regimes(self):
        result = OPTIMA.verify(ROOT / "experiments/round5/optimal_counts.json")
        self.assertEqual(result["certified_global_optima"], 40)
        self.assertEqual(result["static_optimal_instances"], 27)
        self.assertEqual(result["strict_dynamic_gain_instances"], 13)
        # A continuous activation does not by itself certify the integer threshold.
        threshold = [row for row in result["optimal_counts"] if row["preparation_index"] == 4]
        self.assertEqual([row["horizon"] for row in threshold if row["static_optimal"]], [3, 4, 5])
        self.assertEqual(threshold[3]["optimal_counts"], [1, 4])

    def test_reject_missing_balanced_dual(self):
        self.reject_witness(lambda d: d["balanced_exclusion"]["dual_witnesses"].pop())

    def test_reject_duplicate_balanced_dual(self):
        self.reject_witness(lambda d: d["balanced_exclusion"]["dual_witnesses"].__setitem__(
            0, deepcopy(d["balanced_exclusion"]["dual_witnesses"][1])))

    def test_reject_valid_dual_weights_that_do_not_exclude(self):
        self.reject_witness(lambda d: d["balanced_exclusion"]["dual_witnesses"][0].__setitem__(
            "weight_numerators", [20000, 1, 1]))

    def test_reject_missing_preparation(self):
        self.reject_witness(lambda d: d["cases"].pop())

    def test_reject_changed_target_distribution(self):
        self.reject_witness(lambda d: d["cases"][0]["best"]["target"].__setitem__(0, "2/3"))

    def test_reject_invalid_initial_probability(self):
        self.reject_witness(lambda d: d["cases"][0]["best"]["first_label_probabilities"].__setitem__(0, "1"))

    def test_reject_incorrect_total_variation(self):
        self.reject_witness(lambda d: d["cases"][0]["best"].__setitem__("distance", "0"))

    def test_reject_missing_competing_count(self):
        self.reject_optimum(lambda d: d["cases"][0]["count_certificates"].pop())

    def test_reject_duplicate_competing_count(self):
        self.reject_optimum(lambda d: d["cases"][0]["count_certificates"].__setitem__(
            1, deepcopy(d["cases"][0]["count_certificates"][0])))

    def test_reject_alpha_not_enclosing_scalar_root(self):
        self.reject_optimum(lambda d: d["cases"][0]["count_certificates"][0].__setitem__("alpha_lower", "1/100"))

    def test_reject_emission_root_outside_bracket(self):
        self.reject_optimum(lambda d: d["cases"][0]["count_certificates"][0]["roots_at_alpha_lower"].__setitem__(
            1, ["1/2", str(Fraction(1, 2) + Fraction(1, 2**80))]))

    def test_reject_wrong_global_winner(self):
        def change(data):
            case = data["cases"][0]
            case["optimal_first_count"] = 1
            case["optimal_counts"] = [1, 1]
        self.reject_optimum(change)

    def test_reject_incorrect_static_comparison(self):
        self.reject_optimum(lambda d: d["cases"][0].__setitem__("static_optimal", False))

    def test_reject_boolean_count(self):
        self.reject_optimum(lambda d: d["cases"][0]["count_certificates"][0]["counts"].__setitem__(0, False))


if __name__ == "__main__":
    unittest.main()
