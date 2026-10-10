"""Regression and corruption checks for path witnesses and dense exclusions."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from certificates.sparse_memory import verify as verify_sparse
from experiments.round11_counterexamples.certify import verify as verify_dense


ROOT = Path(__file__).resolve().parents[1]


class SparseMemoryCertificates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT/'experiments/round11/certificate.json').read_text())

    def reject(self, change):
        document = deepcopy(self.archive)
        change(document)
        with self.assertRaises(ValueError):
            verify_sparse(document)

    def test_all_complete_laws_and_memory_example(self):
        result = verify_sparse(self.archive)
        self.assertEqual((result['models'], result['complete_laws']), (12, 278))
        self.assertEqual(result['finite_exhaustive_optima'], 0)
        self.assertEqual(result['cases'][7]['parameters'], [100, 93, 10])
        self.assertEqual(result['cases'][7]['success_lower'], '1/3')
        self.assertTrue(all(F(c['success_lower']) == F(1, 4) for c in result['cases'][8:]))

    def test_missing_model(self):
        self.reject(lambda d: d['cases'].pop())

    def test_false_path_minor(self):
        self.reject(lambda d: d['cases'][1]['spectral']['upper_minors'].__setitem__(-1, '1'))

    def test_lower_endpoint_past_root(self):
        self.reject(lambda d: d['cases'][1]['spectral']['success_interval'].__setitem__(0, '2/5'))

    def test_wrong_initial_information(self):
        self.reject(lambda d: d['cases'][0]['model']['encoder'][0].reverse())

    def test_hidden_extra_state(self):
        self.reject(lambda d: d['cases'][0]['model']['kernels'][0][0][0].__setitem__(1, 3))

    def test_false_feedback_distance(self):
        self.reject(lambda d: d['cases'][0]['feedback_laws'][0].__setitem__('tv', '0'))

    def test_universal_machine_claim(self):
        self.reject(lambda d: d.__setitem__('scope', 'All stochastic kernels were enumerated.'))


class DenseThreeRoundCertificates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT/'experiments/round11_counterexamples/certificate.json').read_text())

    def reject(self, change):
        document = deepcopy(self.archive)
        change(document)
        with self.assertRaises(ValueError):
            verify_dense(document)

    def test_all_calendar_types_are_covered(self):
        result = verify_dense(self.archive)
        self.assertEqual([r['verified_types'] for r in result], [32, 114])
        self.assertEqual(sum(r['excluded_types'] for r in result), 144)
        self.assertTrue(all(r['all_optimal_normal_form_partitions_balanced'] for r in result))

    def test_missing_dual_exclusion(self):
        self.reject(lambda d: d['instances'][0]['exclusions'].pop())

    def test_duplicate_dual_exclusion(self):
        self.reject(lambda d: d['instances'][0]['exclusions'].__setitem__(1, d['instances'][0]['exclusions'][0]))

    def test_primal_witness_misses_preparations(self):
        self.reject(lambda d: d['instances'][0]['winner'].__setitem__('weights', [0]*8))

    def test_forged_primal_success(self):
        self.reject(lambda d: d['instances'][0]['winner'].__setitem__('success', '1'))

    def test_false_repetition_refutation(self):
        self.reject(lambda d: d['instances'][0].__setitem__('repeated_two_round_type', d['instances'][0]['winner']['tensor']))

    def test_float_dual_weight(self):
        self.reject(lambda d: d['instances'][0]['exclusions'][0]['weights'].__setitem__(0, 0.0))

    def test_negative_threshold(self):
        self.reject(lambda d: d['instances'][0].__setitem__('threshold', '-1'))


if __name__ == '__main__':
    unittest.main()
