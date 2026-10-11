"""Independent category-matrix, FME, geometry and Bernstein audit.

No root moment or FME implementation is used to reconstruct the identities.
The historical Poly type and basis converters are reused as arithmetic tools;
affine substitution and inverse Bernstein are checked by a second converter.
"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import argparse
import hashlib
import json
import signal
import time
from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round63_review.transforms import direct_affine, invert_bernstein
from .coverage import verify as verify_coverage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / 'experiments/round51/soft_orders.json'
CASES = {58: (0, 0), 59: (0, 0), 116: (0, 1), 117: (0, 1),
         167: (1, 0), 196: (1, 0), 197: (1, 0)}
HARD_LINES = {58: ((0, 0), (1, 0), (0, 1)),
              59: ((0, 0), (1, 0), (0, 1)),
              116: ((1, 0), (0, 1), (1, 1)),
              117: ((1, 0), (0, 1), (1, 1)),
              167: ((1, 0), (2, 0), (1, 1)),
              196: ((1, 0), (2, 0), (0, 1)),
              197: ((1, 0), (2, 0), (0, 1))}


def column(layer, kind, ix):
    if kind == 'cube':
        i, j, k = ix
        return (1, 0, i, j, 0, k) if layer == 1 else (1, 0, j, k, 0, i)
    n, mark = ix
    return (0, 1, n, 0, mark, 0) if layer == 1 else (0, 1, 0, 0, mark, n)


def raw_sum(layer, kind, ix):
    if kind == 'cube':
        i, j, k = ix
        return (i, 1, j, k, 0) if layer == 1 else (j, 1, i, 0, k)
    n, mark = ix
    return (n, 0, 0, 0, mark) if layer == 1 else (0, 2, n, mark, 0)


def affine_solution(layer, cells, rhs):
    columns = [column(layer, kind, ix) for kind, ix in cells]
    width = len(cells)
    table = [[F(col[i]) for col in columns] + [F(i == j) for j in range(6)]
             for i in range(6)]
    pivots = []
    for j in range(width):
        pivot = next((i for i in range(len(pivots), 6) if table[i][j]), None)
        if pivot is None:
            continue
        i = len(pivots)
        table[i], table[pivot] = table[pivot], table[i]
        scale = table[i][j]
        table[i] = [v / scale for v in table[i]]
        for k in range(6):
            if k != i:
                scale = table[k][j]
                table[k] = [x - scale * y for x, y in zip(table[k], table[i])]
        pivots.append(j)
    assert len(pivots) == 6
    masses = [Poly(0) for _ in cells]
    for i, j in enumerate(pivots):
        masses[j] = sum((v * b for v, b in zip(table[i][width:], rhs)), Poly(0))
    kernels = []
    for free in sorted(set(range(width)) - set(pivots)):
        direction = [F(0)] * width
        direction[free] = F(1)
        for i, j in enumerate(pivots):
            direction[j] = -table[i][free]
        kernels.append(direction)
    for i in range(6):
        assert not (sum((columns[j][i] * masses[j] for j in range(width)), Poly(0)) - rhs[i]).terms
        assert all(sum(columns[j][i] * d[j] for j in range(width)) == 0 for d in kernels)
    return masses, kernels


def reconstruct(index, sign, source):
    alpha, rho, p, q, a, unused = [variable(i) for i in range(6)]
    als, rhs = alpha - sign * p, rho + sign * q
    hard_cells = [('cube', v) for v in ((1, 0, 0), (0, 1, 0),
                                       (0, 0, 1), (0, 1, 1))]
    hard_cells += [('line', v) for v in HARD_LINES[index]]
    soft_cells = [(kind, tuple(ix)) for kind, ix in source['supports'][index]['cells']]
    cubes = {ix for kind, ix in soft_cells if kind == 'cube'}
    fibers = [(j, k) for j in (0, 1) for k in (0, 1)
              if (0, j, k) in cubes and (1, j, k) in cubes]
    assert len(fibers) == 1
    j, k = fibers[0]
    eh, lh = CASES[index]
    assert abs(lh - k) == 1
    t = (j - a - eh + a * a) * (lh - k)
    V = (Poly(1), eh + lh * t - a * a, a, a, t)
    hard_mass, hard_kernel = affine_solution(1, hard_cells, (Poly(2), Poly(1), 4 * alpha, 2 * rho, rhs, 2 * als))
    soft_mass, soft_kernel = affine_solution(2, soft_cells, (Poly(2), Poly(1), 2 * alpha, 2 * rhs, als, 4 * rho))
    assert len(hard_kernel) == 1 and len(soft_kernel) == 2
    M = [[Poly(0) for _ in range(5)] for _ in range(5)]

    def outer(row, scale):
        for i in range(5):
            for j in range(5):
                M[i][j] += scale * row[i] * row[j]

    # 9pq(p+q) times the physical category matrix PC52, before restriction.
    raw = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
           (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))
    population_pq = (q * (1 - alpha), q * alpha, p * (1 - rho), p * rho,
                     q * (1 - als), q * als, p * (1 - rhs), p * rhs)
    for i in range(8):
        outer(raw[i], 27 * (p + q) * population_pq[i] * (2 if i < 4 else 1))
    annihilations = []
    for layer, cells, masses, kernels, slope in (
            (1, hard_cells, hard_mass, hard_kernel, 2 * q - p),
            (2, soft_cells, soft_mass, soft_kernel, 2 * p - q)):
        for (kind, ix), mass in zip(cells, masses):
            outer(raw_sum(layer, kind, ix), -3 * (p + q) * slope * mass)
        for direction in kernels:
            variation = sum((d * sum((r * v for r, v in zip(raw_sum(layer, kind, ix), V)), Poly(0)) ** 2
                             for (kind, ix), d in zip(cells, direction)), Poly(0))
            assert not variation.terms
            annihilations.append([layer, len(annihilations)])
    outer((q * alpha, p, p * rho, -q * als, -p * rhs), -18)
    outer((-2 * alpha, Poly(2), 2 * rho, -als, rhs), -2 * (p + q) ** 2)
    A = sum((V[i] * M[i][j] * V[j] for i in range(5) for j in range(5)), Poly(0))
    f, g = alpha - F(sign, 3) * p, rho + F(sign, 3) * q
    charge = (6 * q * alpha * (1 - f), -2 * sign * p * q,
              6 * p * rho * (1 - g), 3 * q * als * (1 - f), 3 * p * rhs * (1 - g))
    B = sum((v * c for v, c in zip(V, charge)), Poly(0))
    G = 2 * B.derivative(4) * A - B * A.derivative(4)
    return {'A': A, 'B': B, 'G': G, 'V': V, 'annihilations': annihilations,
            'hard_mass': hard_mass, 'soft_mass': soft_mass,
            'hard_kernel': hard_kernel, 'soft_kernel': soft_kernel}


def normalize(row):
    denominator = lcm(*(x.denominator for x in row))
    integers = [int(x * denominator) for x in row]
    divisor = gcd(*integers)
    return tuple(F(x, divisor) for x in integers) if divisor else tuple(map(F, integers))


def projected_rows(masses, kernels):
    rows = set()
    for i, mass in enumerate(masses):
        row = [F(0)] * 5
        for powers, value in mass.terms.items():
            assert sum(powers) <= 1 and not any(powers[4:])
            axis = next((j + 1 for j, power in enumerate(powers[:4]) if power), 0)
            row[axis] += value
        rows.add(normalize(row + [d[i] for d in kernels]))
    for unused in kernels:
        positive, negative = [r for r in rows if r[-1] > 0], [r for r in rows if r[-1] < 0]
        result = {r[:-1] for r in rows if r[-1] == 0}
        for high in positive:
            for low in negative:
                result.add(normalize([x / high[-1] - y / low[-1] for x, y in zip(high[:-1], low[:-1])]))
        rows = result
    return sorted(row for row in rows if any(row[1:]) or row[0] < 0)


def independent_rows(data, sign):
    la, ha, lb, hb = (2, 1, 1, 2) if sign == 1 else (1, 2, 2, 1)
    population = [(0, 0, 0, 1, 0), (0, 0, 0, 0, 1),
                  (0, 0, 0, 2, -1), (0, 0, 0, -1, 2),
                  (0, 1, 0, -la, 0), (1, -1, 0, -ha, 0),
                  (0, 0, 1, 0, -lb), (1, 0, -1, 0, -hb)]
    return sorted(set(tuple(map(F, row)) for row in population)
                  | set(projected_rows(data['hard_mass'], data['hard_kernel']))
                  | set(projected_rows(data['soft_mass'], data['soft_kernel'])))


def strict_faces(coefficients, vertices, degree):
    supports = {frozenset(i for i, n in enumerate((degree - sum(k[:4]),) + k[:4]) if n)
                for k, v in coefficients.items() if v > 0 and k[4] == 0}
    excluded = []
    for mask in range(1, 32):
        face = frozenset(i for i in range(5) if mask >> i & 1)
        if any(s <= face for s in supports):
            continue
        zeros = [name for name, row in (('p', (0, 0, 1, 0)), ('q', (0, 0, 0, 1)),
                                        ('h', (0, 0, 2, -1)), ('c', (0, 0, -1, 2)))
                 if all(sum(x * y for x, y in zip(row, vertices[i])) == 0 for i in face)]
        assert zeros, ('unresolved strictness face', sorted(face))
        excluded.append({'face': sorted(face), 'physical_zero_coordinates': zeros})
    return excluded


def digest(poly):
    return hashlib.sha256(json.dumps([[list(k), str(v)] for k, v in sorted(poly.items())],
                                     separators=(',', ':')).encode()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    source = json.loads(SOURCE.read_text())
    # Root implementations are used only after the independent constructions.
    from experiments.round64_double.model import moments as root_moments
    from experiments.round64_double.domain import domain as root_domain
    cases = []
    certified = {(116, -1), (116, 1), (117, -1), (117, 1), (196, 1), (197, 1)}
    for index in CASES:
        for sign in (-1, 1):
            data = reconstruct(index, sign, source)
            comparison = root_moments(index, sign)
            for key in ('A', 'B', 'G'):
                assert data[key].terms == comparison[key].terms, (index, sign, key)
            assert all(x.terms == y.terms for x, y in zip(data['V'], comparison['V']))
            rows = independent_rows(data, sign)
            domain = root_domain(index, sign)
            geometry = verify_coverage(domain, rows)
            certificate = []
            if (index, sign) in certified:
                transformed = data['G'].substitute([variable(i) if i != 4 else (1 + variable(4)) * F(1, 2)
                                                   for i in range(6)]).terms
                degree = max(sum(k[:4]) for k in transformed)
                contrasts = (max(k[4] for k in transformed), 0)
                assert degree == 7 and contrasts == (4, 0) and domain['dimension'] == 4
                for simplex in domain['simplices']:
                    vv = [domain['vertices'][i] for i in simplex]
                    direct, scale = direct_affine(transformed, vv, degree)
                    forward, other_scale = affine_integer(transformed, vv, degree)
                    assert direct == forward and scale == other_scale
                    coefficients, extra = bernstein(forward, degree, contrasts)
                    assert invert_bernstein(coefficients, degree, contrasts) == {k: v * extra for k, v in direct.items()}
                    assert all(v >= 0 for v in coefficients.values())
                    zeros = strict_faces(coefficients, vv, degree)
                    certificate.append({'simplex': simplex, 'coefficient_sha256': digest(coefficients),
                                        'positive_coefficients': sum(v > 0 for v in coefficients.values()),
                                        'excluded_zero_faces': zeros})
            if (index, sign) == (197, -1):
                assert domain['dimension'] == 1
                assert all(v[2] == v[3] == 0 for v in domain['vertices'])
            case = {'index': index, 'sign': sign, 'matrix_identities': ['A', 'B', 'G', 'V'],
                    'annihilated_mass_directions': len(data['annihilations']), 'geometry': geometry,
                    'G_sha256': digest(data['G'].terms), 'sign_certificate_simplices': len(certificate),
                    'sign_certificate': certificate}
            cases.append(case)
            print(json.dumps({k: v for k, v in case.items() if k != 'sign_certificate'}), flush=True)
    example = (F(37, 294), F(544, 735), F(37, 294), F(167, 735), F(1), F(0))
    negative = reconstruct(196, -1, source)['G'].evaluate(example)
    assert negative == -F(5460230000452, 3815004784775625)
    assert all(row[0] + sum(x * y for x, y in zip(row[1:], example[:4])) >= 0
               for row in independent_rows(reconstruct(196, -1, source), -1))
    output = {'status': 'PASS_INDEPENDENT_DOUBLE_LINK_AUDIT_196_MINUS_OPEN',
              'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(), 'cases': cases,
              'negative_relaxation_example_196_minus': {'point': list(map(str, example[:5])), 'G': str(negative)},
              'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(output, indent=2) + '\n')


if __name__ == '__main__':
    main()
