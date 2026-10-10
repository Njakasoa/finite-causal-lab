"""Reject corrupted certificates across four independent verification routes."""
from copy import deepcopy
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round28.verify_global import verify as global_check
from experiments.round28.verify_replication import verify as replication
from experiments.round28.verify_population import verify as population
from experiments.round28.verify_orbits import verify as orbits

def run():
 passed=[]
 def test(name,kind,checker,edit):
  d=json.loads((ROOT/'experiments/round28'/f'{kind}_certificate.json').read_text());bad=deepcopy(d);edit(bad)
  try:checker(bad)
  except(AssertionError,ValueError,IndexError,KeyError,ZeroDivisionError):passed.append(name)
  else:raise AssertionError('invalid certificate accepted: '+name)
 test('wrong_global_coefficient','global',global_check,lambda d:d['cases'][0].update(coefficient='1/7'))
 test('wrong_global_potential','global',global_check,lambda d:d['cases'][0]['potential'].__setitem__(0,'0'))
 test('wrong_CP_class','global',global_check,lambda d:d['cases'][0].update(cp_q=1))
 test('bad_integer_seed','global',global_check,lambda d:d['cases'][0]['seed']['cells'][0].__setitem__(1,0))
 test('missing_source_cell','replication',replication,lambda d:d['cells'].pop())
 test('wrong_transfer_parameter','replication',replication,lambda d:d['steps'][0].update(theta='1/3'))
 test('wrong_replication_charge','replication',replication,lambda d:d['delta'][0].__setitem__(0,'0'))
 test('wrong_final_integer','replication',replication,lambda d:d['final_integers'][0].__setitem__(0,2))
 test('nonstochastic_population_mix','population',population,lambda d:d['mix'][0].update(weight='1/3'))
 test('invalid_mode_permutation','population',population,lambda d:d['mix'][0].update(permutation=[0,0,0]))
 test('fractional_population_not_cleared','population',population,lambda d:d.update(dilation=1))
 test('wrong_population_return_counts','population',population,lambda d:d.update(canonical_high_counts=[2,0,0]))
 test('missing_orbit','orbit',orbits,lambda d:d['cases'][0]['layers'][0]['orbits'].pop())
 test('duplicate_orbit','orbit',orbits,lambda d:d['cases'][0]['layers'][0]['orbits'].append(deepcopy(d['cases'][0]['layers'][0]['orbits'][0])))
 test('wrong_orbit_margin','orbit',orbits,lambda d:d['cases'][0]['layers'][0]['margins'].__setitem__(0,'999'))
 test('wrong_dimension_count','orbit',orbits,lambda d:d['cases'][0].update(total_variables=23))
 return dict(status='PASS',rejected=len(passed),mutations=passed)
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
