"""Adversarial tests of the separate checker and archived finite experiment."""

from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = ROOT / "experiments/results/certificate.json"
SPEC = importlib.util.spec_from_file_location("independent_checker", ROOT / "certificates/verify.py")
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)


class CertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CERTIFICATE.read_text())
        cls.cases = {case["name"]: case for case in cls.data["cases"]}

    def checked_copy(self, data):
        """Rehash changed contents, so semantic tests get past transport integrity."""
        encoded = (json.dumps(data, sort_keys=True) + "\n").encode()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "certificate.json"
            path.write_bytes(encoded)
            manifest = json.loads(CERTIFICATE.with_name("run.json").read_text())
            manifest["certificate_sha256"] = sha256(encoded).hexdigest()
            path.with_name("run.json").write_text(json.dumps(manifest))
            return CHECKER.check(path)

    def test_complete_archived_campaign_and_independent_check(self):
        expected = {"abc_a", "abc_b", "identity", "rational_refutation_half"}
        expected.update(f"memory_frontier_T{t}" for t in range(2, 7))
        expected.update(f"challenge_d{d}_T{t}" for d, t in ((1, 2), (2, 2), (2, 3), (2, 5), (3, 3)))
        self.assertEqual(set(self.cases), expected)
        self.assertEqual(len(self.data["cases"]), 14)
        result = CHECKER.check(CERTIFICATE)
        self.assertEqual(len(result["verified_cases"]), 14)
        self.assertEqual(result["exhaustive_pairs"], 256)
        self.assertEqual([r["horizon"] for r in self.data["memory_frontier"]], list(range(2, 7)))

    def test_recorded_sources_match_files(self):
        manifest = json.loads(CERTIFICATE.with_name("run.json").read_text())
        for relative, digest in manifest["source_sha256"].items():
            with self.subTest(source=relative):
                self.assertEqual(sha256((ROOT / relative).read_bytes()).hexdigest(), digest)

    def test_rehashed_incomplete_campaign_rejected(self):
        data = deepcopy(self.data)
        data["cases"] = [case for case in data["cases"] if case["name"] != "identity"]
        with self.assertRaisesRegex(ValueError, "incomplete campaign"):
            self.checked_copy(data)
        data = deepcopy(self.data)
        data["memory_frontier"] = data["memory_frontier"][:-1]
        with self.assertRaisesRegex(ValueError, "incomplete memory frontier"):
            self.checked_copy(data)

    def test_optimum_checked_independently_of_a_valid_suboptimal_policy(self):
        case = deepcopy(self.cases["challenge_d2_T2"])
        # Always use action 0: legitimate witness with value 1/2, but optimum is 1.
        for row in case["policy"]:
            row["action"] = 0
        case["adaptive"] = "1/2"
        with self.assertRaisesRegex(ValueError, "wrong adaptive optimum"):
            CHECKER.check_case(case)

    def test_false_open_loop_optimum_rejected(self):
        case = deepcopy(self.cases["challenge_d2_T2"])
        case["open_loop"] = "1"
        with self.assertRaisesRegex(ValueError, "wrong open-loop optimum"):
            CHECKER.check_case(case)

    def test_suboptimal_policy_and_missing_history_rejected(self):
        case = deepcopy(self.cases["challenge_d2_T2"])
        for row in case["policy"]:
            row["action"] = 0
        with self.assertRaisesRegex(ValueError, "does not attain"):
            CHECKER.check_case(case)
        case = deepcopy(self.cases["challenge_d2_T2"])
        case["policy"] = [row for row in case["policy"] if row["history"]]
        with self.assertRaisesRegex(ValueError, "missing a reachable history"):
            CHECKER.check_case(case)

    def test_duplicate_policy_and_invalid_actions_rejected(self):
        case = deepcopy(self.cases["abc_a"])
        case["policy"].append(deepcopy(case["policy"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate policy history"):
            CHECKER.check_case(case)
        case = deepcopy(self.cases["abc_a"])
        case["policy"][0]["action"] = "not-an-action"
        with self.assertRaisesRegex(ValueError, "invalid witness action"):
            CHECKER.check_case(case)

    def test_invalid_rational_kernel_and_preparation_rejected(self):
        for value, error in ((0.5, "exact rational string"), ("-1", "outside"), ("1/2", "unnormalized")):
            case = deepcopy(self.cases["abc_a"])
            case["left"]["kernels"][0][0][0][0][0] = value
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, error):
                CHECKER.check_case(case)
        case = deepcopy(self.cases["abc_a"])
        case["left"]["initial"] = ["1/2", "0", "0"]
        with self.assertRaisesRegex(ValueError, "invalid preparation"):
            CHECKER.check_case(case)

    def test_transport_hash_tampering_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "certificate.json"
            path.write_bytes(CERTIFICATE.read_bytes() + b" ")
            path.with_name("run.json").write_bytes(CERTIFICATE.with_name("run.json").read_bytes())
            with self.assertRaisesRegex(ValueError, "hash mismatch"):
                CHECKER.check(path)

    def test_rehashed_false_root_interval_rejected(self):
        data = deepcopy(self.data)
        data["memory_frontier"][0]["alpha_lower"] = "3/4"
        data["memory_frontier"][0]["alpha_upper"] = "3/4"
        with self.assertRaisesRegex(ValueError, "root not bracketed"):
            self.checked_copy(data)

    def test_rehashed_false_achieved_error_rejected(self):
        data = deepcopy(self.data)
        data["memory_frontier"][0]["achieved"] = "0"
        with self.assertRaisesRegex(ValueError, "achievable upper bound mismatch"):
            self.checked_copy(data)

    def test_exhaustive_space_summary_recomputed(self):
        self.assertEqual(self.data["exhaustive"]["ordered_pairs"], 256)
        self.assertEqual(self.data["exhaustive"]["gap_count"], 32)
        self.assertEqual(F(self.data["exhaustive"]["maximum_ratio"]), 2)
        changed = deepcopy(self.data["exhaustive"])
        changed["gap_count"] = 31
        with self.assertRaisesRegex(ValueError, "exhaustive summary mismatch"):
            CHECKER.check_exhaustive(changed)


if __name__ == "__main__":
    unittest.main()
