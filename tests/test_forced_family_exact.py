"""Corruption controls for a universal rational primal/dual certificate."""
import copy
import json
from pathlib import Path
import unittest
from certificates.forced_family_exact import verify


class ForcedFamilyExactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc=json.loads((Path(__file__).resolve().parents[1]/'experiments/round20/symbolic_family_candidate.json').read_text())

    def reject(self,mutate,reason):
        doc=copy.deepcopy(self.doc);mutate(doc)
        with self.assertRaisesRegex(ValueError,reason):verify(doc)

    def test_universal_certificate(self):
        report=verify(self.doc)
        self.assertGreater(report['distinct_exact_identity_points'],report['degree_bound'])
        self.assertEqual(report['central_orbits'],13)

    def test_cannot_extend_to_two(self):
        self.reject(lambda d:d.update(parameter='r>=2'),'scope')

    def test_pole_inside_domain(self):
        self.reject(lambda d:d['constant'].update(denominator=['-5','1']),'denominator positivity')

    def test_fake_translated_sign(self):
        self.reject(lambda d:d['positivity']['strict_ray_gap']['numerator_at_four'].__setitem__(0,'0'),'translated numerator')

    def test_missing_inactive_orbit(self):
        self.reject(lambda d:d['orbits'].pop(3),'complete central orbit coverage')

    def test_scalar_bound_cannot_replace_optimum(self):
        self.reject(lambda d:d.update(constant=d['ray_bound']),'constant identity')

    def test_broken_inverse(self):
        self.reject(lambda d:d['h'].__setitem__(0,d['h'][1]),'tangent inverse|inverse identities')

    def test_dual_potential_corruption(self):
        self.reject(lambda d:d['potentials'].__setitem__(0,d['potentials'][1]),'complementary slackness')

    def test_nonminimal_exclusion_cannot_be_weak(self):
        self.reject(lambda d:d['positivity']['other_profile_exclusion'].update(strictly_positive=False),'strict status')

    def test_claude_multiclass_correction(self):
        from experiments.round20.audit_claude import check
        self.assertEqual(check()['lower_bound'],'5832/498575')


if __name__=='__main__':unittest.main()
