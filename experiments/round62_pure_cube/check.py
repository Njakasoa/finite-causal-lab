"""Independent exact review: generic moments, uniform79 and finite62 covers.

Only Python standard library and files in this owned folder are imported.
Historical/root executable modules are never imported. Archived rational
intervals are replayed after rebuilding all polynomials from category counts.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse
import hashlib
import json
import signal
import time

from .certificate79 import FAMILIES, certificate
from .universal_polynomial import Poly, moments, variable

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RAW = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 1, 1, 0, 0),
       (0, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))
INDICES = (78, 79, 218, 219)


def cells(layer, index):
    if layer == 1:
        cube = [(int(j == k == 0), j, k) for j, k in ((0, 0), (1, 0), (0, 1), (1, 1))]
        line = [(0, 0), (1, 0), (0, 1)] if index < 100 else [(2, 0), (1, 1), (2, 1)]
    else:
        cube = ([(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 0, 1), (1, 1, 0)]
                if index in (78, 218) else
                [(0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)])
        line = [(2, 0), (2, 1)] if index < 100 else [(0, 0), (0, 1)]
    return [('cube', ix) for ix in cube] + [('line', ix) for ix in line]


def counts(layer, kind, ix):
    if kind == 'cube':
        i, j, k = ix
        selected = (i, 2 + j, 4 + k) if layer == 1 else (j, 2 + i, 6 + k)
    else:
        n, mark = ix
        base = 0 if layer == 1 else 2
        selected = (base + 1,) * n + (base,) * (2 - n) + ((6 if layer == 1 else 4) + mark,)
    return tuple(selected.count(i) for i in range(8))


def affine_masses(layer, index):
    columns = [counts(layer, *cell) for cell in cells(layer, index)]
    if layer == 1:
        target = [(4, -4, 0, 0, 0), (0, 4, 0, 0, 0), (2, 0, -2, 0, 0), (0, 0, 2, 0, 0),
                  (2, 0, 0, -2, 0), (0, 0, 0, 2, 0), (1, 0, 0, 0, -1), (0, 0, 0, 0, 1)]
        free = 3  # Actual hard cube011 mass theta.
    else:
        target = [(2, -2, 0, 0, 0), (0, 2, 0, 0, 0), (4, 0, -4, 0, 0), (0, 0, 4, 0, 0),
                  (1, 0, 0, -1, 0), (0, 0, 0, 1, 0), (2, 0, 0, 0, -2), (0, 0, 0, 0, 2)]
        free = 4  # Actual soft cube110 mass phi.
    active = [i for i in range(7) if i != free]
    table = [[F(columns[j][i]) for j in active] + list(map(F, target[i])) + [-F(columns[free][i])]
             for i in range(8)]
    for j in range(6):
        pivot = next(i for i in range(j, 8) if table[i][j])
        table[j], table[pivot] = table[pivot], table[j]
        scale = table[j][j]
        table[j] = [value / scale for value in table[j]]
        for i in range(8):
            if i != j and table[i][j]:
                scale = table[i][j]
                table[i] = [a - scale * b for a, b in zip(table[i], table[j])]
    assert all(not value for row in table[6:] for value in row)
    particular, direction = [[F(0)] * 5 for _ in range(7)], [F(0)] * 7
    direction[free] = F(1)
    for j, position in enumerate(active):
        particular[position], direction[position] = table[j][6:11], table[j][11]
    # Recompute every marginal coefficient and the homogeneous circuit.
    for category in range(8):
        assert [sum(columns[i][category] * particular[i][k] for i in range(7)) for k in range(5)] == list(target[category])
        assert sum(columns[i][category] * direction[i] for i in range(7)) == 0
    return columns, particular, direction


def generic_reconstruction(index, sign):
    alpha, rho, p, q, a, b = [variable(i) for i in range(6)]
    als, rhs, size = alpha - sign * p, rho + sign * q, p + q
    population = (1 - alpha, alpha, 1 - rho, rho, 1 - als, als, 1 - rhs, rhs)
    matrix = [[Poly(0) for _ in range(5)] for _ in range(5)]

    def outer(row, factor, destination=matrix):
        for i in range(5):
            for j in range(5):
                destination[i][j] += factor * row[i] * row[j]

    for i, row in enumerate(RAW):
        outer(row, 27 * size * (q if i % 4 < 2 else p) * population[i] * (2 if i < 4 else 1))
    variations = []
    for layer in (1, 2):
        columns, particular, direction = affine_masses(layer, index)
        factor = -3 * size * (2 * q - p if layer == 1 else 2 * p - q)
        varied = [[Poly(0) for _ in range(5)] for _ in range(5)]
        for col, part, circuit in zip(columns, particular, direction):
            row = [sum(col[k] * RAW[k][j] for k in range(8)) for j in range(5)]
            mass = sum((coefficient * value for coefficient, value in zip(part, (Poly(1), alpha, rho, als, rhs))), Poly(0))
            outer(row, factor * mass)
            outer(row, factor * circuit, varied)
        variations.append(varied)
    outer((q * alpha, p, p * rho, -q * als, -p * rhs), -18)
    outer((-2 * alpha, Poly(2), 2 * rho, -als, rhs), -2 * size ** 2)
    vector = (Poly(1), (0 if index < 100 else 2) - a * b, a, b, Poly(1))
    A = sum((vector[i] * matrix[i][j] * vector[j] for i in range(5) for j in range(5)), Poly(0))
    for varied in variations:
        variation = sum((vector[i] * varied[i][j] * vector[j] for i in range(5) for j in range(5)), Poly(0))
        assert not variation.terms
    charge = (6 * q * alpha * (1 - alpha) + 2 * sign * p * q * alpha,
              -2 * sign * p * q,
              6 * p * rho * (1 - rho) - 2 * sign * p * q * rho,
              q * als * (3 * (1 - alpha) + sign * p),
              p * rhs * (3 * (1 - rho) - sign * q))
    B = sum((charge[i] * vector[i] for i in range(5)), Poly(0))
    independent = moments(index, sign)
    assert A.terms == independent['A'].terms and B.terms == independent['B'].terms
    return independent


def trim(poly):
    poly = list(map(F, poly))
    while len(poly) > 1 and not poly[-1]:
        poly.pop()
    return poly or [F(0)]


def add(*polynomials):
    result = [F(0)] * max(map(len, polynomials))
    for poly in polynomials:
        for i, value in enumerate(poly):
            result[i] += value
    return trim(result)


def scale(poly, factor):
    return trim([factor * value for value in poly])


def multiply(left, right):
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, value in enumerate(left):
        for j, other in enumerate(right):
            result[i + j] += value * other
    return trim(result)


def derivative(poly):
    return trim([i * poly[i] for i in range(1, len(poly))])


def evaluate(poly, value):
    result = F(0)
    for coefficient in reversed(poly):
        result = result * value + coefficient
    return result


def restrict_profile(poly, point):
    result = {}
    for key, value in poly.terms.items():
        for coordinate, exponent in zip(point, key[:4]):
            value *= coordinate ** exponent
        k = key[4:]
        result[k] = result.get(k, F(0)) + value
    return {key: value for key, value in result.items() if value}


def b_coefficient(poly, degree):
    result = [F(0)] * (max((a for a, b in poly if b == degree), default=0) + 1)
    for (a, b), value in poly.items():
        if b == degree:
            result[a] += value
    return trim(result)


def reduction(doc, point):
    A, B = (restrict_profile(doc[key], point) for key in ('A', 'B'))
    assert all(b <= 2 for a, b in A) and all(b <= 1 for a, b in B)
    k00, k01, k11 = b_coefficient(A, 0), scale(b_coefficient(A, 1), F(1, 2)), b_coefficient(A, 2)
    d0, d1 = b_coefficient(B, 0), b_coefficient(B, 1)
    D = add(multiply(k00, k11), scale(multiply(k01, k01), -1))
    NX = add(multiply(k11, d0), scale(multiply(k01, d1), -1))
    NU = add(multiply(k00, d1), scale(multiply(k01, d0), -1))
    N = add(multiply(d0, NX), multiply(d1, NU))
    C = add(multiply(derivative(N), D), scale(multiply(N, derivative(D)), -1))
    return {'D': D, 'NX': NX, 'NU': NU, 'critical': C}


def bernstein(poly, lo=F(0), hi=F(1)):
    n = len(poly) - 1
    power = [sum(poly[j] * comb(j, k) * lo ** (j - k) * (hi - lo) ** k for j in range(k, n + 1))
             for k in range(n + 1)]
    return [sum(power[j] * F(comb(i, j), comb(n, j)) for j in range(i + 1)) for i in range(n + 1)]


def strict_sign(values):
    if min(values) >= 0 and max(values) > 0:
        return 1
    if max(values) <= 0 and min(values) < 0:
        return -1
    return 0


def mass_interval(layer, index, coordinates):
    _, particular, direction = affine_masses(layer, index)
    lower, upper = None, None
    for row, slope in zip(particular, direction):
        value = sum(x * y for x, y in zip(row, coordinates))
        if slope > 0:
            lower = max(lower, -value / slope) if lower is not None else -value / slope
        elif slope < 0:
            upper = min(upper, -value / slope) if upper is not None else -value / slope
        elif value < 0:
            return None
    assert lower is not None and upper is not None
    return (lower, upper) if lower <= upper else None


def review_finite(generic):
    archived = json.loads((ROOT / 'experiments/round62_search/projected.json').read_text())
    saved = json.loads((ROOT / 'experiments/round62_search/finite_verification.json').read_text())
    certificates = {(tuple(case['parameters']), case['index']): case for case in saved['cases']}
    seen, profiles, feasible, rejected, interval_leaves, split_points = set(), set(), 0, 0, 0, 0
    for row in archived['records']:
        l, r, a0, b0, sign = row['parameters']
        key, index = tuple(row['parameters']), row['index']
        assert (key, index) not in seen and index in INDICES
        seen.add((key, index))
        profiles.add(key)
        assert 2 * r - l > 0 and 2 * l - r > 0
        assert min(l - a0, a0, r - b0, b0, l - a0 + sign, a0 - sign, r - b0 - sign, b0 + sign) > 0
        offset = (2 * l - r) * row['q'] - r
        f, g = F(2 * offset, 3 * l) % 1, F(offset, 3 * r) % 1
        J = 3 * r * g
        assert J.denominator == 1 and (l * f + r * g).denominator == 1
        e, bh = int(J) % 3, int(J) // 3
        al = int(l * f + r * g) - bh
        expected = (al, bh, 1) if e == 1 else (al - 1, bh + 1, -1)
        assert e in (1, 2) and (a0, b0, sign) == expected
        alpha, rho, p, q = F(a0, l), F(b0, r), F(1, l), F(1, r)
        coordinates = (F(1), alpha, rho, alpha - sign * p, rho + sign * q)
        theta = mass_interval(1, index, coordinates)
        phi = mass_interval(2, index, coordinates)
        if theta is None or phi is None:
            assert (key, index) not in certificates
            rejected += 1
            continue
        feasible += 1
        case = certificates[(key, index)]
        assert theta == tuple(map(F, case['theta_interval'])) and phi == tuple(map(F, case['phi_interval']))
        doc = reduction(generic[(index, sign)], (alpha, rho, p, q))
        assert strict_sign(bernstein(doc['D'])) == 1
        cursor = F(0)
        expect_interval = True
        for leaf in case['cover']:
            if 'interval' in leaf:
                assert expect_interval
                lo, hi = map(F, leaf['interval'])
                assert lo == cursor and lo < hi <= 1
                if leaf['reason'] == 'critical_nonzero':
                    assert strict_sign(bernstein(doc['critical'], lo, hi))
                else:
                    assert leaf['reason'] == 'U_greater_than_X'
                    assert strict_sign(bernstein(doc['D'], lo, hi)) == 1
                    assert strict_sign(bernstein(add(doc['NU'], scale(doc['NX'], -1)), lo, hi)) == 1
                cursor, expect_interval = hi, False
                interval_leaves += 1
            else:
                assert not expect_interval and leaf['reason'] == 'exact_split_point'
                point = F(leaf['point'])
                assert point == cursor and 0 < point < 1
                values = {name: evaluate(poly, point) for name, poly in doc.items()}
                assert values['critical'] != 0 or (values['D'] > 0 and values['NU'] > values['NX'])
                expect_interval = True
                split_points += 1
        assert cursor == 1 and not expect_interval
    assert len(profiles) == 120 and seen == {(key, index) for key in profiles for index in INDICES}
    assert rejected == 450 and feasible == 30 and len(certificates) == 30
    return {'profiles': 120, 'cards': 480, 'margin_infeasible': rejected,
            'stationary_exclusions': feasible, 'interval_leaves': interval_leaves,
            'explicit_split_points': split_points, 'scope': 'Archived finite pool only.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    start = time.monotonic()
    generic = {(index, sign): generic_reconstruction(index, sign) for index in INDICES for sign in (-1, 1)}
    alpha, rho, p, q, a, b = [variable(i) for i in range(6)]
    for sign in (-1, 1):
        hard = 3 - 4 * alpha - 3 * rho - sign * q
        phase = alpha + rho + sign * q - 1
        assert (hard + 3 * phase).terms == (2 * sign * q - alpha).terms
    family_certificates = [certificate(name) for name in FAMILIES]
    assert sum(row['positive'] for row in family_certificates) == 248
    assert sum(row['zero'] for row in family_certificates) == 8
    # Preserve a real failure of the wider G>0 relaxation; this is not a
    # counterexample to stationarity or to the uniform card79 theorem.
    point = (F(1, 3), F(2, 3), F(1, 6), F(1, 3), F(1), F(1, 2))
    values = {name: generic[(78, -1)][name].evaluate(point) for name in ('Ga', 'Gb', 'G')}
    assert values == {'Ga': F(511, 1728), 'Gb': F(49, 72), 'G': F(-77, 1728)}
    finite = review_finite(generic)
    source_paths = ['experiments/round62_search/projected.json',
                    'experiments/round62_search/finite_verification.json']
    out = {'status': 'PASS_UNIFORM_CARD79_AND_FINITE_REVIEW',
           'generic_symbolic_moment_identities': 8, 'mass_directions_annihilated': 16,
           'uniform_scope': 'Card79, both signs, eight positive populations; null masses allowed.',
           'uniform_other_cards_excluded': False,
           'bernstein_variable_order': ['ratio_parameter', 'size_parameter', 'z/X', 'u/X'],
           'uniform_certificates': family_certificates, 'finite_review': finite,
           'preserved_negative_G_on_closed_relaxation': {name: str(value) for name, value in values.items()},
           'source_sha256': {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in source_paths},
           'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps({key: value for key, value in out.items() if key != 'uniform_certificates'}))


if __name__ == '__main__':
    main()
