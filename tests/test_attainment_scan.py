"""Archived primal and Farkas witnesses must remain exact and strict."""
import copy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest
from certificates.attainment_scan import verify_record


class AttainmentScanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = [json.loads(line) for line in (Path(__file__).resolve().parents[1] /
                       'experiments/round19/expanded_scan.jsonl').read_text().splitlines()]

    def test_margin_obstruction_certificate(self):
        doc = next(d for d in self.records if not d['margins']['feasible'])
        self.assertEqual(verify_record(doc), 'margin_obstruction')

    def test_eigen_obstruction_certificate(self):
        doc = next(d for d in self.records if d['joint'] and not d['joint']['feasible'])
        self.assertEqual(verify_record(doc), 'eigen_obstruction')

    def test_zero_farkas_vector_cannot_prove_infeasibility(self):
        d = copy.deepcopy(next(d for d in self.records if not d['margins']['feasible']))
        d['margins']['dual'] = ['0']*len(d['margins']['dual'])
        d['margins']['dual_value'] = '0'
        with self.assertRaisesRegex(ValueError, 'strict Farkas separation'):
            verify_record(d)

    def test_feasible_weights_must_match_all_equations(self):
        d = copy.deepcopy(next(d for d in self.records if d['joint'] and d['joint']['feasible']))
        d['joint']['weights'][0] = str(F(d['joint']['weights'][0])+1)
        with self.assertRaisesRegex(ValueError, 'primal equality'):
            verify_record(d)


if __name__ == '__main__':
    unittest.main()
