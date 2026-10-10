"""Independent certificate rejection tests, including active order constraints."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from certificates.two_round_ordered_profiles import verify
ROOT=Path(__file__).resolve().parents[1]

class TwoRoundOrderedTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.data=json.loads((ROOT/'experiments/round23/two_round.json').read_text())
 def test_all_profiles(self):
  result=verify(self.data);self.assertEqual(result['cases'],16);self.assertEqual(result['pooled_cases'],11)
 def test_inverse_corruption(self):
  d=deepcopy(self.data);d['cases'][1]['full_potential'][0][0]='999'
  with self.assertRaises(ValueError):verify(d)
 def test_global_dual_corruption(self):
  d=deepcopy(self.data);d['cases'][1]['global_dual'][0]='-999'
  with self.assertRaises(ValueError):verify(d)
 def test_active_multiplier_corruption(self):
  d=deepcopy(self.data);d['cases'][1]['solution']['multipliers'][0]='999'
  with self.assertRaises(ValueError):verify(d)
 def test_transport_corruption(self):
  d=deepcopy(self.data);d['cases'][1]['solution']['C'][0][0]='999'
  with self.assertRaises(ValueError):verify(d)
 def test_energy_corruption(self):
  d=deepcopy(self.data);d['cases'][1]['solution']['energy']='999'
  with self.assertRaises(ValueError):verify(d)
 def test_seed_corruption(self):
  d=deepcopy(self.data);d['cases'][1]['seed']['cells'][0][1]='999'
  with self.assertRaises(ValueError):verify(d)
 def test_missing_case(self):
  d=deepcopy(self.data);d['cases'].pop()
  with self.assertRaises(ValueError):verify(d)
