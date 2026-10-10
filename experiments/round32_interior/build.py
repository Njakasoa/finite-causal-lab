"""Exact full-transport certificate for the prescribed interior dilation."""
from pathlib import Path
from fractions import Fraction as F
import json
import signal
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round29_canonical.explore import build as canonical
from experiments.round21_escape.search import instance
from experiments.round29_canonical.build import solve_certificate, finish
from experiments.round32_interior.family import recession_weights


def build():
    parameters = (32, 3, 20, 19)
    initial = canonical(*parameters)
    doc = instance(*parameters, sorted(initial['groups'], key=lambda g: -g[0]))
    potential = [F(45,128)*d for d in doc['delta']]
    case = finish(solve_certificate(doc, potential))
    mu={1:2*F(1,9)+F(14,15),2:F(1,9)+2*F(14,15)}
    dual={j:[3*F(45,128)**2*d*d-F(45,128)**2*(3-2*mu[j])*(i%2)
             -F(45,128)**2*(mu[j]**2-2)/3 for i,d in enumerate(doc['delta'])]
          for j in (1,2)}
    derivative=recession_weights(doc['orbits'])
    population_derivative=[F(8,3),F(1,3),F(1,3),F(14,3)]*2
    size_derivative=[2*x for x in population_derivative[:4]]+population_derivative[4:]
    for row,i in zip(doc['A'],range(16)):
        slope=F(2,9) if i%4<2 else F(1,15)
        if i>=8: slope=1-slope
        assert sum(a*w for a,w in zip(row,derivative))==size_derivative[i%8]*slope
    for i,n in enumerate(size_derivative):
        moment=sum(w*o['counts'][i]*sum(c*x for c,x in zip(o['counts'],potential))
                   for o,w in zip(doc['orbits'],derivative))
        assert 3*n*potential[i]-moment==n*doc['delta'][i]
    result = dict(schema='finite-causal-lab/interior-corner-dilation/v1',
        scope='PB canonical global optimum for one prescribed class; full transport dual.',
        parameters=list(parameters), fractions=case['fractions'],
        groups=[dict(modes=g[0], populations=[c[0] for c in g[2]])
                for g in doc['groups']], potential=potential,
        weights=[dict(layer=o['layer'], counts=o['counts'], mass=w)
                 for o,w in zip(doc['orbits'],case['weights']) if w],
        upper_duals={str(j):dual[j] for j in (1,2)},
        energy=case['energy'], c=case['c'], coefficient=case['coefficient'],
        contrasts=dict(x=case['low_contrasts'][0],u=case['low_contrasts'][1],
                       z=case['high_contrasts'][0],w=case['high_contrasts'][1]),
        seed_q=case['seed_q'], degree_period=case['degree_period'],
        connected_tree=case['connected_tree'],
        direct_clone_energy=F(4084,1065),
        dilation_family=dict(scales='s=4+3n, n>=0',
            populations_derivative=population_derivative,
            weights_derivative=[dict(layer=o['layer'],counts=o['counts'],mass=w)
                for o,w in zip(doc['orbits'],derivative) if w],
            energy_derivative=F(41,64), coefficient=case['coefficient'],
            direct_clone_energy_derivative=F(1021,1065)))
    return result


def no_float(value):
    if isinstance(value,float):
        raise ValueError('float in exact certificate')
    if isinstance(value,dict):
        for item in value.values(): no_float(item)
    elif isinstance(value,(tuple,list)):
        for item in value: no_float(item)


if __name__ == '__main__':
    signal.alarm(460)
    result=build(); no_float(result)
    Path(sys.argv[1]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(energy=str(result['energy']),coefficient=str(result['coefficient']),
                         positive_orbits=len(result['weights']),
                         contrasts={k:str(v) for k,v in result['contrasts'].items()}),sort_keys=True))
