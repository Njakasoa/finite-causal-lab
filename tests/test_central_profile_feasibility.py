"""Independent certificate corruption checks for the CP construction."""
import copy,json
from pathlib import Path
import unittest
from experiments.round21_escape.verify_profiles import verify_object


class CentralProfileFeasibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc=json.loads((Path(__file__).resolve().parents[1]/'experiments/round21_escape/profile_feasibility.json').read_text())

    def reject(self,mutation):
        doc=copy.deepcopy(self.doc);mutation(doc)
        with self.assertRaises(AssertionError):verify_object(doc)

    def test_full_certificate_with_boundary_cases(self):
        result=verify_object(self.doc)
        self.assertEqual(result['profiles'],85)
        self.assertEqual(result['rejections'],7)
        self.assertEqual(result['strict_period_reductions'],6)

    def test_actual_cells_must_match_degrees(self):
        self.reject(lambda d:d['profiles'][0]['realizations'][0]['cells'][0].__setitem__(1,99))

    def test_target_degrees_cannot_replace_recount(self):
        self.reject(lambda d:d['profiles'][0]['realizations'][0]['lower_degrees'][0].__setitem__(0,999))

    def test_threshold_requires_rational_inequalities(self):
        self.reject(lambda d:d['profiles'][0].update(threshold=0))

    def test_period_must_preserve_degree_lattice(self):
        self.reject(lambda d:d['period_examples'][0].update(P_deg=1))

    def test_persistent_boundary_cannot_be_removed(self):
        self.reject(lambda d:d['rejections'][0].update(eventual_reasons=[]))

    def test_layer_mass_must_match_actual_cells(self):
        self.reject(lambda d:d['generic_layers'][1].update(mass=999))


if __name__=='__main__':unittest.main()
