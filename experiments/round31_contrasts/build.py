"""Deterministic generator of the sole new global contrast certificate."""
from pathlib import Path
from fractions import Fraction as F
import json
import signal
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round31_contrasts.recover import recover


def build():
    case = recover(equal_high=True)
    assert 'status' not in case, case.get('error')
    doc = case['instance']
    result = dict(schema='finite-causal-lab/global-contrast-order/v1',
        scope='One PB canonical global optimum; no universal inter-group order claimed.',
        parameters=[doc[k] for k in ('m', 'T', 'r', 'q')],
        fractions=case['fractions'],
        groups=[dict(modes=g[0], populations=[c[0] for c in g[2]])
                for g in doc['groups']],
        potential=case['potential'],
        weights=[dict(layer=o['layer'], counts=o['counts'], mass=w)
                 for o,w in zip(doc['orbits'], case['weights']) if w],
        upper_duals={'1':case['dual'][:8], '2':case['dual'][8:]},
        energy=case['energy'], c=case['c'], coefficient=case['coefficient'],
        contrasts=dict(x=case['low_contrasts'][0], u=case['low_contrasts'][1],
                       z=case['high_contrasts'][0], w=case['high_contrasts'][1]),
        seed_q=case['seed_q'], degree_period=case['degree_period'],
        connected_tree=case['connected_tree'])
    return result


def no_float(value):
    if isinstance(value, float):
        raise ValueError('floating value in exact certificate')
    if isinstance(value, dict):
        for v in value.values(): no_float(v)
    elif isinstance(value, (list, tuple)):
        for v in value: no_float(v)


if __name__ == '__main__':
    signal.alarm(460)
    result = build(); no_float(result)
    Path(sys.argv[1]).write_text(json.dumps(result, default=str, indent=2,
                                         sort_keys=True)+'\n')
