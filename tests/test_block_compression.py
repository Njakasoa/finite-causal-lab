"""Corrupt certificate quantities that can survive simple margin checks."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from certificates.block_balancing import verify as balance
from certificates.category_compression import verify as compress
ROOT=Path(__file__).resolve().parents[1]

class BlockCompressionTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.b=json.loads((ROOT/'experiments/round22/balancing.json').read_text())
  cls.c=json.loads((ROOT/'experiments/round22/compression.json').read_text())
 def test_balancing(self):
  self.assertEqual(balance(self.b)['balancing_steps'],14)
 def test_compression(self):
  self.assertTrue(compress(self.c)['verified'])
 def test_bad_mixing(self):
  a=deepcopy(self.b);a['cases'][0]['steps'][0]['theta']='1/2'
  with self.assertRaises(ValueError):balance(a)
 def test_bad_inverse(self):
  a=deepcopy(self.b);a['cases'][0]['steps'][0]['inverse'][0]='999'
  with self.assertRaises(ValueError):balance(a)
 def test_bad_partition(self):
  a=deepcopy(self.c);a['cases'][0]['categories'][0].append(0)
  with self.assertRaises(ValueError):compress(a)
 def test_bad_form(self):
  a=deepcopy(self.c);a['cases'][0]['Q'][0][0]='999'
  with self.assertRaises(ValueError):compress(a)
 def test_missing_multiplicity(self):
  a=deepcopy(self.c);a['cases'][-1]['f'][0]='999'
  with self.assertRaises(ValueError):compress(a)
 def test_fake_energy(self):
  a=deepcopy(self.c);a['cases'][0]['energy']='999'
  with self.assertRaises(ValueError):compress(a)
 def test_changed_orbit(self):
  a=deepcopy(self.c);a['cases'][0]['orbits'][0][1]='999'
  with self.assertRaises(ValueError):compress(a)
 def test_fake_source(self):
  a=deepcopy(self.c);a['cases'][0]['source_energy']='999'
  with self.assertRaises(ValueError):compress(a)
