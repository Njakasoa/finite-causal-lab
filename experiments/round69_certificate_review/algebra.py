"""Independent local category construction for signed cards114/115.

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
CONTEXTS = {114: ((0,1,-1),(0,1,1),(1,0,-1),(1,0,1),(1,1,0)),
            115: ((0,1,-1),(0,1,1),(1,0,-1),(1,0,1))}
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


def hard_lines(eh, lh, order):
    if (eh, lh) == (1, 1):
        assert order == 0
        other = 2
    else:
        assert order in (-1, 1)
        other = 1 if order < 0 else (2 if lh else 0)
    return ((eh, lh), (eh + 1, lh), (other, 1 - lh))


def closed_layers(index, sign, eh, lh, order):
    assert index in (114, 115) and sign in (-1, 1)
    assert (eh, lh, order) in CONTEXTS[index]
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs = alpha - sign * p, rho + sign * q
    Q = 2 - 2 * rho - 2 * als
    nu = 4 * alpha - Q
    lines = hard_lines(eh, lh, order)
    other = lines[2][0]
    pair = rhs if lh else 1 - rhs
    opposite = 1 - pair
    upper = nu - eh * pair - other * opposite
    hard_cells = [('cube', ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]
    hard_cells += [('line', ix) for ix in lines]
    hard_base = (Q, 2*rho, 2*als, Poly(0), pair-upper, upper, opposite)
    hard_direction = tuple(map(F, (1,-1,-1,1,1,-1,0)))
    if index == 114:
        cubes = ((1,0,0),(1,0,1),(1,1,0))
        cube_base = (2-2*alpha-2*rhs, 2*rhs, 2*alpha)
        kappa = 3-4*rho
    else:
        cubes = ((0,1,1),(1,0,1),(1,1,0))
        cube_base = (-2+2*alpha+2*rhs, 2-2*alpha, 2-2*rhs)
        kappa = 5-2*alpha-4*rho-2*rhs
    soft_cells = [('cube', ix) for ix in cubes]
    soft_cells += [('line', ix) for ix in ((0,1),(1,0),(1,1),(2,0))]
    soft_base = cube_base + (kappa, 1-als, als-kappa, Poly(0))
    soft_direction = tuple(map(F, (0,0,0,1,-1,-1,1)))
    source = json.loads((ROOT / 'experiments/round51/soft_orders.json').read_text())['supports'][index]
    assert soft_cells == [(kind, tuple(cell)) for kind, cell in source['cells']]
    source_direction = list(map(F, source['kernel'][0]))
    assert tuple(value/source_direction[-1] for value in source_direction) == soft_direction
    layers = ((hard_cells, hard_base, hard_direction, (Poly(2), Poly(1), 4*alpha, 2*rho, rhs, 2*als)),
              (soft_cells, soft_base, soft_direction, (Poly(2), Poly(1), 2*alpha, 2*rhs, als, 4*rho)))
    for layer, (cells, base, direction, required) in enumerate(layers, 1):
        columns = [column(layer, kind, cell) for kind, cell in cells]
        assert rank([[value[i] for value in columns] for i in range(6)]) == 6
        for i in range(6):
            assert not (sum((value[i]*mass for value,mass in zip(columns,base)),Poly(0))-required[i]).terms
            assert sum(value[i]*d for value,d in zip(columns,direction)) == 0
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


def mass_polynomials(index, sign, eh, lh, order):
    assert (eh, lh, order) in CONTEXTS[index]
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs, S = alpha - sign * p, rho + sign * q, p + q
    H, J = 3 * S * (2 * q - p), 3 * S * (2 * p - q)
    V = (Poly(1), eh + lh * t - a * a, a, a, t)
    Va = (Poly(0), -2 * a, Poly(1), Poly(1), Poly(0))
    Vt = (Poly(0), Poly(lh), Poly(0), Poly(0), Poly(1))
    layers = closed_layers(index, sign, eh, lh, order)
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
    for actual, expected in zip(changes[0], (H * (eh + a * a), -H, -H * a, -H * a, lh * H)):
        assert not (actual - expected).terms
    for actual, expected in zip(changes[1], (Poly(0), Poly(0), -J * a, J * a, Poly(0))):
        assert not (actual - expected).terms
    assert all(not dot(tangent, change).terms for tangent in (V, Va, Vt) for change in changes)
    charge = (6 * q * alpha * (1 - alpha) + 2 * sign * p * q * alpha, -2 * sign * p * q,
              6 * p * rho * (1 - rho) - 2 * sign * p * q * rho,
              q * als * (3 * (1 - alpha) + sign * p), p * rhs * (3 * (1 - rho) - sign * q))
    C, R = charge[4] + lh * charge[1], r[4] + lh * r[1]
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
    expected_C = (p*(1-rho-sign*q)*(3*rho+sign*q) if lh
                  else p*(rho+sign*q)*(3*(1-rho)-sign*q))
    assert not (C-expected_C).terms
    residual = tuple(R*ci-C*ri for ci,ri in zip(charge,r))
    compat = (residual[0]+(eh+a*a)*residual[1], residual[2]+residual[3]-2*a*residual[1])
    assert not (compat[1]-angular).terms
    assert not (compat[0]+a*compat[1]-radial).terms
    assert not (residual[4]+lh*residual[1]).terms
    cleared = tuple(2*a*H*J*residual[i]-2*a*J*Nh*changes[0][i]-H*Ns*changes[1][i] for i in range(5))
    expected = (2*a*H*J*compat[0], Poly(0), a*H*J*compat[1], a*H*J*compat[1], Poly(0))
    assert all(not (x-y).terms for x,y in zip(cleared,expected))
    return dict(index=index, sign=sign, context=(eh,lh,order), H=H, J=J, A=A, B=B,
        N_h=Nh, N_s=Ns, angular=angular, radial=radial, c_scale=C, r_scale=R,
        theta_denominator=H*C, phi_denominator=2*a*J*C, charge=charge, r=r, changes=changes,
        mass_numerators=masses, scale_bounds={'X': R-6*S*C, 'w': R-6*S*t*C},
        margin_rows=projected_margin_rows(layers,sign), layers=layers)


def high_bounds(data):
    """Recompute Shigh's soft conditional means from the three cube masses."""
    alpha, rho, p, q, a, t = map(variable,range(6))
    index,sign = data['index'],data['sign']
    eh,lh,order = data['context']
    rhs = rho+sign*q
    cells,base,_,_ = data['layers'][1]
    marked,unmarked,mass1,mass0 = (Poly(0) for _ in range(4))
    for (kind,cell),mass in zip(cells,base):
        if kind == 'cube':
            I,J,K = cell
            companion = I*a+J
            if K:
                marked += mass*companion
                mass1 += mass
            else:
                unmarked += mass*companion
                mass0 += mass
    assert not (mass1-2*rhs).terms and not (mass0-2*(1-rhs)).terms
    n,d = (alpha,1-rhs) if index == 114 else (a*rhs+(1-a)*(1-alpha),rhs)
    assert not (d*(marked*(1-rhs)-unmarked*rhs)+2*rhs*(1-rhs)*n).terms
    lower,upper = (1,2) if order > 0 and (eh,lh)!=(1,1) else (0,1)
    S,C,R = p+q,data['c_scale'],data['r_scale']
    # Verify both theta coefficients and the full physical Shigh covector.
    hc,hb,hd,_ = data['layers'][0]
    pair = rhs if lh else 1-rhs
    other = hc[-1][1][0]
    nu = 4*alpha-(2-2*rho-2*(alpha-sign*p))
    for masses,theta in ((hb,False),(hd,True)):
        marked,unmarked = Poly(0),Poly(0)
        for (kind,cell),mass in zip(hc,masses):
            if kind == 'line':
                N,L = cell
                if L: marked += mass*N
                else: unmarked += mass*N
        expected=(2*lh-1)*(Poly(-1) if theta else nu-other)
        assert not (pair*(marked*(1-rhs)-unmarked*rhs)-rhs*(1-rhs)*expected).terms
    probe = (Poly(0),rhs,Poly(0),Poly(0),Poly(1))
    assert not (dot(probe,data['charge'])-3*p*rhs*(1-rhs)).terms
    assert not (dot(probe,data['changes'][0])-data['H']*(lh-rhs)).terms
    assert not dot(probe,data['changes'][1]).terms
    expected=(18*S*p*rhs*(1-rhs)*t*pair*d
              +3*S*rhs*(1-rhs)*(2*q-p)*(2*lh-1)*(other-nu)*d
              +6*S*rhs*(1-rhs)*(2*p-q)*n*pair)
    assert not (pair*d*dot(probe,data['r'])-expected).terms
    return {'lower': S*C*((6*p*t+upper*(2*q-p))*d+2*(2*p-q)*n)-p*R*d,
            'upper': p*R*d-S*C*((6*p*t+lower*(2*q-p))*d+2*(2*p-q)*n),
            'soft_numerator': n, 'soft_denominator': d, 'hard_range': (lower,upper)}
