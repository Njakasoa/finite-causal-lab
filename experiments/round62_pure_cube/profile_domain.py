"""Exact closed rational relaxations of pure-cube profile margins.

This is a polytope construction, not a stationarity exclusion certificate.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations


def solve(rows, rhs):
    n = len(rhs)
    a = [list(map(F, row)) + [F(value)] for row, value in zip(rows, rhs)]
    for j in range(n):
        i = next((i for i in range(j, n) if a[i][j]), None)
        if i is None:
            return None
        a[j], a[i] = a[i], a[j]
        scale = a[j][j]
        a[j] = [value / scale for value in a[j]]
        for i in range(n):
            if i != j:
                scale = a[i][j]
                if scale:
                    a[i] = [x - scale * y for x, y in zip(a[i], a[j])]
    return tuple(row[-1] for row in a)


def rank(rows):
    a = [list(map(F, row)) for row in rows]
    if not a:
        return 0
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        scale = a[r][j]
        a[r] = [value / scale for value in a[r]]
        for i in range(r + 1, len(a)):
            scale = a[i][j]
            if scale:
                a[i] = [x - scale * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def inequalities(index, sign):
    # Rows denote c0+c1 alpha+c2 rho+c3 p+c4 q >=0.
    rows = [('p', 0, 0, 0, 1, 0), ('q', 0, 0, 0, 0, 1),
            ('ratio_low', 0, 0, 0, 2, -1), ('ratio_high', 0, 0, 0, -1, 2)]
    la, ha, lb, hb = (2, 1, 1, 2) if sign == 1 else (1, 2, 2, 1)
    rows += [('A1', 0, 1, 0, -la, 0), ('A0', 1, -1, 0, -ha, 0),
             ('H1', 0, 0, 1, 0, -lb), ('H0', 1, 0, -1, 0, -hb)]
    if index < 100:
        rows += [('hard0', -1, 3, 1, -sign, 0),
                 ('hard1', 3, -6, -1, 2 * sign, -sign),
                 ('hard2', 3, -4, -3, 0, -sign), ('rho_half', -1, 0, 2, 0, 0)]
    else:
        rows += [('hard0', -2, 4, 1, 0, sign),
                 ('hard1', -4, 6, 3, -2 * sign, sign),
                 ('hard2', 2, -3, 0, sign, 0),
                 ('hard3', 2, -2, -1, 0, 0), ('rho_half', 1, 0, -2, 0, 0)]
    if index in (78, 218):
        rows += [('triangle', 1, -1, -1, 0, -sign),
                 ('soft_fibre', -2 if index == 78 else -1, 1, 3, 0, sign)]
    else:
        rows += [('triangle', -1, 1, 1, 0, sign),
                 ('soft_fibre', 3 if index == 79 else 2, -1, -3, 0, -sign)]
    return [(name, tuple(map(F, row))) for name, *row in rows]


def domain(index, sign):
    rows = inequalities(index, sign)
    vertices = set()
    for selected in combinations(rows, 4):
        point = solve([row[1][1:] for row in selected], [-row[1][0] for row in selected])
        if point is not None and all(row[0] + sum(x * y for x, y in zip(row[1:], point)) >= 0
                                     for _, row in rows):
            vertices.add(point)
    vertices = sorted(vertices)

    @lru_cache(None)
    def dimension(face):
        first = vertices[face[0]]
        return rank([[x - y for x, y in zip(vertices[i], first)] for i in face[1:]])

    facets = []
    for name, row in rows:
        face = tuple(i for i, point in enumerate(vertices)
                     if row[0] + sum(x * y for x, y in zip(row[1:], point)) == 0)
        if face and dimension(face) == 3 and face not in [x[1] for x in facets]:
            facets.append((name, face))

    @lru_cache(None)
    def triangulate(face):
        d = dimension(face)
        if d == 0:
            return (face,)
        apex = face[0]
        boundaries = set()
        for _, facet in facets:
            common = tuple(sorted(set(face) & set(facet)))
            if common and dimension(common) == d - 1:
                boundaries.add(common)
        out = []
        for boundary in sorted(boundaries):
            if apex not in boundary:
                out += [tuple(sorted((apex,) + simplex)) for simplex in triangulate(boundary)]
        assert out and all(len(simplex) == d + 1 and dimension(simplex) == d for simplex in out)
        return tuple(sorted(set(out)))

    return {'index': index, 'sign': sign, 'inequalities': rows, 'vertices': vertices,
            'facets': facets, 'simplices': triangulate(tuple(range(len(vertices))))}
