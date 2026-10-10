"""Reject incomplete combinatorial coverage and invalid global lower bounds."""

from copy import deepcopy
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

from experiments.round4.verify_cycle12 import verify as verify_cycle
from experiments.round4.verify_search import verify as verify_search


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "capacity_checker", ROOT / "certificates" / "diagonal_capacity.py")
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)
CYCLIC_SPEC = importlib.util.spec_from_file_location(
    "cyclic_checker", ROOT / "certificates" / "cyclic_capacity.py")
CYCLIC = importlib.util.module_from_spec(CYCLIC_SPEC)
CYCLIC_SPEC.loader.exec_module(CYCLIC)
STAR_SPEC = importlib.util.spec_from_file_location(
    "star_checker", ROOT / "certificates" / "star_regime.py")
STAR = importlib.util.module_from_spec(STAR_SPEC)
STAR_SPEC.loader.exec_module(STAR)
ARCHIVE = ROOT / "experiments" / "round4" / "entropy_lower_bound.json"


class CapacityCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = json.loads(ARCHIVE.read_text())

    def reject(self, mutate):
        data = deepcopy(self.certificate)
        mutate(data)
        with tempfile.TemporaryDirectory(prefix="capacity-corruption-") as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps(data))
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                CHECKER.verify(path)

    def test_global_certificate_passes(self):
        result = CHECKER.verify(ARCHIVE)
        self.assertTrue(result["verified"])
        self.assertEqual(result["complete_partitions"], 4)
        self.assertEqual(result["complete_histograms"], 10)
        self.assertEqual(Fraction(result["strict_error_lower_bound"]),
                         Fraction(544681, 1000000))

    def test_reject_missing_partition(self):
        self.reject(lambda d: d["partitions"].pop())

    def test_reject_missing_histogram(self):
        self.reject(lambda d: d["witnesses"].pop())

    def test_reject_duplicate_histogram(self):
        self.reject(lambda d: d["witnesses"].__setitem__(
            0, deepcopy(d["witnesses"][1])))

    def test_reject_wrong_horizon_in_histogram(self):
        self.reject(lambda d: d["witnesses"][0]["counts"].__setitem__(0, 20))

    def test_reject_zero_dual_distribution(self):
        self.reject(lambda d: d["witnesses"][0].__setitem__("weight_numerators", [0, 0, 0]))

    def test_reject_valid_distribution_without_strict_exclusion(self):
        self.reject(lambda d: d["witnesses"][0].__setitem__("weight_numerators", [0, 0, 1]))

    def test_reject_negative_dual_weight(self):
        self.reject(lambda d: d["witnesses"][0]["weight_numerators"].__setitem__(0, -1))

    def test_reject_boolean_weight(self):
        self.reject(lambda d: d["witnesses"][0]["weight_numerators"].__setitem__(0, True))

    def test_reject_boolean_dimension(self):
        self.reject(lambda d: d.__setitem__("states", True))

    def test_reject_float_requirement(self):
        self.reject(lambda d: d.__setitem__("partial_requirement", 0.276595))

    def test_reject_false_tv_conversion(self):
        self.reject(lambda d: d.__setitem__("strict_error_lower_bound", "3/5"))


class PartitionWitnessTests(unittest.TestCase):
    def reject(self, filename, mutate, verifier):
        data = json.loads((ROOT / "experiments/round4" / filename).read_text())
        mutate(data)
        with tempfile.TemporaryDirectory(prefix="partition-corruption-") as directory:
            path = Path(directory) / "bad.json"
            path.write_text(json.dumps(data))
            with self.assertRaises((ValueError, KeyError, TypeError, IndexError)):
                verifier(path)

    def test_reject_false_cycle_distance(self):
        self.reject("cycle12_certificate.json", lambda d: d.__setitem__("distance", "1/2"), verify_cycle)

    def test_reject_wrong_cycle_partition(self):
        self.reject("cycle12_certificate.json", lambda d: d["partitions"][0].__setitem__(0, 1), verify_cycle)

    def test_reject_missing_search_case(self):
        self.reject("partition_search_results.json", lambda d: d["results"].pop(), verify_search)

    def test_reject_missing_cyclic_case(self):
        self.reject("capacity_examples.json", lambda d: d["cases"].pop(), CYCLIC.verify)

    def test_reject_false_arithmetic_capacity(self):
        self.reject("capacity_examples.json",
                    lambda d: d["cases"][0]["arithmetic"].__setitem__("A", 7), CYCLIC.verify)

    def test_reject_wrong_sparse_state_update(self):
        self.reject("capacity_examples.json",
                    lambda d: d["cases"][0]["emission_layers"][0][0][0].__setitem__(1, 2),
                    CYCLIC.verify)

    def test_reject_false_sparse_law_digest(self):
        self.reject("capacity_examples.json",
                    lambda d: d["cases"][3].__setitem__("law_sha256", "0" * 64), CYCLIC.verify)

    def test_reject_missing_star_regime_comparison(self):
        self.reject("star_regime_certificates.json",
                    lambda d: d["cases"][2]["comparisons"].pop(), STAR.verify)

    def test_reject_incomplete_full_collision_counts(self):
        def remove_count(data):
            case = data["cases"][2]
            case["admissible_J"].pop()
            case["comparisons"].pop()
            case["excluded_next_J"] = 2
        self.reject("star_regime_certificates.json", remove_count, STAR.verify)

    def test_reject_wrong_algebraic_root_bracket(self):
        def wrong_bracket(data):
            bracket = data["cases"][0]["comparisons"][0]
            bracket["root_lower"] = "1/2"
            bracket["root_upper"] = str(Fraction(1, 2) + Fraction(1, 2**80))
        self.reject("star_regime_certificates.json", wrong_bracket, STAR.verify)

    def test_reject_false_rare_gain(self):
        self.reject("star_regime_certificates.json",
                    lambda d: d["cases"][0].__setitem__("rare_diagonal_probability", "1/10"),
                    STAR.verify)


if __name__ == "__main__":
    unittest.main()
