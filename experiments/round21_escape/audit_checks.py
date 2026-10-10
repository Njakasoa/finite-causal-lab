"""Meaningful certificate corruptions, including a margin-preserving switch."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.verify_profiles import verify_object
from experiments.round21_escape.verify_bounds import verify


def check_rejected(name,original,change,checker):
    data=deepcopy(original);change(data)
    try:checker(data)
    except (AssertionError,ValueError,KeyError,IndexError,TypeError):return name
    raise AssertionError('mutation accepted: '+name)


def switch_margin(data):
    record=next(r for r in data['profiles'] if r.get('name')=='VP_nonminimal')
    case=record['realizations'][0];A={tuple(e):v for e,v in case['cells']}
    row=next(i for i in (0,1) for a,b in ((0,1),(1,0)) if A.get((i,a),0)>0 and A.get((2,b),0)>0)
    a,b=next((a,b) for a,b in ((0,1),(1,0)) if A.get((row,a),0)>0 and A.get((2,b),0)>0)
    before=[[sum(v for e,v in A.items() if e[t]==i) for i in range(3)] for t in range(2)]
    A[(row,a)]-=1;A[(2,b)]-=1;A[(row,b)]=A.get((row,b),0)+1;A[(2,a)]=A.get((2,a),0)+1
    after=[[sum(v for e,v in A.items() if e[t]==i) for i in range(3)] for t in range(2)]
    assert before==after
    assert all(not v or sum(i>=2 for i in e)<=1 for e,v in A.items())
    case['cells']=[[list(e),v] for e,v in sorted(A.items()) if v]


def main():
    start=time.monotonic();folder=ROOT/'experiments/round21_escape';profiles=json.loads((folder/'profile_feasibility.json').read_text())
    bounds=json.loads((folder/'exact_bounds.json').read_text());verify_object(profiles);verify(bounds['records'][0])
    mutations=[
      ('profile_lower_target',lambda d:d['profiles'][0]['realizations'][0]['lower_degrees'][0].__setitem__(0,d['profiles'][0]['realizations'][0]['lower_degrees'][0][0]+1)),
      ('profile_cell_mass',lambda d:d['profiles'][0]['realizations'][0]['cells'][0].__setitem__(1,d['profiles'][0]['realizations'][0]['cells'][0][1]+1)),
      ('profile_period',lambda d:d['period_examples'][0].__setitem__('P_deg',1)),
      ('constant_layer_obstruction_erased',lambda d:d['rejections'][0].__setitem__('eventual_reasons',[])),
      ('margin_preserving_switch',switch_margin),
    ]
    rejected=[check_rejected(n,profiles,c,verify_object) for n,c in mutations]
    original=bounds['records'][0]
    rejected.append(check_rejected('inverse_vector_changed',original,lambda d:d['h'].__setitem__(0,str(F(d['h'][0])+1)),verify))
    rejected.append(check_rejected('energy_changed',original,lambda d:d.__setitem__('energy_upper',str(F(d['energy_upper'])+1)),verify))
    rejected.append(check_rejected('dual_global_changed',original,lambda d:d['global_dual'].__setitem__(0,str(F(d['global_dual'][0])-1)),verify))
    print(json.dumps(dict(verified=True,positive_controls=2,rejected=len(rejected),mutations=rejected,seconds=time.monotonic()-start),sort_keys=True))

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590);main()
