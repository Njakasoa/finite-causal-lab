"""Local category construction for the four signed hard01 cards54/55.

Only the historical Poly representation is reused. Closed masses are checked
against all margin equations, a rank-six matrix, and SC51's frozen support.
No historical model, Bernstein, affine converter, LP, or discovery is imported.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from experiments.round62_pure_cube.universal_polynomial import Poly, variable

ROOT = Path(__file__).resolve().parents[2]
ZERO = (0, 0, 0, 0, 0, 0)


def dot(left, right):
    return sum((x * y for x, y in zip(left, right)), Poly(0))


def column(layer, kind, cell):
    if kind == 'cube':
        i, j, k = cell
        return (1, 0, i, j, 0, k) if layer == 1 else (1, 0, j, k, 0, i)
    n, mark = cell
    return (0, 1, n, 0, mark, 0) if layer == 1 else (0, 1, 0, 0, mark, n)


def raw_row(layer, kind, cell):
    if kind == 'cube':
        i, j, k = cell
        return (i, 1, j, k, 0) if layer == 1 else (j, 1, i, 0, k)
    n, mark = cell
    return (n, 0, 0, 0, mark) if layer == 1 else (0, 2, n, mark, 0)


def rank(matrix):
    matrix = [list(map(F, row)) for row in matrix]
    active = 0
    for j in range(len(matrix[0])):
        pivot = next((i for i in range(active, len(matrix)) if matrix[i][j]), None)
        if pivot is None:
            continue
        matrix[pivot], matrix[active] = matrix[active], matrix[pivot]
        divisor = matrix[active][j]
        matrix[active] = [x / divisor for x in matrix[active]]
        for i in range(active + 1, len(matrix)):
            multiplier = matrix[i][j]
            matrix[i] = [x - multiplier * y for x, y in zip(matrix[i], matrix[active])]
        active += 1
        if active == len(matrix):
            break
    return active


def closed_layers(index, sign):
    assert index in (54, 55) and sign in (-1, 1)
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs = alpha - sign * p, rho + sign * q
    Q = 2 - 2 * rho - 2 * als
    nu = 4 * alpha - Q
    U = nu - (1 - rhs)
    hard_cells = [('cube', ix) for ix in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1))]
    hard_cells += [('line', ix) for ix in ((0, 1), (1, 1), (1, 0))]
    hard_base = (Q, 2 * rho, 2 * als, Poly(0), rhs - U, U, 1 - rhs)
    hard_direction = tuple(map(F, (1, -1, -1, 1, 1, -1, 0)))
    if index == 54:
        cubes = ((0, 1, 0), (1, 0, 0), (1, 0, 1))
        cube_base = (2 * alpha, 2 - 2 * alpha - 2 * rhs, 2 * rhs)
    else:
        cubes = ((0, 1, 0), (0, 1, 1), (1, 0, 1))
        cube_base = (2 - 2 * rhs, -2 + 2 * alpha + 2 * rhs, 2 - 2 * alpha)
    kappa = 3 - 2 * alpha - 4 * rho
    soft_cells = [('cube', ix) for ix in cubes]
    soft_cells += [('line', ix) for ix in ((0, 1), (1, 0), (1, 1), (2, 0))]
    soft_base = cube_base + (kappa, 1 - als, als - kappa, Poly(0))
    soft_direction = tuple(map(F, (0, 0, 0, 1, -1, -1, 1)))
    source = json.loads((ROOT / 'experiments/round51/soft_orders.json').read_text())['supports'][index]
    assert soft_cells == [(kind, tuple(cell)) for kind, cell in source['cells']]
    source_direction = list(map(F, source['kernel'][0]))
    assert tuple(value / source_direction[-1] for value in source_direction) == soft_direction
    layers = ((hard_cells, hard_base, hard_direction, (Poly(2), Poly(1), 4 * alpha, 2 * rho, rhs, 2 * als)),
              (soft_cells, soft_base, soft_direction, (Poly(2), Poly(1), 2 * alpha, 2 * rhs, als, 4 * rho)))
    for layer, (cells, base, direction, required) in enumerate(layers, 1):
        columns = [column(layer, kind, cell) for kind, cell in cells]
        assert rank([[value[i] for value in columns] for i in range(6)]) == 6
        for i in range(6):
            assert not (sum((value[i] * mass for value, mass in zip(columns, base)), Poly(0)) - required[i]).terms
            assert sum(value[i] * d for value, d in zip(columns, direction)) == 0
    return layers


def affine_row(poly):
    assert all(sum(key) <= 1 and not any(key[4:]) for key in poly.terms)
    return (poly.terms.get(ZERO, F(0)),) + tuple(poly.terms.get(tuple(int(i == j) for i in range(6)), F(0)) for j in range(4))


def projected_margin_rows(layers, sign):
    la, ha, lb, hb = (2, 1, 1, 2) if sign == 1 else (1, 2, 2, 1)
    rows = [(0, 0, 0, 1, 0), (0, 0, 0, 0, 1), (0, 0, 0, 2, -1), (0, 0, 0, -1, 2),
            (0, 1, 0, -la, 0), (1, -1, 0, -ha, 0), (0, 0, 1, 0, -lb), (1, 0, -1, 0, -hb)]
    for _, base, direction, _ in layers:
        positive = [(mass, d) for mass, d in zip(base, direction) if d > 0]
        negative = [(mass, -d) for mass, d in zip(base, direction) if d < 0]
        rows += [affine_row(mass) for mass, d in zip(base, direction) if d == 0]
        # A real free mass exists iff every lower endpoint is below every
        # upper endpoint. These are exact pairwise Fourier-Motzkin rows.
        for lower, ld in positive:
            for upper, ud in negative:
                rows.append(affine_row(ud * lower + ld * upper))
    normalized = set()
    for row in rows:
        row = tuple(map(F, row))
        divisor = next((abs(value) for value in row if value), None)
        if divisor is not None:
            normalized.add(tuple(value / divisor for value in row))
    return sorted(normalized)


def mass_polynomials(index, sign, eh=0, lh=1, order=-1):
    assert (eh, lh, order) == (0, 1, -1)
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs, S = alpha - sign * p, rho + sign * q, p + q
    H, J = 3 * S * (2 * q - p), 3 * S * (2 * p - q)
    V = (Poly(1), t - a * a, a, a, t)
    Va = (Poly(0), -2 * a, Poly(1), Poly(1), Poly(0))
    Vt = (Poly(0), Poly(1), Poly(0), Poly(0), Poly(1))
    layers = closed_layers(index, sign)
    r = [Poly(0) for _ in range(5)]
    changes = []
    raw = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 1, 1, 0, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))
    populations = (q * (1 - alpha), q * alpha, p * (1 - rho), p * rho,
                   q * (1 - als), q * als, p * (1 - rhs), p * rhs)
    for number, (row, population) in enumerate(zip(raw, populations)):
        weight = 27 * S * population * (2 if number < 4 else 1) * dot(row, V)
        for i in range(5):
            r[i] += weight * row[i]
    for layer, (cells, base, direction, _) in enumerate(layers, 1):
        slope = 2 * q - p if layer == 1 else 2 * p - q
        change = [Poly(0) for _ in range(5)]
        for (kind, cell), mass, d in zip(cells, base, direction):
            row = raw_row(layer, kind, cell)
            factor = -3 * S * slope * dot(row, V)
            for i in range(5):
                r[i] += factor * mass * row[i]
                change[i] += factor * d * row[i]
        changes.append(change)
    for row, scale in (((q * alpha, p, p * rho, -q * als, -p * rhs), -18),
                       ((-2 * alpha, Poly(2), 2 * rho, -als, rhs), -2 * S * S)):
        value = scale * dot(row, V)
        for i in range(5):
            r[i] += value * row[i]
    for actual, expected in zip(changes[0], (H * a * a, -H, -H * a, -H * a, H)):
        assert not (actual - expected).terms
    for actual, expected in zip(changes[1], (Poly(0), Poly(0), -J * a, J * a, Poly(0))):
        assert not (actual - expected).terms
    assert all(not dot(tangent, change).terms for tangent in (V, Va, Vt) for change in changes)
    charge = (6 * q * alpha * (1 - alpha) + 2 * sign * p * q * alpha, -2 * sign * p * q,
              6 * p * rho * (1 - rho) - 2 * sign * p * q * rho,
              q * als * (3 * (1 - alpha) + sign * p), p * rhs * (3 * (1 - rho) - sign * q))
    C, R = charge[4] + charge[1], r[4] + r[1]
    A, B = dot(V, r), dot(V, charge)
    assert not (A.derivative(4) - 2 * dot(Va, r)).terms
    assert not (A.derivative(5) - 2 * R).terms
    Nh = C * r[1] - charge[1] * R
    Ns = R * (charge[3] - charge[2]) - C * (r[3] - r[2])
    angular = R * dot(Va, charge) - C * dot(Va, r)
    radial = R * B - C * A
    Gt = 2 * B.derivative(5) * A - B * A.derivative(5)
    Ga = 2 * B.derivative(4) * A - B * A.derivative(4)
    assert not (Gt + 2 * radial).terms
    assert not (C * Ga - B.derivative(4) * Gt - 2 * B * angular).terms
    masses = []
    for layer, (cells, base, direction, _) in enumerate(layers, 1):
        denominator = H * C if layer == 1 else 2 * a * J * C
        for (kind, cell), mass, d in zip(cells, base, direction):
            masses.append(dict(layer=layer, kind=kind, cell=cell,
                reduced_numerator=denominator * mass + d * (Nh if layer == 1 else Ns)))
    reviewed_hashes = {
        (54, -1): '6a35d75133d1a25a7c41f08796d2b815364ed6de87c8545904fc9371114e5e6d',
        (54, 1): '250cabba6e228c875e80a12d0370212ef3aeaa1e85b1d2ea71b292e7759ef211',
        (55, -1): '0bcb76b6b82e4c2041accc77149e5a454852040686bca1eb31285b3e086dbfd2',
        (55, 1): '5e7757fa41a1f7a5509fdb688b6962827baac19be3e827c23ab3b8fd29e3a9b2'}
    # These constants were delivered with the explicit GEL68 review. This
    # comparison reads no mutable report and imports none of its modules.
    polys = (A, B, Nh, Ns, radial, angular) + tuple(item['reduced_numerator'] for item in masses)
    record = [[[list(key), str(value)] for key, value in sorted(poly.terms.items())] for poly in polys]
    assert hashlib.sha256(json.dumps(record, separators=(',', ':')).encode()).hexdigest() == reviewed_hashes[index, sign]
    return dict(H=H, J=J, A=A, B=B, N_h=Nh, N_s=Ns, angular=angular, radial=radial,
        c_scale=C, r_scale=R, theta_denominator=H * C, phi_denominator=2 * a * J * C,
        mass_numerators=masses, scale_bounds={'X': R - 6 * S * C, 'w': R - 6 * S * t * C},
        margin_rows=projected_margin_rows(layers, sign), reviewed_polynomial_sha256=reviewed_hashes[index, sign])


def high_bounds(index, sign, data):
    alpha, rho, p, q, a, t = map(variable, range(6))
    rhs = rho + sign * q
    E = 1 - rhs if index == 54 else rhs
    D = (1 - a) * (alpha if index == 54 else 1 - alpha)
    S, C, R = p + q, data['c_scale'], data['r_scale']
    return {'lower': S * C * (6 * p * t * E + (2 * q - p) * E + 2 * (2 * p - q) * D) - p * E * R,
            'upper': p * E * R - S * C * (6 * p * t * E + 2 * (2 * p - q) * D)}
