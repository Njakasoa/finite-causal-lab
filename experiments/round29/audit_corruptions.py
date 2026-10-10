"""Negative checks of ranks, stationarity, and support-elimination traces."""
from pathlib import Path
from copy import deepcopy
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round29.verify_support import verify

def run():
 source=json.loads((ROOT/'experiments/round29/support_certificate.json').read_text());passed=[]
 def test(name,edit):
  d=deepcopy(source);edit(d)
  try:verify(d)
  except(AssertionError,ValueError,KeyError,IndexError,ZeroDivisionError):passed.append(name)
  else:raise AssertionError('invalid certificate accepted: '+name)
 test('wrong_potential',lambda d:d['cases'][0]['potential'].__setitem__(0,'0'))
 test('wrong_energy',lambda d:d['cases'][0].update(energy='1'))
 test('understated_rank',lambda d:d['cases'][0].update(rank=16))
 test('wrong_potential_dimension',lambda d:d['cases'][0].update(potential_dimension=4))
 test('wrong_optimal_face_rank',lambda d:d['cases'][2].update(optimal_face_rank=99))
 test('wrong_margin_rank',lambda d:d['cases'][0]['margin_ranks'].__setitem__(0,5))
 test('unjustified_global_optimality',lambda d:d['cases'][0].update(kind='scalar_optimal'))
 test('uncompressed_endpoint',lambda d:d['cases'][0].update(final_weights=d['cases'][0]['source_weights'][:]))
 test('negative_mass',lambda d:d['cases'][0]['source_weights'].__setitem__(0,'-1'))
 test('missing_orbit',lambda d:d['cases'][0]['orbits'].pop())
 test('wrong_null_direction',lambda d:d['cases'][0]['steps'][0]['direction'][0].__setitem__(1,'999'))
 test('wrong_step_size',lambda d:d['cases'][0]['steps'][0].update(theta='0'))
 test('missing_elimination_step',lambda d:d['cases'][0]['steps'].pop())
 return dict(status='PASS',rejected=len(passed),mutations=passed)
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
