"""Exact independent-soft-support reconstruction from the SC51 cell labels.

No PB formula or historical executable is imported. The one hard mass and
the rank-five dual parameter are intentionally preserved.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

from .linear import dot, identity, eliminate, nullspace, transpose, matmul, rank

ALL_CELLS = tuple(('cube', ix) for ix in product((0, 1), repeat=3)) + tuple(
    ('line', ix) for ix in product(range(3), (0, 1)))
LOW_TRIANGLE = ((0, 0), (1, 0), (0, 1))
HIGH_TRIANGLE = ((1, 0), (0, 1), (1, 1))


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


def margin_matrix(layer, cells):
    return transpose([column(layer, kind, cell) for kind, cell in cells])


@lru_cache(None)
def margin_map(layer, cells):
    """Mass map, all free mass directions, and all compatibility covectors."""
    a = margin_matrix(layer, cells)
    k = len(cells)
    table, pivots = eliminate([row+unit for row, unit in zip(a, identity(6))], k)
    mass_map = [[F(0)]*6 for cell in cells]
    for i, j in enumerate(pivots):
        mass_map[j] = table[i][k:]
    compatibility = [row[k:] for row in table[len(pivots):]]
    kernel = nullspace(a)
    for covector in compatibility:
        assert all(dot(covector, col) == 0 for col in transpose(a))
    return mass_map, kernel, compatibility


def profile_rhs(layer, alpha, rho, p, q, sign):
    alpha_s, rho_s = alpha-sign*p, rho+sign*q
    return ((F(2), F(1), 4*alpha, 2*rho, rho_s, 2*alpha_s)
            if layer == 1 else (F(2), F(1), 2*alpha, 2*rho_s, alpha_s, 4*rho))


def masses(layer, cells, target):
    mass_map, directions, compatibility = margin_map(layer, cells)
    if any(dot(row, target) for row in compatibility):
        return None
    base = [dot(row, target) for row in mass_map]
    return base, directions


def hard_cells(eh, lh, order):
    if eh == lh:
        other = 2*eh
    else:
        assert order in (-1, 1)
        other = 1 if order < 0 else 2*lh
    return tuple(('cube', ix) for ix in ((1,0,0), (0,1,0), (0,0,1), (0,1,1))) + (
        ('line', (eh, lh)), ('line', (eh+1, lh)), ('line', (other, 1-lh)))


def anchored_hard_family(cells, target, enforce_feasibility=True):
    base, (direction,) = masses(1, cells, target)
    anchor = cells.index(('cube', (0,1,1)))
    assert direction[anchor]
    shift = base[anchor]/direction[anchor]
    base = [b-shift*d for b, d in zip(base, direction)]
    direction = [d/direction[anchor] for d in direction]
    assert base[anchor] == 0 and direction[anchor] == 1
    lower, upper = [], []
    for b, d in zip(base, direction):
        if d > 0:
            lower.append(-b/d)
        elif d < 0:
            upper.append(-b/d)
        elif b < 0 and enforce_feasibility:
            return None
    lo, hi = max(lower), min(upper)
    if lo > hi and enforce_feasibility:
        return None
    return base, direction, (lo, hi)


@lru_cache(None)
def dual_map(cells):
    """Particular six-price map and the free rank-five dual direction."""
    rows = [list(column(2, kind, cell)) for kind, cell in cells]
    k = len(cells)
    table, pivots = eliminate([row+unit for row, unit in zip(rows, identity(k))], 6)
    base = [[F(0)]*k for i in range(6)]
    for i, j in enumerate(pivots):
        base[j] = table[i][6:]
    directions = nullspace(rows)
    assert matmul(rows, base) == identity(k)
    if k == 5:
        assert len(directions) == 1 and directions[0][5] == 1
    return base, directions


def threshold_bounds(cells, a, b, t, y):
    """Exact common price zeta bounds; null masses never remove constraints."""
    lower, upper, equalities = [], [], []
    cubes = {ix for kind, ix in cells if kind == 'cube'}
    lines = {ix for kind, ix in cells if kind == 'line'}
    fibers = sorted({(j, k) for i, j, k in cubes})
    for j, k in fibers:
        if (0, j, k) in cubes:
            upper.append(F(j)+t*k)
        if (1, j, k) in cubes:
            lower.append(F(j)+t*k)
        if (0, j, k) in cubes and (1, j, k) in cubes:
            equalities.append(F(j)+t*k)
    for n, mark in sorted(lines):
        if n >= 1:
            lower.append(y+(n-1)*a+mark*b)
        if n <= 1:
            upper.append(y+n*a+mark*b)
        if n <= 1 and (n+1, mark) in lines:
            equalities.append(y+n*a+mark*b)
    lo = max(lower) if lower else None
    hi = min(upper) if upper else None
    return lo, hi, equalities


def threshold_rows(cells):
    """Lower/upper price rows in raw(x,y,z,u,w), retaining all tight cells."""
    lower, upper = set(), set()
    for kind, ix in cells:
        if kind == 'cube':
            i,j,k = ix
            row = (j,0,0,0,k)
            (lower if i else upper).add(row)
        else:
            n,L = ix
            if n >= 1:
                lower.add((0,1,n-1,L,0))
            if n <= 1:
                upper.add((0,1,n,L,0))
    inequalities = sorted({tuple(y-x for x,y in zip(lo,hi)) for lo in lower for hi in upper})
    return sorted(lower), sorted(upper), inequalities


def exposed_dual(layer, cells, vector):
    """All14 inequalities, exact, including the free price interval in rank5."""
    from .linear import solve
    rows = [list(column(layer, kind, cell)) for kind, cell in cells]
    costs = [dot(raw_row(layer, kind, cell), vector)**2 for kind, cell in cells]
    solution = solve(rows, costs)
    if solution is None:
        return None
    base, directions = solution
    assert len(directions) <= 1
    if directions:
        direction, = directions
        lower, upper = [], []
        for kind, cell in ALL_CELLS:
            col = column(layer, kind, cell)
            slack = dot(raw_row(layer, kind, cell), vector)**2-dot(col, base)
            slope = -dot(col, direction)
            if slope > 0:
                lower.append(-slack/slope)
            elif slope < 0:
                upper.append(-slack/slope)
            elif slack < 0:
                return None
        lo = max(lower) if lower else None
        hi = min(upper) if upper else None
        if lo is not None and hi is not None and lo > hi:
            return None
        parameter = ((lo+hi)/2 if lo is not None and hi is not None
                     else lo if lo is not None else hi if hi is not None else F(0))
        dual = [value+parameter*slope for value, slope in zip(base, direction)]
        interval = (lo, hi)
    else:
        dual, parameter, interval = base, None, None
    slacks = [dot(raw_row(layer, kind, cell), vector)**2-dot(column(layer, kind, cell), dual)
              for kind, cell in ALL_CELLS]
    if min(slacks) < 0:
        return None
    assert all(slacks[ALL_CELLS.index(cell)] == 0 for cell in cells)
    return dict(dual=dual, dual_parameter=parameter, dual_interval=interval,
                slacks=slacks, tight_cells=[cell for cell, slack in zip(ALL_CELLS, slacks) if not slack])


def pencil(l, r, a0, b0, sign, soft_cells, eh, lh, order, enforce_feasibility=True):
    """Mhat(theta)=9pq(p+q)Mphysical, rhs=3(p+q)C, from orbit moments."""
    assert sign in (-1, 1)
    p, q = F(1, l), F(1, r)
    alpha, rho = F(a0, l), F(b0, r)
    alpha_s, rho_s, S = alpha-sign*p, rho+sign*q, p+q
    hc = hard_cells(eh, lh, order)
    family = anchored_hard_family(hc, profile_rhs(1, alpha, rho, p, q, sign),enforce_feasibility)
    sm = masses(2, soft_cells, profile_rhs(2, alpha, rho, p, q, sign))
    if family is None or sm is None or sm[1] or (min(sm[0]) < 0 and enforce_feasibility):
        return None
    hb, hd, interval = family
    sb = sm[0]
    M, D = [[[F(0)]*5 for i in range(5)] for _ in range(2)]
    def add(matrix, row, weight):
        for i in range(5):
            for j in range(5):
                matrix[i][j] += weight*row[i]*row[j]
    raw = ((0,0,0,0,0), (1,0,0,0,0), (0,1,0,0,0), (0,1,1,0,0),
           (0,0,0,0,0), (0,0,0,1,0), (0,0,0,0,0), (0,0,0,0,1))
    populations = (q*(1-alpha), q*alpha, p*(1-rho), p*rho,
                   q*(1-alpha_s), q*alpha_s, p*(1-rho_s), p*rho_s)
    for i in range(8):
        add(M, raw[i], 27*S*populations[i]*(2 if i < 4 else 1))
    for layer, cells, ms, slope in ((1, hc, hb, 2*q-p), (2, soft_cells, sb, 2*p-q)):
        for (kind, cell), mass in zip(cells, ms):
            add(M, raw_row(layer, kind, cell), -3*S*slope*mass)
    for (kind, cell), d in zip(hc, hd):
        add(D, raw_row(1, kind, cell), -3*S*(2*q-p)*d)
    add(M, (q*alpha,p,p*rho,-q*alpha_s,-p*rho_s), -18)
    add(M, (-2*alpha,2,2*rho,-alpha_s,rho_s), -2*S*S)
    charge = (6*q*alpha*(1-alpha)+2*sign*p*q*alpha, -2*sign*p*q,
              6*p*rho*(1-rho)-2*sign*p*q*rho,
              q*alpha_s*(3*(1-alpha)+sign*p), p*rho_s*(3*(1-rho)-sign*q))
    rhs = [3*S*value for value in charge]
    assert rank(D) == 4
    return dict(M=M, D=D, rhs=rhs, hard_cells=hc, soft_cells=soft_cells,
                hard_base=hb, hard_direction=hd, soft_masses=sb, interval=interval,
                populations=populations, profile=(l,r,a0,b0,sign), context=(eh,lh,order))


def at_parameter(pencil_data, theta):
    return [[x+theta*y for x,y in zip(row, direction)]
            for row, direction in zip(pencil_data['M'], pencil_data['D'])]
