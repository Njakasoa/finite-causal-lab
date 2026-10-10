"""Independent exact checks of the three small-case proof witnesses.

No generator or model checker is imported. Products are recomputed directly
from four explicit blocks, independently of the archived cell expansion.
"""

from fractions import Fraction as F
import json
from math import prod
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    1: ((16, 1, 25), F(3, 20), F(6, 5), F(3090, 1921),
        (F(256, 1681), None, F(25, 164)), (77, None, 8), 1141068068380),
    2: ((28, 29, 33), F(233, 10000), F(10, 9), F(42390, 16561),
        (F(153664, 6579225), F(707281, 30215700), F(131769, 5595500)),
        (3680575, 32551900, 13938500), 109748683535120000),
    3: ((66, 67, 73), F(1591, 250000), F(14, 13), F(237146, 66977),
        (F(131769, 20702500), F(20151121, 3164616000), F(28398241, 4430462400)),
        (4572500, 2876194000, 50694571600), 1049874622473669820896),
}
KINDS = ("special", "cross", "triple")


def direct_blocks(q):
    h, n = q-1, 2*q+1
    first = set(range(1, h+1))
    second = set(range(h+1, 2*h+1))
    last = {2*h+1, 2*h+2}
    high = ({0, 2*h+1} | first, {0, 2*h+2} | second,
            second | last, first | last)
    universe = set(range(n))
    return [(universe-block, block) for block in high]


def stationary_sign(y, h):
    # A positive multiple of the archived polynomial, obtained instead
    # from the equality between special and crossed word probabilities.
    x = (h+2*y)/y**4-h
    return x**4*(h+y)*(h+2*y)-(x+h)*(x+h+y)


class BinaryFourRoundSmallTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT/'experiments/round14_small/derivation.json').read_text())

    def check_witness(self, record):
        q, h = record['q'], record['q']-1
        n = 2*q+1
        weights_tuple = tuple(record['weights_by_class'][kind] for kind in KINDS)
        x, c, y = weights_tuple
        self.assertTrue(all(type(value) is int and value > 0 for value in weights_tuple))
        weights = [x]+[c]*(2*h)+[y, y]
        self.assertEqual(record['weights'], weights)
        blocks = direct_blocks(q)
        self.assertEqual([[len(block) for block in partition] for partition in blocks], [[q, q+1]]*4)
        sums = [[sum(weights[label] for label in block) for block in partition] for partition in blocks]
        self.assertEqual(record['block_sums'], sums)
        rows = [[int(label in blocks[t][1]) for t in range(4)] for label in range(n)]
        self.assertEqual(record['rows'], rows)
        classes = ['special']+['cross']*(2*h)+['triple', 'triple']
        self.assertEqual(record['weight_classes'], classes)
        products = [prod(F(weights[label], sums[t][int(label in blocks[t][1])]) for t in range(4))
                    for label in range(n)]
        self.assertEqual(record['products'], list(map(str, products)))
        class_values = (products[0], products[1] if h else None, products[-1])
        for kind, value in zip(KINDS, class_values):
            self.assertEqual(record['class_products'][kind], str(value) if value is not None else None)
        z = F(record['z'])
        cost = ((2*q-3)*z**2+3*z**3+z)/(1+z**4)
        self.assertEqual(F(record['outside_cost']), cost)
        minimum = min(products)
        self.assertEqual(F(record['minimum_product']), minimum)
        comparison = minimum*cost**4
        self.assertEqual(F(record['exclusion_product']), comparison)
        self.assertIs(record['clears_outside_bound'], comparison > 1)
        return class_values, cost

    def test_three_table_rows_and_integer_comparisons(self):
        self.assertEqual([row['q'] for row in self.archive['proof_witnesses']], [1, 2, 3])
        for record in self.archive['proof_witnesses']:
            with self.subTest(q=record['q']):
                weights, threshold, z, expected_cost, expected_products, expected_crosses, expected_bound_cross = EXPECTED[record['q']]
                self.assertEqual(tuple(record['weights_by_class'][kind] for kind in KINDS), weights)
                self.assertEqual(F(record['threshold']), threshold)
                self.assertEqual(F(record['z']), z)
                products, cost = self.check_witness(record)
                self.assertEqual(products, expected_products)
                self.assertEqual(cost, expected_cost)
                for kind, value, expected_cross in zip(KINDS, products, expected_crosses):
                    if value is None:
                        self.assertIsNone(record['product_threshold_crosses'][kind])
                    else:
                        cross = value.numerator*threshold.denominator-value.denominator*threshold.numerator
                        self.assertEqual(cross, expected_cross)
                        self.assertEqual(record['product_threshold_crosses'][kind], cross)
                        self.assertGreater(cross, 0)
                cross = threshold.numerator*cost.numerator**4-threshold.denominator*cost.denominator**4
                self.assertEqual(cross, expected_bound_cross)
                self.assertEqual(record['threshold_cost_cross'], cross)
                self.assertGreater(cross, 0)

    def test_root_brackets_and_exact_weight_approximations(self):
        self.assertEqual([row['q'] for row in self.archive['cases']], [2, 3])
        for case in self.archive['cases']:
            h = case['q']-1
            self.assertEqual(case['h'], h)
            self.assertEqual(case['bisection_steps'], 50)
            self.assertEqual(case['initial_interval'], ['1', '6/5'])
            lo, hi = map(F, case['root_interval'])
            self.assertEqual(hi-lo, F(1, 5*2**50))
            self.assertGreater(stationary_sign(lo, h), 0)
            self.assertLessEqual(stationary_sign(hi, h), 0)
            self.assertGreater(stationary_sign(F(1), h), 0)
            self.assertLess(stationary_sign(F(6, 5), h), 0)
            for bounds, supplied in ((map(F, case['initial_interval']), case['initial_values']),
                                     ((lo, hi), case['root_values'])):
                values = [stationary_sign(y, h)*y**16/(h+2*y) for y in bounds]
                self.assertEqual(list(map(F, supplied)), values)
            midpoint = (lo+hi)/2
            self.assertEqual(F(case['y_midpoint']), midpoint)
            self.assertEqual(F(case['x_from_midpoint']), (h+2*midpoint)/midpoint**4-h)
            self.assertGreater(h+2*hi-h*hi**4, 0)

    def test_every_rounding_attempt_including_failures(self):
        attempts = 0
        for case in self.archive['cases']:
            self.assertEqual(case['coarse_scales'], [10, 30, 50, 100, 300, 1000])
            self.assertEqual([row['scale'] for row in case['coarse_attempts']], case['coarse_scales'])
            x, y = F(case['x_from_midpoint']), F(case['y_midpoint'])
            for record in case['coarse_attempts']+case['ascending_attempts']:
                attempts += 1
                self.assertEqual(record['q'], case['q'])
                self.assertEqual(record['z'], str(EXPECTED[case['q']][2]))
                self.check_witness(record)
                scale = record['scale']
                self.assertEqual(record['weights_by_class']['cross'], scale)
                for kind, exact in (('special', scale*x), ('triple', scale*y)):
                    rounded = record['weights_by_class'][kind]
                    difference = abs(exact-rounded)
                    self.assertLessEqual(difference, F(1, 2))
                    if difference == F(1, 2):
                        self.assertEqual(rounded % 2, 0)
        self.assertEqual(attempts, 108)

    def test_first_success_is_first_in_the_prescribed_search(self):
        for case in self.archive['cases']:
            expected = {2: 29, 3: 67}[case['q']]
            search = case['ascending_attempts']
            self.assertEqual(case['ascending_limit'], 150)
            self.assertEqual([row['scale'] for row in search], list(range(1, expected+1)))
            self.assertTrue(all(not row['clears_outside_bound'] for row in search[:-1]))
            self.assertTrue(search[-1]['clears_outside_bound'])
            self.assertEqual(case['first_success_scale'], expected)
            self.assertEqual(case['first_success_weights'], search[-1]['weights_by_class'])
            self.assertEqual(tuple(search[-1]['weights_by_class'][kind] for kind in KINDS), EXPECTED[case['q']][0])


if __name__ == '__main__':
    unittest.main()
