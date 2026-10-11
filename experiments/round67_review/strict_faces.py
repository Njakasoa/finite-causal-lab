"""Bernstein strictness with two explicitly justified arithmetic exceptions."""
from fractions import Fraction as F
from math import gcd

NONINTEGER = (F(18, 35), F(3, 14), F(9, 35), F(3, 14))
NONCP = (F(1, 2), F(1, 4), F(1, 4), F(1, 4))


def arithmetic_exception(point, index, sign):
    point = tuple(map(F, point))
    if (index, sign) != (56, 1):
        return None
    if point == NONINTEGER:
        l, r = 1 / point[2], 1 / point[3]
        assert l.denominator > 1 and r.denominator > 1
        return {'kind': 'noninteger_sizes', 'l': str(l), 'r': str(r)}
    if point == NONCP:
        l, r = 1 / point[2], 1 / point[3]
        a0, b0 = point[0] * l, point[1] * r
        assert all(x.denominator == 1 for x in (l, r, a0, b0))
        l, r, a0, b0 = map(int, (l, r, a0, b0))
        c = 2 * l - r
        coefficient, rhs, modulus = 2 * c, 2 * r + 3 * a0 - sign, 3 * l
        divisor = gcd(coefficient, modulus)
        assert rhs % divisor
        return {'kind': 'impossible_CP_congruence', 'profile': [l, r, a0, b0, sign],
                'coefficient': coefficient, 'rhs': rhs, 'modulus': modulus,
                'gcd': divisor}
    return None


def verify(coefficients, vertices, degree, index, sign):
    """At a fixed v endpoint, retain tau-index0 anchors on each profile face.

    Their factor (1-tau)^a_degree stays positive for tau<1.  A face with
    no such anchor must be physically empty or consist of a single EXACT
    arithmetic-exception point. Convex hulls of distinct excluded points
    are deliberately not accepted.
    """
    assert all(value >= 0 for value in coefficients.values())
    supports = {frozenset(i for i, n in enumerate((degree - sum(k[:4]),) + k[:4]) if n)
                for k, value in coefficients.items() if value > 0 and k[4] == 0}
    excluded = []
    for mask in range(1, 32):
        face = frozenset(i for i in range(5) if mask >> i & 1)
        if any(s <= face for s in supports):
            continue
        zeros = [name for name, row in (('p', (0, 0, 1, 0)), ('q', (0, 0, 0, 1)),
                                        ('h', (0, 0, 2, -1)), ('c', (0, 0, -1, 2)))
                 if all(sum(x * y for x, y in zip(row, vertices[i])) == 0 for i in face)]
        record = {'face': sorted(face)}
        if zeros:
            record['physical_zero_coordinates'] = zeros
        else:
            points = {tuple(vertices[i]) for i in face}
            assert len(points) == 1, ('unresolved face of distinct profiles', index, sign, sorted(face))
            point = next(iter(points))
            exception = arithmetic_exception(point, index, sign)
            assert exception, ('unresolved strictness face', index, sign, sorted(face), point)
            record.update(point=list(map(str, point)), arithmetic_exception=exception)
        excluded.append(record)
    return excluded
