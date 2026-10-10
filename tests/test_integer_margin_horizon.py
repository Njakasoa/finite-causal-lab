"""Exact model checks and targeted rejection of false GH certificates."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from certificates.integer_margin_horizon import parameters, verify, verify_case


ROOT = Path(__file__).resolve().parents[1]


class IntegerMarginHorizonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT/'experiments/round13_models/certificate.json').read_text())

    def reject_case(self, mutation, message):
        case = deepcopy(self.archive['cases'][0])
        mutation(case)
        with self.assertRaisesRegex(ValueError, message):
            verify_case(case, 80)

    def test_all_models_have_exact_success_bounds(self):
        result = verify(self.archive)
        self.assertEqual(result['verified_models'], 19)
        self.assertEqual(result['constant_words_checked'], 232)
        self.assertEqual(result['kernels_checked'], 241)
        self.assertLess(F(result['max_relative_gap']), F(1, 2**70))
        for case in self.archive['cases']:
            self.assertLess(F(case['success_gap']), F(1, 2**80))

    def test_arithmetic_obstruction_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'divisibility'):
            parameters(14, 5, 2)

    def test_root_interval_with_no_root_is_rejected(self):
        # Preserve interval width while moving away from the root.
        def move(case):
            case['root_interval'] = [str(F(x)+1) for x in case['root_interval']]
        self.reject_case(move, 'root values')

    def test_forged_root_signs_are_rejected(self):
        self.reject_case(lambda c: c.__setitem__('root_values', ['1', '-1']), 'root values')

    def test_unbalanced_calendar_is_rejected(self):
        def change(case):
            case['rows'][0][0] = 1-case['rows'][0][0]
        self.reject_case(change, 'layer labels')

    def test_state_outside_memory_is_rejected(self):
        self.reject_case(lambda c: c['rows'][0].__setitem__(0, 2), 'counted memory')

    def test_wrong_encoder_is_rejected(self):
        self.reject_case(lambda c: c['encoder_states'].__setitem__(0, 1-c['encoder_states'][0]),
                         'common encoder')

    def test_transition_following_wrong_label_is_rejected(self):
        def change(case):
            entry = case['kernels'][0][0][0]
            entry[1] = 1-entry[1]
        self.reject_case(change, 'transition')

    def test_incorrect_probability_is_rejected(self):
        self.reject_case(lambda c: c['kernels'][0][0][0].__setitem__(2, '1'),
                         'emission probability')

    def test_fictitious_success_is_rejected(self):
        self.reject_case(lambda c: c.__setitem__('minimum_success', '1'), 'minimum success')

    def test_fictitious_upper_bound_is_rejected(self):
        self.reject_case(lambda c: c.__setitem__('upper_bound_success', '1'), 'upper bound')

    def test_float_and_boolean_states_are_rejected(self):
        for wrong in (0.0, False):
            with self.subTest(value=repr(wrong)):
                self.reject_case(lambda c: c['rows'][0].__setitem__(0, wrong), 'unsupported JSON')

    def test_hidden_seed_changes_contract(self):
        document = deepcopy(self.archive)
        document['contract']['hidden_persistent_seed'] = True
        with self.assertRaisesRegex(ValueError, 'contract'):
            verify(document)

    def test_boolean_flags_cannot_be_integer_aliases(self):
        document = deepcopy(self.archive)
        document['contract']['action_before_observation'] = 1
        with self.assertRaisesRegex(ValueError, 'contract'):
            verify(document)

    def test_unverified_claim_field_is_rejected(self):
        self.reject_case(lambda c: c.__setitem__('proves_all_integer_optima', 'yes'), 'fields')


if __name__ == '__main__':
    unittest.main()
