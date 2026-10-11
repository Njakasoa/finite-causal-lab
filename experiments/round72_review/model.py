"""Independent category margins and exact transport duals for mixed cards.

No new or historical model executable is imported. The only inputs are cell
labels from the frozen SC51 catalogue. Contrasts a and b remain distinct.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm


ALL_CELLS = tuple(('cube', ix) for ix in product((0, 1), repeat=3)) + tuple(
    ('line', ix) for ix in product(range(3), (0, 1)))


def column(layer, kind, ix):
    if kind == 'cube':
        i, j, k = ix
        return (1, 0, i, j, 0, k) if layer == 1 else (1, 0, j, k, 0, i)
    n, mark = ix
    return (0, 1, n, 0, mark, 0) if layer == 1 else (0, 1, 0, 0, mark, n)


def eliminate(matrix, width):
    out = [list(map(F, row)) for row in matrix]
    pivots = []
    for j in range(width):
        pivot = next((i for i in range(len(pivots), len(out)) if out[i][j]), None)
        if pivot is None:
            continue
        i = len(pivots)
        out[i], out[pivot] = out[pivot], out[i]
        divisor = out[i][j]
        out[i] = [v / divisor for v in out[i]]
        for k in range(len(out)):
            if k != i and out[k][j]:
                multiplier = out[k][j]
                out[k] = [v - multiplier * w for v, w in zip(out[k], out[i])]
        pivots.append(j)
        if len(pivots) == len(out):
            break
    return out, pivots


def margin_family(layer, cells):
    """Affine family x=B*rhs+theta*d, reconstructed without archived formulas."""
    cols = [column(layer, kind, ix) for kind, ix in cells]
    n = len(cols)
    table, pivots = eliminate([[cols[j][i] for j in range(n)] +
                              [int(i == k) for k in range(6)] for i in range(6)], n)
    free = [j for j in range(n) if j not in pivots]
    assert len(pivots) == 6 and len(free) == 1
    base = [[F(0)] * 6 for _ in range(n)]
    direction = [F(0)] * n
    direction[free[0]] = F(1)
    for i, j in enumerate(pivots):
        base[j] = table[i][n:]
        direction[j] = -table[i][free[0]]
    for i in range(6):
        assert all(sum(cols[j][i] * base[j][k] for j in range(n)) == int(i == k)
                   for k in range(6))
        assert sum(cols[j][i] * direction[j] for j in range(n)) == 0
    return {'base_map': base, 'direction': direction, 'rank': len(pivots),
            'free_cell': free[0]}


def rhs(layer, alpha, rho, p, q, sign):
    alpha_s, rho_s = alpha - sign * p, rho + sign * q
    return ((F(2), F(1), 4 * alpha, 2 * rho, rho_s, 2 * alpha_s)
            if layer == 1 else (F(2), F(1), 2 * alpha, 2 * rho_s, alpha_s, 4 * rho))


def population_counts(l, r, a0, b0, sign):
    return (l-a0, a0, r-b0, b0, l-a0+sign, a0-sign, r-b0-sign, b0+sign)


def masses(family, target):
    base = [sum((x*y for x, y in zip(row, target)), F(0))
            for row in family['base_map']]
    direction = family['direction']
    lower, upper = [], []
    for value, slope in zip(base, direction):
        if slope > 0:
            lower.append(-value / slope)
        elif slope < 0:
            upper.append(-value / slope)
        elif value < 0:
            return None
    assert lower and upper
    lo, hi = max(lower), min(upper)
    if lo > hi:
        return None
    theta = (lo+hi)/2
    values = [value+theta*slope for value, slope in zip(base, direction)]
    assert all(value >= 0 for value in values)
    return {'interval': (lo, hi), 'parameter': theta, 'masses': values}


def projected_rows(layer,family,sign):
    """Exact real feasibility rows in (1,alpha,rho,p,q), no grid inference."""
    z=(0,0,0,0,0)
    targets=(((2,0,0,0,0),(1,0,0,0,0),(0,4,0,0,0),
              (0,0,2,0,0),(0,0,1,0,sign),(0,2,0,-2*sign,0))
             if layer==1 else ((2,0,0,0,0),(1,0,0,0,0),(0,2,0,0,0),
              (0,0,2,0,2*sign),(0,1,0,-sign,0),(0,0,4,0,0)))
    base=[tuple(sum(row[i]*targets[i][j] for i in range(6)) for j in range(5))
          for row in family['base_map']]
    d=family['direction'];rows=[]
    positive=[(m,v) for m,v in zip(base,d) if v>0]
    negative=[(m,-v) for m,v in zip(base,d) if v<0]
    rows.extend(m for m,v in zip(base,d) if not v)
    for lower,ld in positive:
        for upper,ud in negative:
            rows.append(tuple(ud*x+ld*y for x,y in zip(lower,upper)))
    normalized=set()
    for row in rows:
        if not any(row):continue
        denominator=lcm(*(v.denominator for v in row))
        integers=tuple(int(v*denominator) for v in row)
        common=gcd(*integers)
        normalized.add(tuple(v//common for v in integers))
    return sorted(normalized)


def integer_profile_satisfies(rows,l,r,a0,b0):
    return all(c*l*r+ca*a0*r+cr*b0*l+cp*r+cq*l>=0 for c,ca,cr,cp,cq in rows)


def hard_cells(eh, lh, order):
    if (eh, lh) == (0, 0):
        other = 0
    elif (eh, lh) == (1, 1):
        other = 2
    else:
        assert order in (-1, 1)
        other = 1 if order < 0 else (2 if lh else 0)
    return tuple(('cube', ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))) + (
        ('line',(eh,lh)),('line',(eh+1,lh)),('line',(other,1-lh)))


def forced_t(a, b, eh, lh, j, k, epsilon, mark):
    assert k == 1-lh
    t = (j-eh+a*b-epsilon*a-mark*b)/(2*lh-1)
    y = eh+lh*t-a*b
    assert y+epsilon*a+mark*b == j+k*t
    return t, y


def cost(layer, kind, ix, a, b, t, y):
    if kind == 'cube':
        i, j, k = ix
        value = i+y+j*a+k*b if layer == 1 else i*a+y+j+k*t
    else:
        n, mark = ix
        value = n+mark*t if layer == 1 else 2*y+n*a+mark*b
    return value*value


def exposed_dual(layer, cells, a, b, t, y):
    """Solve the shared six-price dual and test every one of14 columns."""
    rows = [list(column(layer, kind, ix))+[cost(layer,kind,ix,a,b,t,y)]
            for kind, ix in cells]
    table, pivots = eliminate(rows, 6)
    if len(pivots) != 6 or any(any(row[6:]) for row in table[6:]):
        return None
    dual = [F(0)]*6
    for i, j in enumerate(pivots):
        dual[j] = table[i][6]
    slacks = [cost(layer,kind,ix,a,b,t,y)-sum(x*z for x,z in zip(column(layer,kind,ix),dual))
              for kind,ix in ALL_CELLS]
    if any(v < 0 for v in slacks):
        return None
    assert all(slacks[ALL_CELLS.index(cell)] == 0 for cell in cells)
    return {'dual': dual, 'slacks': slacks,
            'tight_cells': [cell for cell,slack in zip(ALL_CELLS,slacks) if not slack]}


def sign(value):
    return (value > 0)-(value < 0)
