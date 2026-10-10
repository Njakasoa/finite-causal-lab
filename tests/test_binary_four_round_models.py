"""Finite model soundness and rejection of false four-round certificates."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from certificates.binary_four_round_models import verify, verify_case


ROOT = Path(__file__).resolve().parents[1]


class BinaryFourRoundModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT/'experiments/round14_models/certificate.json').read_text())

    def reject(self, mutation, message, index=0):
        case = deepcopy(self.archive['cases'][index])
        mutation(case)
        with self.assertRaisesRegex(ValueError, message):
            verify_case(case, 96)

    def test_all_models_and_exact_success_bounds(self):
        result = verify(self.archive)
        self.assertEqual(result['verified_models'], 19)
        self.assertEqual(result['kernels_checked'], 152)
        self.assertEqual(result['constant_words_checked'], 675)
        self.assertLess(F(result['max_success_gap']), F(1, 2**96))
        self.assertLess(F(result['max_relative_gap']), F(1, 2**80))

    def test_extraneous_polynomial_branch_is_rejected(self):
        self.reject(lambda c: c.__setitem__('root_interval', ['2', '2']),
                    'extraneous root branch', index=1)

    def test_forged_root_evaluations_are_rejected(self):
        self.reject(lambda c: c.__setitem__('root_values', ['1', '-1']), 'root values')

    def test_wrong_cross_split_is_rejected(self):
        def change(case):
            case['arithmetic']['u'], case['arithmetic']['v'] = 1, 0
        self.reject(change, 'calendar is not', index=1)

    def test_cell_outside_family_is_rejected(self):
        self.reject(lambda c: c['rows'][0].__setitem__(0, 1-c['rows'][0][0]), 'calendar is not')

    def test_hidden_state_is_rejected(self):
        self.reject(lambda c: c['rows'][0].__setitem__(0, 2), 'outside memory')

    def test_wrong_transition_is_rejected(self):
        def change(case):
            entry = case['kernels'][0][0][0]
            entry[1] = 1-entry[1]
        self.reject(change, 'transition')

    def test_wrong_probability_is_rejected(self):
        self.reject(lambda c: c['kernels'][0][0][0].__setitem__(2, '1/2'), 'emission probability')

    def test_false_rayleigh_numerator_is_rejected(self):
        self.reject(lambda c: c.__setitem__('rayleigh_numerator', '1'), 'Rayleigh numerator')

    def test_false_upper_bound_is_rejected(self):
        self.reject(lambda c: c.__setitem__('upper_bound_success', '1'), 'upper bound')

    def test_false_word_success_is_rejected(self):
        self.reject(lambda c: c['successes'].__setitem__(0, '1'), 'word successes')

    def test_float_and_boolean_are_rejected(self):
        for value in (1.0, True):
            with self.subTest(value=repr(value)):
                self.reject(lambda c: c['rows'][0].__setitem__(0, value), 'unsupported JSON')

    def test_persistent_seed_is_rejected(self):
        document = deepcopy(self.archive)
        document['contract']['hidden_persistent_seed'] = True
        with self.assertRaisesRegex(ValueError, 'contract'):
            verify(document)

    def test_unverified_extra_claim_is_rejected(self):
        self.reject(lambda c: c.__setitem__('all_horizons_solved', 'yes'), 'fields')


if __name__ == '__main__':
    unittest.main()
