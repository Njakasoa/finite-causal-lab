"""Small independent Fraction linear algebra, no historical model imports."""
from fractions import Fraction as F
from math import gcd, lcm


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def transpose(a):
    return list(map(list, zip(*a)))


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def matmul(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def eliminate(a, width=None):
    a = [list(map(F, row)) for row in a]
    width = len(a[0]) if width is None else width
    pivots = []
    for j in range(width):
        i = next((i for i in range(len(pivots), len(a)) if a[i][j]), None)
        if i is None:
            continue
        k = len(pivots)
        a[k], a[i] = a[i], a[k]
        value = a[k][j]
        a[k] = [x/value for x in a[k]]
        for i in range(len(a)):
            if i != k and a[i][j]:
                value = a[i][j]
                a[i] = [x-value*y for x, y in zip(a[i], a[k])]
        pivots.append(j)
        if len(pivots) == len(a):
            break
    return a, pivots


def rank(a):
    return len(eliminate(a)[1])


def nullspace(a):
    table, pivots = eliminate(a)
    n = len(a[0])
    out = []
    for j in range(n):
        if j in pivots:
            continue
        v = [F(0)]*n
        v[j] = F(1)
        for i, k in enumerate(pivots):
            v[k] = -table[i][j]
        assert all(dot(row, v) == 0 for row in a)
        out.append(v)
    return out


def solve(a, b):
    """Return one solution and the entire kernel; retain inconsistent systems."""
    n = len(a[0])
    table, pivots = eliminate([list(row)+[value] for row, value in zip(a, b)], n)
    if any(not any(row[:n]) and row[n] for row in table):
        return None
    v = [F(0)]*n
    for i, j in enumerate(pivots):
        v[j] = table[i][n]
    assert all(dot(row, v) == value for row, value in zip(a, b))
    return v, nullspace(a)


def determinant(a):
    a = [list(map(F, row)) for row in a]
    value = F(1)
    for j in range(len(a)):
        i = next((i for i in range(j, len(a)) if a[i][j]), None)
        if i is None:
            return F(0)
        if i != j:
            a[j], a[i] = a[i], a[j]
            value = -value
        p = a[j][j]
        value *= p
        for i in range(j+1, len(a)):
            q = a[i][j]/p
            for k in range(j+1, len(a)):
                a[i][k] -= q*a[j][k]
    return value


def primitive(row):
    row = list(map(F, row))
    denominator = lcm(*(x.denominator for x in row))
    values = [int(x*denominator) for x in row]
    common = gcd(*values)
    if not common:
        return tuple(values)
    values = [x//common for x in values]
    if next(x for x in values if x) < 0:
        values = [-x for x in values]
    return tuple(values)


def serialize(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {k: serialize(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [serialize(v) for v in value]
    return value
