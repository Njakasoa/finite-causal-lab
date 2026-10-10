"""Controls that reject incomplete primal/dual and integer-recovery proofs."""
import copy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest
from certificates.variance_obstruction import verify


class VarianceObstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads((Path(__file__).resolve().parents[1] /
                             'experiments/round19/obstruction_certificate.json').read_text())

    def reject(self, mutate, reason=None):
        doc = copy.deepcopy(self.doc)
        mutate(doc)
        with self.assertRaisesRegex(ValueError, reason or '.'):
            verify(doc)

    def test_exact_primal_dual_and_recovery(self):
        report = verify(self.doc)
        self.assertEqual(report['central_cells'], 90)
        self.assertEqual(report['dual_tight_cells'], 67)
        self.assertEqual(report['recovery_calendars'], 864)
        self.assertGreater(F(report['constant']), F(report['ray_bound']))

    def test_dual_violation_outside_primal_support(self):
        # This preserves all primal-support equalities and the dual objective.
        # An inactive cell violates the inequality: support-only checks miss it.
        def mutate(d):
            for i in range(3):
                d['potentials'][1][0][i] = str(F(d['potentials'][1][0][i])+1)
            for t in (1, 2):
                d['potentials'][1][t][3] = str(F(d['potentials'][1][t][3])-F(1, 2))
        self.reject(mutate, 'pointwise dual inequality')

    def test_inverse_witness_not_just_centered(self):
        def mutate(d):
            d['inverse_witness'][0][0] = str(F(d['inverse_witness'][0][0])+1)
            d['inverse_witness'][0][1] = str(F(d['inverse_witness'][0][1])-1)
        self.reject(mutate, 'inverse equation')

    def test_scalar_lower_bound_is_not_optimum(self):
        self.reject(lambda d: d.update(optimal_constant=d['ray_bound']), 'constant')

    def test_other_profile_exclusion_must_remain_strict(self):
        self.reject(lambda d: d.update(next_profile_bound=d['optimal_constant']), 'separation')

    def test_wrong_integer_seed(self):
        def mutate(d):
            d['seed'][0]['weight'] = str(F(d['seed'][0]['weight'])+1)
        self.reject(mutate, 'calendar margins')

    def test_wrong_period_increment(self):
        def mutate(d):
            d['increment'][0]['weight'] = str(F(d['increment'][0]['weight'])+1)
        self.reject(mutate, 'period nine step')

    def test_duplicate_primal_cell(self):
        self.reject(lambda d: d['optimal_tensor'].append(d['optimal_tensor'][0]), 'support')

    def test_negative_weight(self):
        self.reject(lambda d: d['optimal_tensor'][0].update(weight='-1'), 'support')

    def test_missing_recovery_branch(self):
        self.reject(lambda d: d['regularized'].pop(), 'regularization coverage')

    def test_mixture_weight_must_match(self):
        self.reject(lambda d: d['regularized'][0]['cells'][0].update(weight='1'), 'regularized mixture')

    def test_block_must_be_integral(self):
        self.reject(lambda d: d['regularized'][0].update(period=9), 'integer block')


if __name__ == '__main__':
    unittest.main()
