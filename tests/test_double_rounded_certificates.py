"""Checks of independently bracketed spectra and rejection of false certificates."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from certificates.double_rounded_spectrum import verify


ROOT = Path(__file__).resolve().parents[1]


class DoubleRoundedCertificates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT / 'experiments/round10/certificate.json').read_text())

    def reject(self, mutation):
        data = deepcopy(self.archive)
        mutation(data)
        with self.assertRaises(ValueError):
            verify(data)

    def test_all_sixteen_witnesses_are_verified(self):
        result = verify(self.archive)
        self.assertEqual(result['verified_witnesses'], 16)
        self.assertEqual(result['positive_leading_minors'], 85)
        self.assertEqual(result['finite_global_optima'], 0)

    def test_three_state_brackets_match_independent_optimal_cubics(self):
        for case in self.archive['instances'][:3]:
            h = case['q'] // 2
            def cubic(z):
                return z**3-z**2-(3*h*h+2)*z-(2*h**3-h*h-4*h-1)
            lower, upper = map(F, case['matrix_norm_interval'])
            self.assertLess(cubic(lower), 0)
            self.assertGreater(cubic(upper), 0)
            self.assertEqual(F(case['asymptotic_constant']), F(4, 81))

    def test_four_state_constants_match_independent_convex_derivation(self):
        for case in self.archive['instances'][3:8]:
            self.assertEqual(F(case['asymptotic_constant']), F(9, 128))

    def test_missing_witness_is_rejected(self):
        self.reject(lambda d: d['instances'].pop())

    def test_duplicate_witness_is_rejected(self):
        self.reject(lambda d: d['instances'].__setitem__(1, deepcopy(d['instances'][0])))

    def test_asymmetry_is_rejected(self):
        self.reject(lambda d: d['instances'][0]['matrix'][0].__setitem__(1, 99))

    def test_wrong_constant_is_rejected(self):
        self.reject(lambda d: d['instances'][0].__setitem__('asymptotic_constant', '1/2'))

    def test_wrong_relaxation_is_rejected(self):
        self.reject(lambda d: d['instances'][0]['lambda_polynomial_ascending'].__setitem__(0, '0'))

    def test_wrong_second_layer_orientation_is_rejected(self):
        self.reject(lambda d: d['instances'][-1]['small_class_indices'].reverse())

    def test_wrong_upper_minor_is_rejected(self):
        self.reject(lambda d: d['instances'][0]['upper_leading_principal_minors'].__setitem__(0, 1))

    def test_wrong_lower_determinant_is_rejected(self):
        self.reject(lambda d: d['instances'][0].__setitem__('lower_determinant', 0))

    def test_floating_endpoint_is_rejected(self):
        self.reject(lambda d: d['instances'][0]['lambda_interval'].__setitem__(0, 18.5))

    def test_fake_scaled_gap_is_rejected(self):
        self.reject(lambda d: d['instances'][0].__setitem__('scaled_gap_interval', ['0', '0']))

    def test_finite_optimality_claim_is_rejected(self):
        self.reject(lambda d: d.__setitem__('scope', 'These matrices minimize every finite instance.'))


if __name__ == '__main__':
    unittest.main()
