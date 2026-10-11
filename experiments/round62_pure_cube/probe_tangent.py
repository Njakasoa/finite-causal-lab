"""Bounded exact discovery from the archived pool; not a universal proof."""
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import signal
import time

from experiments.round52_cube.model import matrix, parameters

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def clean(p):
    return {key: value for key, value in p.items() if value}


def add(*terms):
    result = {}
    for term in terms:
        for key, value in term.items():
            result[key] = result.get(key, F(0)) + value
    return clean(result)


def scale(p, factor):
    return clean({key: factor * value for key, value in p.items()})


def mul(p, q):
    result = {}
    for (a, b), value in p.items():
        for (c, d), other in q.items():
            key = (a + c, b + d)
            result[key] = result.get(key, F(0)) + value * other
    return clean(result)


def power(p, n):
    result = {(0, 0): F(1)}
    for _ in range(n):
        result = mul(result, p)
    return result


def derivative(p, index):
    result = {}
    for key, value in p.items():
        if key[index]:
            new = list(key)
            new[index] -= 1
            result[tuple(new)] = value * key[index]
    return result


def bernstein(p):
    if not p:
        return 'zero', [F(0)]
    n, m = (max(key[i] for key in p) for i in range(2))
    values = [sum((value * F(comb(i, a), comb(n, a)) * F(comb(j, b), comb(m, b))
                   for (a, b), value in p.items() if a <= i and b <= j), F(0))
              for i in range(n + 1) for j in range(m + 1)]
    sign = 'positive' if min(values) >= 0 else ('negative' if max(values) <= 0 else 'mixed')
    return sign, values


def substitute(p, first, second):
    return add(*(scale(mul(power(first, a), power(second, b)), value)
                 for (a, b), value in p.items()))


def examine(key, index):
    l, r, al, rh, s = key
    alpha, rho, als, rhs = F(al, l), F(rh, r), F(al - s, l), F(rh + s, r)
    if (rho < F(1, 2) if index < 100 else rho > F(1, 2)):
        return None
    lower = max(0, 2 - 2 * rho - 2 * als,
                4 * alpha - 1 + rhs if index < 100 else 4 * alpha - 2)
    upper = min(2 - 2 * als, 2 - 2 * rho,
                4 * alpha if index < 100 else 4 * alpha - 2 + rhs)
    if lower >= upper:
        return None
    pars = parameters(*key)
    M, linear, cells = matrix(pars, index)
    one, a, b = {(0, 0): F(1)}, {(1, 0): F(1)}, {(0, 1): F(1)}
    v = [one, add(scale(one, 0 if index < 100 else 2), scale(mul(a, b), -1)), a, b, one]
    A = add(*(scale(mul(v[i], v[j]), M[i][j]) for i in range(5) for j in range(5)))
    B = add(*(scale(v[i], linear[i]) for i in range(5)))
    gradients = [add(scale(mul(derivative(B, i), A), 2),
                     scale(mul(B, derivative(A, i)), -1)) for i in (0, 1)]
    tests = {
        'Ga': gradients[0], 'Gb': gradients[1],
        'Ga_plus_Gb': add(*gradients),
        'Ga_minus_Gb': add(gradients[0], scale(gradients[1], -1)),
        'aGa_plus_bGb': add(mul(a, gradients[0]), mul(b, gradients[1])),
        'inward': add(mul(add(one, scale(a, -1)), gradients[0]),
                      mul(add(one, scale(b, -1)), gradients[1])),
        'aGa_minus_bGb': add(mul(a, gradients[0]), scale(mul(b, gradients[1]), -1)),
        'bGa_minus_aGb': add(mul(b, gradients[0]), scale(mul(a, gradients[1]), -1)),
        'Ga_minus_aGb': add(gradients[0], scale(mul(a, gradients[1]), -1)),
        'Ga_minus_bGb': add(gradients[0], scale(mul(b, gradients[1]), -1)),
        'opposite_inward': add(mul(add(one, scale(a, -1)), gradients[0]),
                               scale(mul(add(one, scale(b, -1)), gradients[1]), -1)),
        'population_ratio': add(gradients[0], scale(gradients[1], -(1 - rho) / als)),
    }
    k = F(2 * l - r, 3 * l)
    low = add(scale(one, 1 - k), scale(a, -k))
    # ST strengthening together with X<=1/2 gives b>=1-k(1+a).
    restricted_b = add(low, mul(add(one, scale(low, -1)), b))
    results = {}
    for label, polynomial in tests.items():
        for domain, other in [('square', polynomial), ('ST', substitute(polynomial, a, restricted_b))]:
            sign, values = bernstein(other)
            results[label + '_' + domain] = {
                'sign': sign, 'minimum_coefficient': str(min(values)),
                'maximum_coefficient': str(max(values)), 'coefficients': len(values),
            }
    return {'parameters': list(key), 'index': index,
            'hard_q00_interval': [str(lower), str(upper)], 'tests': results}


def main():
    signal.alarm(540)
    start = time.perf_counter()
    data = json.loads((ROOT / 'experiments/round62_search/projected.json').read_text())
    rows = []
    for archived in data['records']:
        row = examine(tuple(archived['parameters']), archived['index'])
        if row is not None:
            rows.append(row)
    aggregate = Counter((name, result['sign']) for row in rows for name, result in row['tests'].items())
    out = {'status': 'BOUNDED_EXACT_SIGN_DISCOVERY_ONLY', 'cards': len(rows),
           'universal_proof': False, 'rows': rows,
           'sign_summary': [{'test': name, 'sign': sign, 'cards': count}
                            for (name, sign), count in sorted(aggregate.items())],
           'elapsed_seconds': time.perf_counter() - start}
    (HERE / 'tangent_discovery.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({k: v for k, v in out.items() if k != 'rows'}))


if __name__ == '__main__':
    main()
