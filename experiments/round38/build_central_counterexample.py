"""Deterministically recover the central-boundary counterexample to mode equality."""
from pathlib import Path
import sys,json,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round38.recover_m15 import recover
from experiments.round31_contrasts.build import no_float

def build(parameters=(15,3,7,21)):
 result=recover(('y','z_w'),parameters);assert result['status']=='certified_saddle'
 case=result['certificate'];doc=case['instance']
 result=dict(schema='finite-causal-lab/central-mode-counterexample/v1',scope='PB global central optimum; refutes common contrasts and x<=u, not dominant-type order or irrationality.',parameters=[doc[k]for k in ('m','T','r','q')],fractions=case['fractions'],groups=[dict(modes=g[0],populations=[c[0]for c in g[2]])for g in doc['groups']],potential=case['potential'],weights=[dict(layer=o['layer'],counts=o['counts'],mass=w)for o,w in zip(doc['orbits'],case['weights'])if w],upper_duals={'1':case['dual'][:8],'2':case['dual'][8:]},energy=case['energy'],c=case['c'],coefficient=case['coefficient'],contrasts=dict(x=case['low_contrasts'][0],u=case['low_contrasts'][1],z=case['high_contrasts'][0],w=case['high_contrasts'][1]),seed_q=case['seed_q'],degree_period=case['degree_period'],connected_tree=case['connected_tree'])
 no_float(result);return result
if __name__=='__main__':
 signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(tuple(map(int,sys.argv[2:])) if len(sys.argv)>2 else (15,3,7,21)),default=str,indent=2,sort_keys=True)+'\n')
