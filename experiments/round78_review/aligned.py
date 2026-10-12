"""Independent eight-category reconstruction of the D6/113 bridge.

No constructor code is imported. The historical D6 rational mass formulas
are inputs; Gram energies, Cramer polynomials, all costs and label lifts
are reconstructed here.
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from math import gcd as integer_gcd, lcm
from pathlib import Path
import signal
import time

from .exact import (add, counts, determinant, divide, dot, encode, evaluate,
                    gcd, gram, interpolate, interval, mul, nodes, populations,
                    projection, rank, root_count, scale, solve, trim)

ROOT = Path(__file__).resolve().parents[2]
PROFILE = (6, 10, 3, 1, 1)
HARD = (('cube', (1, 0, 0)), ('cube', (0, 1, 0)), ('cube', (0, 0, 1)),
        ('cube', (0, 1, 1)), ('line', (1, 0)), ('line', (0, 1)), ('line', (1, 1)))
SOFT = (('cube', (0, 0, 0)), ('cube', (0, 0, 1)), ('cube', (0, 1, 0)),
        ('cube', (1, 0, 0)), ('line', (0, 0)), ('line', (0, 1)), ('line', (1, 0)))
HM = ((F(17, 15), 1, 0), (F(1, 5), -1, 0), (F(2, 3), -1, 0),
      (0, 1, 0), (F(4, 5), 0, 0), (F(2, 15), 1, 0), (F(1, 15), -1, 0))
SM = ((F(1, 5), 0, 1), (F(2, 5), 0, 0), (1, 0, 0),
      (F(2, 5), 0, -1), (F(2, 3), 0, -1), (F(1, 3), 0, 0), (0, 0, 1))


def primitive(poly):
    den = lcm(*(x.denominator for x in poly))
    integers = [int(x*den) for x in poly]
    divisor = integer_gcd(*integers)
    if integers[-1] < 0:
        divisor = -divisor
    return tuple(x//divisor for x in integers)


def irreducible(poly):
    prime = 53
    f = [int(x) % prime for x in primitive(poly)]
    def clean(a):
        a = [x % prime for x in a]
        while len(a) > 1 and a[-1] == 0:
            a.pop()
        return a
    def remainder(a, b):
        a, b = clean(a), clean(b)
        while any(a) and len(a) >= len(b):
            shift = len(a)-len(b)
            c = a[-1]*pow(b[-1], -1, prime) % prime
            for j, x in enumerate(b):
                a[j+shift] -= c*x
            a = clean(a)
        return a
    def multiply(a, b):
        c = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] += x*y
        return remainder(c, f)
    def power(exponent):
        base, result = [0, 1], [1]
        while exponent:
            if exponent % 2:
                result = multiply(result, base)
            base = multiply(base, base)
            exponent //= 2
        return result
    for exponent in (2, 3, 6):
        a = power(prime**exponent)
        a += [0]*max(0, 2-len(a))
        a[1] -= 1
        a = clean(a)
        if exponent == 6:
            assert a == [0]
        else:
            b = f
            while any(a):
                b, a = a, remainder(b, a)
            assert len(b) == 1
    return prime


class Element:
    modulus = None
    def __init__(self, value=0):
        if isinstance(value, Element):
            self.coefficients = value.coefficients
        else:
            polynomial = value if isinstance(value, (list, tuple)) else [value]
            self.coefficients = divide(trim(polynomial), self.modulus)[1]
    def __add__(self, value):
        return Element(add(self.coefficients, Element(value).coefficients))
    __radd__ = __add__
    def __neg__(self):
        return Element(scale(self.coefficients, -1))
    def __sub__(self, value):
        return self+-Element(value)
    def __rsub__(self, value):
        return Element(value)+-self
    def __mul__(self, value):
        return Element(mul(self.coefficients, Element(value).coefficients))
    __rmul__ = __mul__
    def __truediv__(self, value):
        a, b = self.modulus, Element(value).coefficients
        assert any(b)
        u, v = (F(0),), (F(1),)
        while any(b):
            q, r = divide(a, b)
            a, b = b, r
            u, v = v, add(u, scale(mul(q, v), -1))
        assert len(a) == 1
        return self*Element(scale(u, 1/a[0]))
    def __eq__(self, value):
        return self.coefficients == Element(value).coefficients
    def __bool__(self):
        return any(self.coefficients)
    def encoded(self):
        return list(map(str, self.coefficients))


def check(certificate):
    prof, weights, charges = projection(PROFILE)
    all_rows = [(layer, cell, tuple(F(value)*factor for value in mass))
                for layer, cells, forms, factor in ((1, HARD, HM, F(2, 3)),
                                                    (2, SOFT, SM, F(14, 3)))
                for cell, mass in zip(cells, forms)]
    matrices = []
    for coefficient in range(3):
        matrix, rhs = gram(PROFILE, [(layer, cell, form[coefficient]) for layer, cell, form in all_rows])
        matrices.append(matrix)
    keep = (0, 2, 3, 4)
    assert all(matrices[2][i][j] == 0 for i, j in product(keep, repeat=2))
    m = [[matrices[0][i][j] for j in keep] for i in keep]
    d = [[matrices[1][i][j] for j in keep] for i in keep]
    b = [rhs[i] for i in keep]
    assert b == [F(10, 3), F(26, 15), F(10, 9), F(26, 15)]
    assert d == [[0, 0, 0, F(2, 3)], [0, 0, F(-2, 3), 0],
                 [0, F(-2, 3), 0, 0], [F(2, 3), 0, 0, 0]]
    minors = [determinant([row[:j] for row in m[:j]]) for j in range(1, 5)]
    assert minors == list(map(F, certificate['metric_sylvester_minors']))
    assert min(minors) > 0
    target = solve(m, b)
    assert list(map(str, target)) == certificate['rational_ED_target']
    determinants, numerators = [], [[] for _ in range(4)]
    for t in range(5):
        matrix = [[x+t*y for x, y in zip(row, direction)] for row, direction in zip(m, d)]
        determinants.append(determinant(matrix))
        for j in range(4):
            changed = [[b[i] if k == j else matrix[i][k] for k in range(4)] for i in range(4)]
            numerators[j].append(determinant(changed))
    det = interpolate(determinants)
    nums = [interpolate(row) for row in numerators]
    circuit = add(mul(nums[1], nums[2]), scale(mul(nums[0], nums[3]), -1))
    f, remainder = divide(circuit, gcd(circuit, det))
    assert not any(remainder)
    assert primitive(f) == tuple(certificate['polynomial'])
    assert len(f) == 7
    prime = irreducible(f)
    lo, hi = map(F, certificate['isolating_interval'])
    assert root_count(f, lo, hi) == 1
    Element.modulus = trim(certificate['polynomial'])
    def positive(value):
        bounds = interval(Element(value).coefficients, lo, hi)
        assert bounds[0] > 0
        return bounds
    v4 = [Element(num)/Element(det) for num in nums]
    v = (v4[0], Element(0), v4[1], v4[2], v4[3])
    theta = Element((0, 1))
    tau = (Element(rhs[1])-sum(Element((matrices[0][1][j], matrices[1][1][j]))*v[j]
                             for j in range(5)))/sum(matrices[2][1][j]*v[j] for j in range(5))
    assert [x.encoded() for x in v] == certificate['contrasts']
    assert tau.encoded() == certificate['tau']
    phys = [sum(row[j]*v[j] for j in range(5)) for row in prof]
    assert [x.encoded() for x in phys] == certificate['physical_potential']
    actual = []
    margins = [[Element(0) for _ in range(8)] for _ in range(2)]
    stationarity = [Element(0) for _ in range(8)]
    for layer, cell, form in all_rows:
        mass = form[0]+form[1]*theta+form[2]*tau
        positive(mass)
        incidence = counts(layer, cell)
        total = sum(count*value for count, value in zip(incidence, phys))
        for i, count in enumerate(incidence):
            margins[layer-1][i] += count*mass
            stationarity[i] += count*mass*(3*phys[i]-total)
        actual.append((layer, cell, mass))
    for j in range(2):
        for i in range(8):
            u1 = F(2, 9) if i % 4 < 2 else F(1, 15)
            assert margins[j][i] == weights[i]*(u1 if j == 0 else 1-u1)
    assert all(x == w*y for x, w, y in zip(stationarity, weights, charges))
    assert all(mass.encoded() == row['mass'] for (_, _, mass), row in zip(actual, certificate['masses']))
    costs = []
    for layer in (1, 2):
        prices = [Element(row) for row in certificate['dual_prices'][str(layer)]]
        from .exact import CELLS
        for cell in CELLS:
            incidence = counts(layer, cell)
            total = sum(count*value for count, value in zip(incidence, phys))
            slack = total*total-sum(count*value for count, value in zip(incidence, prices))
            declared = cell in (HARD if layer == 1 else SOFT)
            if declared:
                assert not slack
            else:
                positive(slack)
            costs.append(dict(layer=layer, cell=cell, declared=declared, slack=slack.encoded()))
    energy = sum(Element(value)*coordinate for value, coordinate in zip(rhs, v))
    assert energy.encoded() == certificate['energy']
    powers = [Element(1)]
    for _ in range(5):
        powers.append(powers[-1]*energy)
    assert rank([list(x.coefficients)+[F(0)]*(6-len(x.coefficients)) for x in powers]) == 6
    for j in range(1, 5):
        values = []
        for t in range(j+1):
            values.append(determinant([[m[i][k]+t*d[i][k] for k in range(j)] for i in range(j)]))
        positive(Element(interpolate(values)))
    norm = dot(target, b)
    distance = Element(norm)-energy
    positive(distance)
    assert distance.encoded() == certificate['ED_squared_distance']
    # Uniform label lift, reconstructed as actual A1/A2/S tuples.
    n = populations(PROFILE)
    labels = [(mode, cat, k) for mode in range(3)
              for cat in (range(4) if mode < 2 else range(4, 8)) for k in range(n[cat])]
    adjacency = {label: set() for label in labels}
    edge_count = 0
    for layer, cell, mass in actual:
        cats = nodes(layer, cell)
        a1, a2 = cats[:2]
        orientations = [(a1, a2)] if a1 == a2 else [(a1, a2), (a2, a1)]
        cardinality = n[a1]*n[a2]*n[cats[2]]*len(orientations)
        assert cardinality > 0
        for first, second in orientations:
            for i, j, k in product(range(n[first]), range(n[second]), range(n[cats[2]])):
                edge = ((0, first, i), (1, second, j), (2, cats[2], k))
                edge_count += 1
                for x, y in combinations(edge, 2):
                    adjacency[x].add(y)
                    adjacency[y].add(x)
    visited, pending = set(), {labels[0]}
    while pending:
        label = pending.pop()
        visited.add(label)
        pending |= adjacency[label]-visited
    assert len(labels) == len(visited) == 48 and edge_count == 2136
    assert certificate['positive_labeled_cells'] == edge_count
    # Congruences are checked on a full derived period, not arbitrary Q cutoff.
    assert [(q) for q in range(45) if (4*q-28) % 18 == 0 and (2*q-14) % 30 == 0] == [7]
    source = json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports']
    assert source[113]['cells'] == encode(SOFT)
    return dict(status='PASS_INDEPENDENT_D6_113_RECONSTRUCTION', category_margins=16,
                complete_category_stationarity_equations=8, declared_equalities=14,
                strict_other_costs=14, positive_masses=14, physical_field_degree=6,
                irreducibility_prime=prime, energy_degree=6, ED_distance_degree=6,
                labeled_connected_vertices=48, positive_labeled_cells=edge_count,
                metric_sylvester_minors=minors, costs=costs,
                no_new_D6_optimality_claim=True, no_164_165_alignment_claim=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, default=ROOT/'experiments/round78_aligned/verification.json')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    result = check(json.loads(args.input.read_text()))
    result['source_sha256'] = {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                              for path in (Path(__file__).resolve(), Path(__file__).with_name('exact.py'), args.input,
                                           ROOT/'proofs/degree_six_integer_gap.md',
                                           ROOT/'experiments/round51/soft_orders.json')}
    result['elapsed_seconds'] = time.monotonic()-started
    output = args.output/'aligned_verification.json' if not args.output.suffix else args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(encode(result), indent=2, sort_keys=True)+'\n')
    print(json.dumps({k: result[k] for k in ('status', 'category_margins', 'energy_degree', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
