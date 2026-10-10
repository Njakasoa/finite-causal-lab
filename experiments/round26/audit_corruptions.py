"""Adversarial changes of exact certificates, checked without builders."""
from copy import deepcopy
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round26.verify_cube import verify as cube_check
from experiments.round26.verify_decompositions import verify as decomposition_check

def run():
 cube=json.loads((ROOT/'experiments/round26/cube_certificate.json').read_text())
 dec=json.loads((ROOT/'experiments/round26/decompositions.json').read_text())
 changes=[]
 def test(name,source,checker,edit):
  bad=deepcopy(source);edit(bad)
  try:checker(bad)
  except (AssertionError,ValueError,IndexError,KeyError):changes.append(name)
  else:raise AssertionError('invalid certificate accepted: '+name)
 test('missing_basis',cube,cube_check,lambda d:d['bases'].pop())
 test('wrong_determinant',cube,cube_check,lambda d:d['bases'][0].update(determinant=7))
 test('wrong_inverse',cube,cube_check,lambda d:d['parity_bases'][0]['inverse'][0].__setitem__(0,'19/2'))
 test('wrong_edge',cube,cube_check,lambda d:d['parity_bases'][0]['rays'][0]['slopes'].__setitem__(0,'3/2'))
 test('wrong_modular_integrality',cube,cube_check,lambda d:d['parity_bases'][0]['modular'][0].update(integral=False))
 test('missing_parity_counterexample',cube,cube_check,lambda d:d['counterexample']['weights'].__setitem__(0,'0'))
 test('wrong_class',dec,decomposition_check,lambda d:d['cases'][0]['parameters'].__setitem__(3,5))
 test('wrong_layer_mass',dec,decomposition_check,lambda d:d['cases'][0]['layers'][0]['target'].__setitem__(0,'99'))
 test('noninteger_table',dec,decomposition_check,lambda d:d['cases'][0]['layers'][0]['vertices'][0].__setitem__(0,'1/2'))
 test('wrong_convex_weight',dec,decomposition_check,lambda d:d['cases'][0]['layers'][0]['weights'].__setitem__(0,'99'))
 test('missing_active_layer',dec,decomposition_check,lambda d:d['cases'][0]['layers'].pop())
 test('wrong_parity_mass',dec,decomposition_check,lambda d:d['cases'][0]['layers'][0].update(odd_mass='0'))
 return dict(status='PASS',rejected=len(changes),mutations=changes)
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
