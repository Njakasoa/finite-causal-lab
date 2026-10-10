"""Adversarial checks for scientific certificate coverage and exact bounds."""

from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from experiments.round2.verify_controlled import verify as verify_controlled
from experiments.round2.verify_witness import verify as verify_witness
from experiments.round2.verify_star import verify as verify_star


ROOT = Path(__file__).resolve().parents[1] / "experiments" / "round2"


class RoundTwoCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.witness = json.loads((ROOT / "switching_witness.json").read_text())
        cls.controlled = json.loads((ROOT / "controlled_certificates.json").read_text())
        cls.star = json.loads((ROOT / "star_certificates.json").read_text())

    def reject(self, document, verifier):
        with tempfile.TemporaryDirectory(prefix="finite-causal-corruption-") as directory:
            path = Path(directory) / "corrupted.json"
            path.write_text(json.dumps(document))
            with self.assertRaises((ValueError, KeyError, IndexError, TypeError)):
                verifier(path)

    def test_all_archives_pass(self):
        self.assertTrue(verify_witness(ROOT / "switching_witness.json")["verified"])
        self.assertEqual(len(verify_controlled(ROOT / "controlled_certificates.json")
                             ["verified_cases"]), 2)
        self.assertEqual(len(verify_star(ROOT / "star_certificates.json")["verified_cases"]), 6)

    def test_reject_missing_policy_case(self):
        data = deepcopy(self.controlled)
        data["cases"].pop()
        self.reject(data, verify_controlled)

    def test_reject_false_adaptive_optimum(self):
        data = deepcopy(self.controlled)
        data["cases"][0]["adaptive"] = "1/4"
        self.reject(data, verify_controlled)

    def test_reject_wrong_cyclic_intervention(self):
        data = deepcopy(self.controlled)
        # Preserve row normalization while making the source ignore action 1.
        data["cases"][0]["left"]["kernels"][1][0][1] = deepcopy(
            data["cases"][0]["left"]["kernels"][1][0][0])
        self.reject(data, verify_controlled)

    def test_reject_interval_on_wrong_side_of_root(self):
        data = deepcopy(self.controlled)
        data["analytical_candidate"]["root_lower"] = "361/100"
        self.reject(data, verify_controlled)

    def test_reject_negative_kernel_mass(self):
        data = deepcopy(self.witness)
        data["kernels"][0][0][0][0] = "-1/9"
        data["kernels"][0][0][1][0] = "2/3"
        self.reject(data, verify_witness)

    def test_reject_float_in_exact_certificate(self):
        data = deepcopy(self.witness)
        data["kernels"][1][0][0][0] = 0.75
        self.reject(data, verify_witness)

    def test_reject_false_static_separation_bound(self):
        data = deepcopy(self.witness)
        data["comparison"]["alpha_strict_lower"] = "4/5"
        self.reject(data, verify_witness)

    def test_reject_missing_star_case(self):
        data = deepcopy(self.star)
        data["cases"].pop()
        self.reject(data, verify_star)

    def test_reject_false_star_diagonal_mass(self):
        data = deepcopy(self.star)
        data["cases"][0]["diagonals"][0] = "1/3"
        self.reject(data, verify_star)

    def test_reject_false_star_comparison_interval(self):
        data = deepcopy(self.star)
        data["cases"][0]["static_alpha_lower"] = "1"
        self.reject(data, verify_star)


if __name__ == "__main__":
    unittest.main()
