"""Acceptance and adversarial rejection of archived round-13 certificates."""

import copy
import importlib.util
import json
from pathlib import Path
import unittest


ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'experiments/round13_search'
SPEC=importlib.util.spec_from_file_location('round13_exact_certifier',FOLDER/'certify.py')
CERTIFIER=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CERTIFIER)


class BinaryHorizonCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document=json.loads((FOLDER/'certificate.json').read_text())

    def mutated(self):
        return copy.deepcopy(self.document)

    def test_all_four_cases_verify(self):
        rows=CERTIFIER.verify(self.document)
        self.assertEqual([(row['n'],row['T']) for row in rows],[(5,4),(5,5),(7,4),(7,5)])
        self.assertEqual([row['verified_types'] for row in rows],[17,35,62,272])
        self.assertEqual([row['retained_types'] for row in rows],[1,2,2,2])
        self.assertEqual(sum(row['excluded_types'] for row in rows),379)
        self.assertEqual(sum(row['covered_tensors'] for row in rows),13183296)
        self.assertEqual(sum(row['covered_balanced_multisets'] for row in rows),652289)

    def test_missing_exclusion_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['exclusions'].pop()
        with self.assertRaisesRegex(ValueError,'incomplete balanced-calendar coverage'):
            CERTIFIER.verify(document)

    def test_duplicate_orbit_is_rejected(self):
        document=self.mutated()
        first=document['instances'][0]['exclusions'][0]
        document['instances'][0]['exclusions'].append(copy.deepcopy(first))
        with self.assertRaisesRegex(ValueError,'duplicate calendar orbit'):
            CERTIFIER.verify(document)

    def test_nonexcluding_dual_is_rejected(self):
        document=self.mutated()
        # A point-mass dual has all its positive-label products equal to1;
        # it cannot certify a success below this case's threshold <1.
        document['instances'][0]['exclusions'][0]['weights']=[1,0,0,0,0]
        with self.assertRaisesRegex(ValueError,'dual exclusion fails'):
            CERTIFIER.verify(document)

    def test_wrong_primal_probability_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['retained'][0]['probabilities'][0][0]='1'
        with self.assertRaisesRegex(ValueError,'incorrect primal probabilities'):
            CERTIFIER.verify(document)

    def test_wrong_claimed_success_is_rejected(self):
        document=self.mutated()
        document['instances'][0]['retained'][0]['success']='1/2'
        with self.assertRaisesRegex(ValueError,'incorrect primal success'):
            CERTIFIER.verify(document)

    def test_extra_field_is_rejected(self):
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
        document['instances'][0]['retained'][0]['weights'][0]=True
        with self.assertRaisesRegex(ValueError,'inexact or unsupported JSON type'):
            CERTIFIER.verify(document)


if __name__=='__main__':
    unittest.main()
