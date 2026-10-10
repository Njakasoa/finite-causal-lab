"""Exact recovery on the two linear walls suggested by the sole discovery.

The wall guess is not a certificate. Acceptance requires complete transport
dual feasibility and the exact energy stationarity equations.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round29_canonical.explore import build
from experiments.round21_escape.search import instance, matrix, LinearProgram, rref
from experiments.round19.analyze_obstruction import solve
from experiments.round29_canonical.build import solve_certificate, finish


def recover(equal_high=False):
    parameters = (22, 3, 8, 29)
    initial = build(*parameters)
    doc = instance(*parameters, sorted(initial['groups'], key=lambda g: -g[0]))
    # CM coordinates: y=0 and x=u, with the observed strict order x>z>w.
    hint = list(map(F, [0, F(387, 1000), 0, F(382, 1000),
                        0, F(387, 1000), 0, F(381, 1000)]))
    cost = [doc['T']*sum(F(c)*h*h for c,h in zip(o['counts'], hint))
            -sum(F(c)*h for c,h in zip(o['counts'], hint))**2
            for o in doc['orbits']]
    lp = LinearProgram(doc['A'], doc['b'])
    reference, _, _ = lp.maximize(cost)
    walls = [list(map(F, [-1, 1, 0, 0, 1, -1, 0, 0])),
             list(map(F, [-1, 0, 1, 0, 1, 0, -1, 0]))]
    if equal_high:
        walls.append(list(map(F, [0, 0, -1, 1, 0, 0, 1, -1])))
        hint[7] = hint[3]
        cost = [doc['T']*sum(F(c)*x*x for c,x in zip(o['counts'], hint))
                -sum(F(c)*x for c,x in zip(o['counts'], hint))**2
                for o in doc['orbits']]
        reference, _, _ = lp.maximize(cost)
    constraints, _, _ = rref(doc['gauges']+walls,
                            [F(0)]*(len(doc['gauges'])+len(walls)))
    M = matrix(doc, reference)
    n = len(doc['K']); p = len(constraints)
    KKT = [row+[c[i] for c in constraints] for i,row in enumerate(M)]
    KKT += [row+[F(0)]*p for row in constraints]
    rhs = [F(k)*d for k,d in zip(doc['K'], doc['delta'])]+[F(0)]*p
    h = solve(KKT, rhs)[:n]
    try:
        certificate = finish(solve_certificate(doc, h))
    except (ValueError, AssertionError, ArithmeticError) as exc:
        E = sum(k*d*x for k,d,x in zip(doc['K'], doc['delta'], h))
        cost = [doc['T']*sum(F(c)*x*x for c,x in zip(o['counts'], h))
                -sum(F(c)*x for c,x in zip(o['counts'], h))**2
                for o in doc['orbits']]
        _, maximum, _ = lp.maximize(cost)
        return dict(status='recovery_failed', error=repr(exc), instance=doc,
                    potential=h, energy=E, linear_maximum=maximum,
                    recovery_walls=walls, recovery_reference=reference)
    certificate['recovery_walls'] = walls
    certificate['recovery_reference'] = reference
    return certificate


if __name__ == '__main__':
    signal.alarm(460)
    start = time.monotonic()
    try:
        result = recover('--equal-high' in sys.argv[2:])
    except (ValueError, AssertionError, ArithmeticError) as exc:
        result = dict(status='recovery_failed', error=repr(exc))
    target = Path(sys.argv[1])
    target.write_text(json.dumps(result, default=str, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(seconds=time.monotonic()-start,
                          status=result.get('status', 'certified'),
                          energy=str(result.get('energy')),
                          low=list(map(str, result.get('low_contrasts', []))),
                          high=list(map(str, result.get('high_contrasts', []))),
                          error=result.get('error')), sort_keys=True))
