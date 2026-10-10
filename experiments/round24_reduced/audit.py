"""Check rejection of altered algebraic, primal, dual, CP and rank data."""
from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
import argparse,json,signal,sys
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE))
from verify import verify,verify_rational

def main():
 p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();doc=json.loads((HERE/'certificate.json').read_text());rational=json.loads((HERE/'rational_bounds.json').read_text());cases=[]
 corruptions=[('primal_margin',lambda d:d['weights'][0].__setitem__(0,'1')),('dual_coefficient',lambda d:d['dual'][0].__setitem__(0,str(F(d['dual'][0][0])-100))),('energy_value',lambda d:d['energy'].__setitem__(0,str(F(d['energy'][0])+1))),('cp_seed_mass',lambda d:d['cp_seeds'][0]['integer_weights'].__setitem__(0,d['cp_seeds'][0]['integer_weights'][0]+1)),('rank_residue',lambda d:d['uniqueness'].__setitem__('root',9)),('polynomial',lambda d:d['energy_polynomial'].__setitem__(0,d['energy_polynomial'][0]+1))]
 for name,alter in corruptions:
  bad=deepcopy(doc);alter(bad)
  try:verify(bad)
  except (AssertionError,ValueError,ZeroDivisionError) as exc:cases.append(dict(name=name,status='rejected',exception=type(exc).__name__))
  else:raise AssertionError('accepted altered data: '+name)
 bad=deepcopy(rational);bad['bounds'][0]=str(F(bad['bounds'][0])+1)
 try:verify_rational(bad)
 except (AssertionError,ValueError,ZeroDivisionError) as exc:cases.append(dict(name='rational_lower_bound',status='rejected',exception=type(exc).__name__))
 else:raise AssertionError('accepted altered rational bound')
 out=dict(schema='finite-causal-lab/reduced-profile-corruption-audit/v1',status='PASS',rejected=len(cases),cases=cases)
 a.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':signal.alarm(480);main()
