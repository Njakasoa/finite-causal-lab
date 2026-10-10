"""Adversarial checks for round14 certificates and exact FB.4 identities.

The archived certificate is verified directly; the discovery and generator
are never invoked by these tests. Polynomial checks use integer coefficients.
"""

import copy
import importlib.util
import json
from math import comb
from pathlib import Path
import unittest


ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'experiments/round14_search'
SPEC=importlib.util.spec_from_file_location('round14_exact_certifier',FOLDER/'certify.py')
CERTIFIER=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CERTIFIER)


def polynomial_add(left,right):
    result=[0]*max(len(left),len(right))
    for degree,coefficient in enumerate(left):result[degree]+=coefficient
    for degree,coefficient in enumerate(right):result[degree]+=coefficient
    while len(result)>1 and not result[-1]:result.pop()
    return result


def polynomial_scale(poly,factor):
    return [factor*coefficient for coefficient in poly]


def polynomial_multiply(left,right):
    result=[0]*(len(left)+len(right)-1)
    for i,a in enumerate(left):
        for j,b in enumerate(right):result[i+j]+=a*b
    while len(result)>1 and not result[-1]:result.pop()
    return result


def polynomial_power(poly,exponent):
    result=[1]
    for _ in range(exponent):result=polynomial_multiply(result,poly)
    return result


def translate_by_two(poly):
    """Expand p(t+2) by the binomial theorem, from coefficients of p(q)."""
    return [sum(coefficient*comb(degree,j)*2**(degree-j)
                for degree,coefficient in enumerate(poly) if degree>=j)
            for j in range(len(poly))]


def fb4_numerators():
    q=[0,1]
    d=[1,8]
    e=[3,8]
    w=[1,2]
    common=polynomial_add(polynomial_scale(polynomial_power(w,2),2),[3])
    low_first=polynomial_multiply(common,polynomial_power(d,3))
    low_second=polynomial_multiply(polynomial_scale(w,4),
        polynomial_multiply(polynomial_power(e,2),polynomial_add(polynomial_multiply(q,d),[2])))
    high_first=polynomial_multiply(common,polynomial_power(e,2))
    high_second=polynomial_multiply(polynomial_scale(w,4),
        polynomial_multiply(d,polynomial_add(polynomial_multiply(polynomial_add(q,[1]),d),[4])))
    return (polynomial_add(low_first,polynomial_scale(low_second,-1)),
            polynomial_add(high_first,polynomial_scale(high_second,-1)))


class BinaryFourRoundCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document=json.loads((FOLDER/'certificate.json').read_text())

    def mutated(self):
        return copy.deepcopy(self.document)

    def test_complete_archived_certificate(self):
        rows=CERTIFIER.verify(self.document)
        self.assertEqual([(row['n'],row['m'],row['T']) for row in rows],[(9,2,4),(11,2,4)])
        self.assertEqual([row['covered_balanced_tensors'] for row in rows],[2452,8739])
        self.assertEqual([row['verified_types'] for row in rows],[201,598])
        self.assertEqual([row['excluded_types'] for row in rows],[199,595])
        self.assertEqual([row['retained_types'] for row in rows],[2,3])
        self.assertEqual(sum(row['covered_tensors'] for row in rows),9033664)

    def test_missing_exclusion_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['exclusions'].pop()
        with self.assertRaisesRegex(ValueError,'incomplete balanced-tensor coverage'):
            CERTIFIER.verify(document)

    def test_duplicate_orbit_is_rejected(self):
        document=self.mutated()
        row=document['instances'][0]['exclusions'][0]
        document['instances'][0]['exclusions'].append(copy.deepcopy(row))
        with self.assertRaisesRegex(ValueError,'duplicate tensor orbit'):
            CERTIFIER.verify(document)

    def test_forged_threshold_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['threshold']='0'
        with self.assertRaisesRegex(ValueError,'incorrect threshold'):
            CERTIFIER.verify(document)

    def test_nonexcluding_dual_is_rejected(self):
        document=self.mutated()
        row=document['instances'][0]['exclusions'][0]
        singleton=next(i for i,count in enumerate(row['tensor']) if count==1)
        row['weights']=[int(i==singleton) for i in range(16)]
        # Only one label has positive weight: all four nonzero block sums
        # and its weight are1, so its dual product is1 and excludes nothing.
        with self.assertRaisesRegex(ValueError,'dual exclusion fails'):
            CERTIFIER.verify(document)

    def test_forged_primal_product_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['retained'][0]['success']='1/2'
        with self.assertRaisesRegex(ValueError,'incorrect primal success'):
            CERTIFIER.verify(document)

    def test_forged_primal_probability_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['retained'][0]['probabilities'][0][1][0]='1'
        with self.assertRaisesRegex(ValueError,'incorrect primal probabilities'):
            CERTIFIER.verify(document)

    def test_unknown_field_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['retained'][0]['unverified_transition']='1'
        with self.assertRaisesRegex(ValueError,'incorrect fields'):
            CERTIFIER.verify(document)

    def test_float_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['exclusions'][0]['weights'][0]=1.0
        with self.assertRaisesRegex(ValueError,'inexact or unsupported JSON type'):
            CERTIFIER.verify(document)

    def test_bool_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['m']=True
        with self.assertRaisesRegex(ValueError,'inexact or unsupported JSON type'):
            CERTIFIER.verify(document)

    def test_fb4_low_polynomial_identity(self):
        low,high=fb4_numerators()
        coefficients=translate_by_two(low)
        self.assertEqual(coefficients,[469,3020,2400,512])
        self.assertTrue(all(coefficient>0 for coefficient in coefficients))

    def test_fb4_high_polynomial_identity(self):
        low,high=fb4_numerators()
        coefficients=translate_by_two(high)
        self.assertEqual(coefficients,[433,332,64])
        self.assertTrue(all(coefficient>0 for coefficient in coefficients))


if __name__=='__main__':
    unittest.main()
