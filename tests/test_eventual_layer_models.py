"""Soundness tests for the independent eventual-layer model checker.

The archived document is the only input: no construction code is imported.
Corruptions use one archived model, except the explicit duplicate-case test.
"""

from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import unittest

from certificates.eventual_layer_models import verify


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "experiments/round15_construction/archive/certificate.json"


def shifted_fraction(value, increment=1):
    return str(Fraction(value) + increment)


def stationary_polynomial(model, z):
    """Evaluate GH.4 directly, without importing the certificate checker."""
    k, horizon = model["k"], model["T"]
    a, b = model["a"], model["b"]
    return (
        model["l"] * (k * a + (k + 1) * b * z)
        - model["r"] * z**horizon
        * ((horizon - k) * a + (horizon - k - 1) * b * z)
    )


class EventualLayerModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads(ARCHIVE.read_text(encoding="utf-8"))

    def document(self):
        document = deepcopy(self.archive)
        document["models"] = document["models"][:1]
        return document

    def reject_model(self, mutation):
        document = self.document()
        mutation(document["models"][0])
        with self.assertRaises(ValueError):
            verify(document)

    def test_complete_archive_and_exact_coverage(self):
        summary = verify(self.archive)
        self.assertEqual(summary["verified_models"], 26)
        self.assertEqual(summary["compressed_cells"], 954)
        self.assertEqual(summary["represented_labels"], 52482)
        self.assertEqual(summary["residual_rows"], 718)
        self.assertEqual(summary["kernels_checked"], 278)

    def test_hidden_persistent_memory_is_rejected(self):
        document = self.document()
        document["contract"]["hidden_persistent_memory"] = True
        with self.assertRaises(ValueError):
            verify(document)

    def test_changed_margins_are_rejected(self):
        def mutate(model):
            model["margins"][0][0] += 1
        self.reject_model(mutate)

    def test_residual_row_outside_allowed_layers_is_rejected(self):
        def mutate(model):
            model["residual"]["rows"][0] = [0] * model["T"]
        self.reject_model(mutate)

    def test_residual_state_outside_counted_memory_is_rejected(self):
        self.reject_model(lambda m: m["residual"]["rows"][0].__setitem__(0, m["m"]))

    def test_false_residual_with_legal_layer_is_rejected(self):
        def mutate(model):
            rows = model["residual"]["rows"]
            self.assertNotEqual(rows[0], rows[1])
            self.assertEqual(sum(rows[0]), sum(rows[1]))
            rows[0] = rows[1][:]
        self.reject_model(mutate)

    def test_false_residual_counts_are_rejected(self):
        mutations = (
            lambda m: m["residual"].__setitem__(
                "deficits_low", m["residual"]["deficits_low"] + 1),
            lambda m: m["residual"]["layer_masses"].__setitem__(
                0, m["residual"]["layer_masses"][0] + 1),
            lambda m: m.__setitem__("residual_mass", m["residual_mass"] + 1),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject_model(mutation)

    def test_multiplicity_is_recomputed(self):
        def mutate(model):
            model["cells"][0]["multiplicity"] += 1
        self.reject_model(mutate)

    def test_label_intervals_must_not_overlap(self):
        def mutate(model):
            model["cells"][1]["first_label"] = model["cells"][0]["first_label"]
        self.reject_model(mutate)

    def test_omitted_positive_cell_is_rejected(self):
        def mutate(model):
            self.assertGreater(model["cells"][0]["multiplicity"], 0)
            del model["cells"][0]
        self.reject_model(mutate)

    def test_base_counts_are_recomputed(self):
        mutations = (
            lambda m: m["floors"].__setitem__("k", m["floors"]["k"] + 1),
            lambda m: m["cells"][0].__setitem__(
                "base_multiplicity", m["cells"][0]["base_multiplicity"] + 1),
            lambda m: m["cells"][0].__setitem__(
                "residual_multiplicity", m["cells"][0]["residual_multiplicity"] + 1),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject_model(mutation)

    def test_root_interval_requires_correct_signs(self):
        def mutate(model):
            root = model["root"]
            old_lower = Fraction(root["lower"])
            old_upper = Fraction(root["upper"])
            width = old_upper - old_lower
            lower, upper = old_upper, old_upper + width
            # Keep the interval width and provide honest polynomial values.
            # Both endpoints now lie strictly ABOVE the admissible root.
            lower_value = stationary_polynomial(model, lower)
            upper_value = stationary_polynomial(model, upper)
            self.assertGreater(lower, 1)
            self.assertGreater(upper, lower)
            self.assertLess(lower_value, 0)
            self.assertLess(upper_value, 0)
            root.update(lower=str(lower), upper=str(upper),
                        lower_polynomial=str(lower_value),
                        upper_polynomial=str(upper_value))
        self.reject_model(mutate)

    def test_forged_root_evaluation_is_rejected(self):
        self.reject_model(lambda m: m["root"].__setitem__("lower_polynomial", "1"))

    def test_block_masses_are_recomputed(self):
        self.reject_model(lambda m: m["block_masses"][0].__setitem__(
            0, shifted_fraction(m["block_masses"][0][0])))

    def test_probabilities_are_recomputed(self):
        self.reject_model(lambda m: m["cells"][0]["probability_per_label"].__setitem__(
            0, shifted_fraction(m["cells"][0]["probability_per_label"][0], Fraction(1, 100))))

    def test_constant_word_success_is_recomputed(self):
        self.reject_model(lambda m: m["cells"][0].__setitem__(
            "constant_success", shifted_fraction(m["cells"][0]["constant_success"], Fraction(1, 100))))

    def test_minimum_success_is_recomputed(self):
        self.reject_model(lambda m: m.__setitem__("minimum_success", "1"))

    def test_collatz_bounds_are_recomputed(self):
        mutations = (
            lambda m: m.__setitem__("norm_upper", "1"),
            lambda m: m["norm_upper_by_vertex"][0].__setitem__(
                0, shifted_fraction(m["norm_upper_by_vertex"][0][0])),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject_model(mutation)

    def test_rayleigh_bounds_are_recomputed(self):
        mutations = (
            lambda m: m.__setitem__("norm_lower", "1"),
            lambda m: m.__setitem__("norm_lower_power", "1"),
            lambda m: m["point"].__setitem__(
                "normalizer_power", shifted_fraction(m["point"]["normalizer_power"])),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject_model(mutation)

    def test_effective_constants_are_recomputed(self):
        for field in ("C", "M", "M_k", "M_k1", "N", "Q", "R"):
            with self.subTest(field=field):
                self.reject_model(lambda m, key=field: m["constants"].__setitem__(
                    key, m["constants"][key] + 1))

    def test_analytic_gap_bound_is_recomputed(self):
        self.reject_model(lambda m: m.__setitem__("ec_analytic_gap_bound", "0"))

    def test_maximum_cell_defect_is_recomputed(self):
        self.reject_model(lambda m: m.__setitem__("maximum_abs_cell_defect", "0"))

    def test_cell_defect_and_reference_are_recomputed(self):
        for field in ("defect", "reference_mass"):
            with self.subTest(field=field):
                self.reject_model(lambda m, key=field: m["cells"][0].__setitem__(
                    key, shifted_fraction(m["cells"][0][key])))

    def test_duplicate_case_is_rejected(self):
        document = self.document()
        document["models"].append(deepcopy(document["models"][0]))
        with self.assertRaises(ValueError):
            verify(document)

    def test_float_and_boolean_cannot_replace_integer_data(self):
        for value in (3.0, True):
            with self.subTest(value=repr(value)):
                self.reject_model(lambda m, wrong=value: m["cells"][0].__setitem__(
                    "multiplicity", wrong))

    def test_unknown_fields_are_rejected(self):
        document = self.document()
        document["all_integer_optima_classified"] = True
        with self.assertRaises(ValueError):
            verify(document)
        for mutate in (
            lambda m: m.__setitem__("unverified_claim", "exact finite optimum"),
            lambda m: m["cells"][0].__setitem__("unverified_transition", [0]),
            lambda m: m["root"].__setitem__("unverified_root", "2"),
        ):
            with self.subTest(mutation=mutate):
                self.reject_model(mutate)


if __name__ == "__main__":
    unittest.main()
