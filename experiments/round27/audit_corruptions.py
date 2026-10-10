"""Reject changes to rational primals, dual potentials and integer recovery."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round27.verify_extreme import verify as extreme
from experiments.round27.verify_exchangeable import verify as exchangeable

def run():
 e=json.loads((ROOT/'experiments/round27/extreme_certificate.json').read_text());p=json.loads((ROOT/'experiments/round27/exchangeable_certificate.json').read_text());passed=[]
 def test(name,source,checker,edit):
  bad=deepcopy(source);edit(bad)
  try:checker(bad)
  except(AssertionError,ValueError,IndexError,KeyError,ZeroDivisionError):passed.append(name)
  else:raise AssertionError('invalid certificate accepted: '+name)
 test('negative_extreme_mass',e,extreme,lambda d:d['cases'][0]['cells'][0].__setitem__(1,'-1'))
 test('wrong_extreme_charge',e,extreme,lambda d:d['cases'][0]['charges'].__setitem__(0,'1/2'))
 test('wrong_eigenvalue',e,extreme,lambda d:d['cases'][0].update(eigenvalue='7'))
 test('wrong_coefficient',e,extreme,lambda d:d['cases'][0].update(coefficient='1/7'))
 test('bad_integer_seed',e,extreme,lambda d:d['cases'][0]['seed']['cells'][0].__setitem__(1,0))
 test('missing_extreme_cell',e,extreme,lambda d:d['cases'][0]['cells'].pop())
 test('wrong_EP_potential',p,exchangeable,lambda d:d['cases'][0]['potential'].__setitem__(0,'0'))
 test('wrong_EP_energy',p,exchangeable,lambda d:d['cases'][0].update(energy='1'))
 test('negative_EP_probability',p,exchangeable,lambda d:d['cases'][0]['layers'][0]['weights'].__setitem__(0,'-1'))
 test('missing_grid_point',p,exchangeable,lambda d:d['cases'][0]['layers'][0]['points'].pop())
 test('wrong_CP_class',p,exchangeable,lambda d:d['cases'][0].update(cp_q=5))
 def change_feasible_law(d):
  rec=d['cases'][0];layer=rec['layers'][0];m,T,r=rec['parameters'];j=layer['layer'];nh,nl=rec['marked'];ph=F(nh,r);pl=F(nl,m-r)
  from math import comb
  for i,(a,b)in enumerate(layer['points']):
   product=comb(j,a)*ph**a*(1-ph)**(j-a)*comb(T-j,b)*pl**b*(1-pl)**(T-j-b)
   layer['weights'][i]=str((F(layer['weights'][i])+product)/2)
 test('feasible_but_nonoptimal_EP_law',p,exchangeable,change_feasible_law)
 return dict(status='PASS',rejected=len(passed),mutations=passed)
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
