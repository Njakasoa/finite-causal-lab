import copy,json
from pathlib import Path
import unittest
from certificates.variance_escape_profiles import verify


class VarianceEscapeProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc=json.loads((Path(__file__).resolve().parents[1]/'experiments/round21/profile_certificate.json').read_text())

    def reject(self,mutation,reason):
        doc=copy.deepcopy(self.doc);mutation(doc)
        with self.assertRaisesRegex(ValueError,reason):verify(doc)

    def test_profiles_and_integer_recovery(self):
        result=verify(self.doc)
        self.assertEqual(result['strict_escape_cases'],16)
        self.assertFalse(result['global_optimum_claim'])

    def test_contract_parameters(self):
        self.reject(lambda d:d['parameters'].update(T=3),'parameter scope')

    def test_face_cannot_replace_optimum(self):
        self.reject(lambda d:d['cases'][52].update(energy='56/3'),'energy')

    def test_inverse_must_hold_in_full_space(self):
        self.reject(lambda d:d['cases'][52]['inverse'].__setitem__(0,'1'),'tangent|inverse equation')

    def test_all_layer_degrees_fixed(self):
        self.reject(lambda d:d['cases'][52]['B'][0].__setitem__(2,'0'),'layer one degrees')

    def test_integer_seed_profile(self):
        self.reject(lambda d:d['cases'][52]['seed'][0].__setitem__(0,99),'calendar margins')

    def test_integer_recovery_period(self):
        self.reject(lambda d:d['cases'][52].update(period=2),'integer block')

    def test_missing_zero_boundary(self):
        self.reject(lambda d:d['cases'].pop(40),'coverage')


if __name__=='__main__':unittest.main()
