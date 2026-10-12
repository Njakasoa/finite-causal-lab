"""Small rational algebra for the independent round78 review.

Only the standard library is imported. Historical/constructor executables
are never loaded by this module.
"""
from fractions import Fraction as F
from itertools import combinations, product


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def transpose(a):
    return list(map(list, zip(*a)))


def rref(a, columns=None):
    a = [list(map(F, row)) for row in a]
    if not a:
        return a, []
    columns = len(a[0]) if columns is None else columns
    pivots = []
    for j in range(columns):
        p = next((k for k in range(len(pivots), len(a)) if a[k][j]), None)
        if p is None:
            continue
        i = len(pivots)
        a[p], a[i] = a[i], a[p]
        value = a[i][j]
        a[i] = [x/value for x in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                value = a[k][j]
                a[k] = [x-value*y for x, y in zip(a[k], a[i])]
        pivots.append(j)
        if len(pivots) == len(a):
            break
    return a, pivots


def rank(a):
    return len(rref(a)[1])


def solve(a, b):
    n = len(a[0])
    rows, pivots = rref([list(row)+[value] for row, value in zip(a, b)], n)
    if any(not any(row[:n]) and row[-1] for row in rows):
        return None
    answer = [F(0)]*n
    for row, j in zip(rows, pivots):
        answer[j] = row[-1]
    return answer


def kernel(a):
    rows, pivots = rref(a)
    vectors = []
    for j in range(len(a[0])):
        if j not in pivots:
            vector = [F(0)]*len(a[0])
            vector[j] = F(1)
            for row, p in zip(rows, pivots):
                vector[p] = -row[j]
            vectors.append(vector)
    return vectors


def determinant(a):
    a = [list(map(F, row)) for row in a]
    out = F(1)
    for j in range(len(a)):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            a[p], a[j] = a[j], a[p]
            out = -out
        value = a[j][j]
        out *= value
        for i in range(j+1, len(a)):
            q = a[i][j]/value
            for k in range(j+1, len(a)):
                a[i][k] -= q*a[j][k]
    return out


def multiply(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def trim(p):
    p = list(map(F, p))
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p or [F(0)])


def add(a, b):
    return trim([(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c*x for x in a])


def mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def derivative(a):
    return trim([i*a[i] for i in range(1, len(a))])


def evaluate(a, x):
    value = F(0)
    for c in reversed(a):
        value = value*x+c
    return value


def divide(a, b):
    a, b = trim(a), trim(b)
    assert b != (F(0),)
    q = [F(0)]*max(1, len(a)-len(b)+1)
    while a != (F(0),) and len(a) >= len(b):
        power, c = len(a)-len(b), a[-1]/b[-1]
        q[power] += c
        a = add(a, (F(0),)*power+scale(b, -c))
    return trim(q), a


def gcd(a, b):
    while b != (F(0),):
        a, b = b, divide(a, b)[1]
    return scale(a, 1/a[-1])


def interpolate(values):
    out = (F(0),)
    for i, y in enumerate(values):
        term, divisor = (F(1),), F(1)
        for j in range(len(values)):
            if j != i:
                term = mul(term, (F(-j), F(1)))
                divisor *= i-j
        out = add(out, scale(term, y/divisor))
    return out


def root_count(poly, lo, hi):
    """Sturm count on an interval with nonzero endpoint polynomial values."""
    poly = trim(poly)
    assert evaluate(poly, lo) and evaluate(poly, hi)
    chain = [poly, derivative(poly)]
    while chain[-1] != (F(0),):
        remainder = divide(chain[-2], chain[-1])[1]
        if remainder == (F(0),):
            break
        chain.append(scale(remainder, -1))
    def variations(x):
        signs = [(v > 0)-(v < 0) for p in chain if (v := evaluate(p, x))]
        return sum(a != b for a, b in zip(signs, signs[1:]))
    return variations(lo)-variations(hi)


def interval(poly, lo, hi):
    a, b = F(0), F(0)
    for c in reversed(poly):
        candidates = (a*lo, a*hi, b*lo, b*hi)
        a, b = min(candidates)+c, max(candidates)+c
    return a, b


CELLS = tuple(('cube', ix) for ix in product((0, 1), repeat=3))+tuple(
    ('line', ix) for ix in product(range(3), (0, 1)))
RAW = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0),
       (0, 1, 0, 0, 0), (0, 1, 1, 0, 0),
       (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
       (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))


def nodes(layer, cell):
    kind, ix = cell
    if kind == 'cube':
        i, j, k = ix
        return (i, 2+j, 4+k) if layer == 1 else (j, 2+i, 6+k)
    n, mark = ix
    start, solo = (0, 6) if layer == 1 else (2, 4)
    return (start,)*(2-n)+(start+1,)*n+(solo+mark,)


def counts(layer, cell):
    vertices = nodes(layer, cell)
    return tuple(vertices.count(i) for i in range(8))


def reduced_column(layer, cell):
    incidence = counts(layer, cell)
    if layer == 1:
        return (sum(incidence[2:4]), sum(incidence[6:8]),
                incidence[1], incidence[3], incidence[7], incidence[5])
    return (sum(incidence[:2]), sum(incidence[4:6]),
            incidence[1], incidence[7], incidence[5], incidence[3])


def populations(profile):
    l, r, a, b, s = profile
    return (l-a, a, r-b, b, l-a+s, a-s, r-b-s, b+s)


def projection(profile):
    l, r, a, b, s = profile
    n = populations(profile)
    weights = [F(x)*(2 if i < 4 else 1) for i, x in enumerate(n)]
    xi = [F(-r if i % 4 < 2 else l) for i in range(8)]
    out = [list(map(F, row)) for row in RAW]
    for block in (range(4), range(4, 8)):
        mean = [sum(n[i]*out[i][j] for i in block)/F(l+r) for j in range(5)]
        for i in block:
            out[i] = [x-y for x, y in zip(out[i], mean)]
    norm = dot(weights, [x*x for x in xi])
    assert norm == 3*l*r*(l+r)
    for j in range(5):
        component = sum(weights[i]*xi[i]*out[i][j] for i in range(8))/norm
        for i in range(8):
            out[i][j] -= component*xi[i]
    charges = (-F(3*a-s, 3*l), 1-F(3*a-s, 3*l),
               -F(3*b+s, 3*r), 1-F(3*b+s, 3*r))*2
    assert all(sum(n[i]*out[i][j] for i in range(4)) == 0
               and sum(n[i]*out[i][j] for i in range(4, 8)) == 0
               and sum(weights[i]*xi[i]*out[i][j] for i in range(8)) == 0
               for j in range(5))
    return out, weights, charges


def gram(profile, rows):
    proj, weights, charges = projection(profile)
    matrix = [[F(0)]*5 for _ in range(5)]
    for layer, cell, mass in rows:
        for i, j in combinations(nodes(layer, cell), 2):
            difference = [x-y for x, y in zip(proj[i], proj[j])]
            for k in range(5):
                for m in range(5):
                    matrix[k][m] += mass*difference[k]*difference[m]
    rhs = [sum(weights[i]*charges[i]*proj[i][j] for i in range(8)) for j in range(5)]
    return matrix, rhs
