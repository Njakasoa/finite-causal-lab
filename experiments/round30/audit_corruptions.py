"""Reject altered primal, dual, gradient, and large-horizon certificates."""
from pathlib import Path
from copy import deepcopy
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round30.verify_oracle import verify

def run():
 source=json.loads((ROOT/'experiments/round30/oracle_certificate.json').read_text());passed=[]
 def test(name,edit):
  d=deepcopy(source);edit(d)
  try:verify(d)
  except(AssertionError,ValueError,KeyError,IndexError,ZeroDivisionError):passed.append(name)
  else:raise AssertionError('invalid certificate accepted: '+name)
 def point(d):return d['cases'][0]['evaluations'][0]
 test('wrong_orbit_count',lambda d:point(d)['layers'][0]['counts'][0].__setitem__(0,99))
 test('negative_transport',lambda d:point(d)['layers'][0]['weights'].__setitem__(0,'-1'))
 test('wrong_dual',lambda d:point(d)['layers'][0]['dual'].__setitem__(0,'999'))
 test('wrong_transport_value',lambda d:point(d)['layers'][0].update(value='999'))
 test('wrong_energy_value',lambda d:point(d).update(value='999'))
 test('wrong_supergradient',lambda d:point(d)['supergradient'].__setitem__(0,'999'))
 test('wrong_potential',lambda d:point(d)['potential'].__setitem__(0,'999'))
 test('missing_layer',lambda d:point(d)['layers'].pop())
 test('large_infeasible_minimizer',lambda d:d['large_pricing'][0]['minimizer'].__setitem__(0,99))
 test('large_wrong_tangent',lambda d:d['large_pricing'][0]['dual'].__setitem__(0,'0'))
 test('large_wrong_minimum',lambda d:d['large_pricing'][0].update(minimum='0'))
 test('large_wrong_projection',lambda d:d['large_pricing'][0].update(projection='0'))
 test('large_nonpositive_epsilon',lambda d:d['large_pricing'][0].update(epsilon='-1'))
 return dict(status='PASS',rejected=len(passed),mutations=passed)
if __name__=='__main__':signal.alarm(470);print(json.dumps(run(),indent=2,sort_keys=True))
