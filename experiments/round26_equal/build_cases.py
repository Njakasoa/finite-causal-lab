"""Bounded exact scalar-equality feasibility checks for two selected classes.

No kernel scan, no floating-point proof, one process, 470-second alarm.
The phase-I implementation is an existing read-only dependency; the checker
reconstructs all constraints without importing it or this generator.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import argparse, hashlib, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round19.explore_attainment import phase_one
from experiments.round21_escape.build_profiles import (
    coefficients, construct_profile, threshold,
)


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for first in range(n + 1):
        for rest in compositions(n - first, k - 1):
            yield (first,) + rest


def make_groups(m, r, f, high_counts):
    low = m - r
    total_marked = int(m * f)
    groups = []
    for high_marked, multiplicity in sorted(Counter(high_counts).items()):
        low_marked = total_marked - high_marked
        assert 0 <= high_marked <= r and 0 <= low_marked <= low
        categories = [
            (low - low_marked, -f, 0, 0),
            (low_marked, 1 - f, 0, 1),
            (r - high_marked, -f, 1, 0),
            (high_marked, 1 - f, 1, 1),
        ]
        groups.append((multiplicity, high_marked, [c for c in categories if c[0]]))
    return groups


def build_case(name, m, T, r, residue, f, high_counts, purpose):
    low, k, h, u, v, period = coefficients(m, T, r)
    assert h > 0 and 0 < f < 1 and (T * f).denominator == 1
    assert (m * f).denominator == 1
    assert sum(high_counts) == T * r * f
    assert all((u[i] * residue + v[i]) % 1 == f for i in range(m))
    groups = make_groups(m, r, f, high_counts)
    flat = [cat for _, _, cats in groups for cat in cats]
    size = [n * cat[0] for n, _, cats in groups for cat in cats]
    orbits = []
    for count_rows in product(*(list(compositions(n, len(cats))) for n, _, cats in groups)):
        counts = sum(count_rows, ())
        layer = sum(count * cat[2] for count, cat in zip(counts, flat))
        marked = sum(count * cat[3] for count, cat in zip(counts, flat))
        if layer not in (k, k + 1) or marked != T * f:
            continue
        cardinality = 1
        for row, (n, _, cats) in zip(count_rows, groups):
            remaining = n
            for count, cat in zip(row, cats):
                cardinality *= comb(remaining, count) * cat[0] ** count
                remaining -= count
        orbits.append(dict(layer=layer, marked=marked, counts=counts,
                           cardinality=cardinality))
    A, b = [], []
    for layer in (k, k + 1):
        for index, cat in enumerate(flat):
            degree = u[-1] if cat[2] else u[0]
            if layer != k:
                degree = 1 - degree
            A.append([F(o['counts'][index]) if o['layer'] == layer else F(0)
                      for o in orbits])
            b.append(size[index] * degree)
    solution = phase_one(A, b)
    delta = []
    for n, _, cats in groups:
        row = [cat[1] for cat in cats for _ in range(cat[0])]
        delta.extend([row[:] for _ in range(n)])
    N0 = m * T * f * (1 - f)
    p = F(r, m)
    beta = F(h, m)
    c = T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta))
    result = dict(name=name, purpose=purpose, m=m, T=T, r=r, l=low,
                  k=k, h=h, residue=residue, period=period, f=f,
                  high_counts=high_counts, groups=groups, orbits=orbits,
                  A=A, b=b, solution=solution, N0=N0, E=N0/T,
                  c=c, C=c*c*f*(1-f)/2)
    if solution['feasible']:
        Q = threshold(m, T, r, delta)
        q = residue + period * max(0, -((residue-Q)//period))
        result.update(delta=delta, threshold=Q,
                      realizations=[construct_profile(m, T, r, qq, delta)
                                    for qq in (q, q + period)])
    return result


def main(output):
    start = time.monotonic()
    cases = [
        ('m9_balanced', 9, 3, 4, 4, F(2, 3), (2, 3, 3), 'H-SE selected balanced profile'),
        ('m8_balanced', 8, 4, 3, 9, F(1, 2), (1, 1, 2, 2), 'H-SE selected balanced profile'),
        ('m9_extreme', 9, 3, 4, 4, F(2, 3), (1, 3, 4), 'Test the stronger claim that every minimal profile attains equality'),
        ('m9_other', 9, 3, 4, 4, F(2, 3), (2, 2, 4), 'Complete the three minimal count profiles in the first class'),
        ('m10_forced', 10, 15, 1, 8, F(4, 5), (0,)*3+(1,)*12,
         'Third structural class: one high state forces its marking by mode'),
    ]
    rows = []
    for args in cases:
        row = build_case(*args)
        rows.append(row)
        print(json.dumps(dict(name=row['name'], feasible=row['solution']['feasible'],
                              orbits=len(row['orbits']), pivots=row['solution']['pivots'],
                              elapsed_seconds=time.monotonic()-start)), flush=True)
    sources = ['experiments/round19/explore_attainment.py',
               'experiments/round21_escape/build_profiles.py',
               'proofs/scalar_equality_product.md', 'proofs/uniform_profile_radius.md',
               'proofs/integer_gap_limit.md', 'proofs/variance_escape.md']
    data = dict(kind='equal_fraction_selected_cases_v1', cases=rows,
                first_class_minimal_profiles=[(1,3,4),(2,2,4),(2,3,3)],
                source_sha256={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in sources})
    output.write_text(json.dumps(data, default=str, indent=2, sort_keys=True)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    arguments = parser.parse_args()
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('470seconds')))
    signal.alarm(470)
    main(arguments.output)
