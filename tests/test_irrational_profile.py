"""Mutations exercise separate algebraic identity, sign and scope obligations."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from certificates.irrational_profile import verify,verify_rational,verify_unique
ROOT=Path(__file__).resolve().parents[1]

class IrrationalProfileTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.c=json.loads((ROOT/'experiments/round24_asymmetric/quartic_review.json').read_text())
  cls.r=json.loads((ROOT/'experiments/round24/rational_bounds.json').read_text())
 def test_algebraic_certificate(self):
  result=verify(self.c);self.assertEqual(result['energy_degree'],4);self.assertEqual(result['cells'],54)
 def test_unique_coupling(self):self.assertEqual(verify_unique(self.c)['column_rank'],20)
 def test_rational_certificate(self):self.assertEqual(verify_rational(self.r)['precision_bits'],100)
 def test_wrong_root_interval(self):
  c=deepcopy(self.c);c['parameter_interval']=['7/2','351/100']
  with self.assertRaises(AssertionError):verify(c)
 def test_changed_profile_energy(self):
  c=deepcopy(self.c);c['energy'][0]='0'
  with self.assertRaises(AssertionError):verify(c)
 def test_dual_not_merely_support(self):
  c=deepcopy(self.c);c['dual'][0][0]='-100000000'
  with self.assertRaises((AssertionError,ValueError)):verify(c)
 def test_altered_primal(self):
  c=deepcopy(self.c);j=next(i for i,a in enumerate(c['weights']) if any(x!='0' for x in a));c['weights'][j][0]='7'
  with self.assertRaises(AssertionError):verify(c)
 def test_bad_energy_polynomial(self):
  c=deepcopy(self.c);c['energy_polynomial'][0]+=2
  with self.assertRaises(AssertionError):verify(c)
 def test_rational_negative_weight(self):
  c=deepcopy(self.r);c['weights'][0]='-1'
  with self.assertRaises(AssertionError):verify_rational(c)
 def test_rational_false_bound(self):
  c=deepcopy(self.r);c['bounds'][0]='283'
  with self.assertRaises(AssertionError):verify_rational(c)
 def test_rational_bad_dual(self):
  c=deepcopy(self.r);c['dual']=['0']*24
  with self.assertRaises(AssertionError):verify_rational(c)

 def test_claude_controls(self):
  from experiments.round24.verify_claude_controls import verify as check
  doc=json.loads((ROOT/'experiments/round24/claude_controls.json').read_text())
  self.assertEqual(check(doc)['global_dual_inequalities'],40)
 def test_claude_wrong_scale(self):
  from experiments.round24.verify_claude_controls import verify as check
  doc=json.loads((ROOT/'experiments/round24/claude_controls.json').read_text());doc['cases'][1]['phi']='1'
  with self.assertRaises(AssertionError):check(doc)
 def test_claude_bad_dual(self):
  from experiments.round24.verify_claude_controls import verify as check
  doc=json.loads((ROOT/'experiments/round24/claude_controls.json').read_text());doc['cases'][1]['dual']=['0']*20
  with self.assertRaises(AssertionError):check(doc)

if __name__=='__main__':unittest.main()
