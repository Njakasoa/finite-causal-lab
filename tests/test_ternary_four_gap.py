"""Certificate corruption controls for the ternary four-round coefficient."""
import copy
import json
from pathlib import Path
import unittest
from certificates.ternary_four_gap import verify


class TernaryFourGapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads((Path(__file__).resolve().parents[1] /
                             'experiments/round18_construction/certificate.json').read_text())

    def reject(self, mutate):
        doc = copy.deepcopy(self.doc)
        mutate(doc)
        with self.assertRaises(ValueError):
            verify(doc)

    def test_exact_archive(self):
        self.assertEqual(verify(self.doc)['recovery_calendars'], 2592)

    def test_false_constant(self):
        self.reject(lambda d: d['limits'][0].update(phi='1/100'))

    def test_corrupted_eigenvalue(self):
        self.reject(lambda d: d['limits'][0].update(eigenvalue='4'))

    def test_corrupted_seed(self):
        self.reject(lambda d: d['seeds'][0]['cells'][0].update(weight='2'))

    def test_duplicate_cells(self):
        self.reject(lambda d: d['limits'][0]['cells'].append(d['limits'][0]['cells'][0]))

    def test_corrupted_increment(self):
        self.reject(lambda d: d['increment'][0].update(weight='2'))

    def test_missing_class(self):
        self.reject(lambda d: d['limits'].pop())

    def test_missing_regularization(self):
        self.reject(lambda d: d['regularized'].pop())

    def test_corrupted_mixture(self):
        self.reject(lambda d: d['regularized'][0].update(epsilon='1/3'))

    def test_noninteger_block(self):
        self.reject(lambda d: d['regularized'][0].update(denominator=4))

    def test_false_variance_law(self):
        self.reject(lambda d: d['limits'][0].update(layer_sum_laws=[{'0':'2'},{'0':'1'}]))

    def test_formalization_not_claimed(self):
        self.reject(lambda d: d.update(compiled_formalization=True))


if __name__ == '__main__':
    unittest.main()
