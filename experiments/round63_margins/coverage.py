"""Independent exact convex-polytope coverage audit.

No vertex enumerator or triangulation constructor is imported. The algorithm
uses complete intersections and recursive positive oriented boundary chains,
as in the archived round39 coverage audit, with local linear algebra here.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations


def rank(rows):
    rows = [list(map(F, row)) for row in rows]
    if not rows:
        return 0
    count = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(count, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[count], rows[pivot] = rows[pivot], rows[count]
        value = rows[count][column]
        rows[count] = [x / value for x in rows[count]]
        for i in range(count + 1, len(rows)):
            value = rows[i][column]
            rows[i] = [x - value * y for x, y in zip(rows[i], rows[count])]
        count += 1
        if count == len(rows):
            break
    return count


def determinant(rows):
    rows = [list(map(F, row)) for row in rows]
    result = F(1)
    for column in range(len(rows)):
        pivot = next((i for i in range(column, len(rows)) if rows[i][column]), None)
        if pivot is None:
            return F(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            result = -result
        value = rows[column][column]
        result *= value
        for i in range(column + 1, len(rows)):
            scale = rows[i][column] / value
            for j in range(column + 1, len(rows)):
                rows[i][j] -= scale * rows[column][j]
    return result


def intersection(rows):
    table = [list(map(F, row[1:])) + [-F(row[0])] for row in rows]
    for column in range(4):
        pivot = next((i for i in range(column, 4) if table[i][column]), None)
        if pivot is None:
            return None
        table[column], table[pivot] = table[pivot], table[column]
        value = table[column][column]
        table[column] = [x / value for x in table[column]]
        for i in range(4):
            if i != column:
                scale = table[i][column]
                table[i] = [x - scale * y for x, y in zip(table[i], table[column])]
    return tuple(row[-1] for row in table)


def expected_inequalities(index, sign):
    """Necessary margin combinations derived in uniform_obstruction.md."""
    la, ha, lb, hb = (2, 1, 1, 2) if sign == 1 else (1, 2, 2, 1)
    rows = [('p', (0, 0, 0, 1, 0)), ('q', (0, 0, 0, 0, 1)),
            ('ratio_low', (0, 0, 0, 2, -1)), ('ratio_high', (0, 0, 0, -1, 2)),
            ('A1', (0, 1, 0, -la, 0)), ('A0', (1, -1, 0, -ha, 0)),
            ('H1', (0, 0, 1, 0, -lb)), ('H0', (1, 0, -1, 0, -hb))]
    if index < 100:
        assert index in (78, 79)
        rows.extend([('hard0', (-1, 3, 1, -sign, 0)),
                     ('hard1', (3, -6, -1, 2 * sign, -sign)),
                     ('hard2', (3, -4, -3, 0, -sign)),
                     ('rho_half', (-1, 0, 2, 0, 0))])
    else:
        assert index in (218, 219)
        rows.extend([('hard0', (-2, 4, 1, 0, sign)),
                     ('hard1', (-4, 6, 3, -2 * sign, sign)),
                     ('hard2', (2, -3, 0, sign, 0)), ('hard3', (2, -2, -1, 0, 0)),
                     ('rho_half', (1, 0, -2, 0, 0))])
    if index in (78, 218):
        rows.extend([('triangle', (1, -1, -1, 0, -sign)),
                     ('soft_fibre', (-2 if index == 78 else -1, 1, 3, 0, sign))])
    else:
        rows.extend([('triangle', (-1, 1, 1, 0, sign)),
                     ('soft_fibre', (3 if index == 79 else 2, -1, -3, 0, -sign))])
    return [(name, tuple(map(F, row))) for name, row in rows]


def verify(data, extra_rows=()):
    index, sign = data['index'], data['sign']
    assert sign in (-1, 1)
    expected = expected_inequalities(index, sign)
    if extra_rows:
        allowed = [('r_ge_four', tuple(map(F, (1, 0, 0, 0, -4))))]
        normalized = [(name, tuple(map(F, row))) for name, row in extra_rows]
        assert index == 78 and sign == -1 and normalized == allowed
        expected += allowed
    assert data['inequalities'] == expected
    inequalities = [row for _, row in data['inequalities']]
    vertices = [tuple(map(F, point)) for point in data['vertices']]
    assert len(vertices) == len(set(vertices))

    def value(row, point):
        return row[0] + sum(x * y for x, y in zip(row[1:], point))

    # Population inequalities imply 0<=alpha,rho<=1 and 0<=p,q<=1/3.
    found = set()
    for rows in combinations(inequalities, 4):
        point = intersection(rows)
        if point is not None and all(value(row, point) >= 0 for row in inequalities):
            found.add(point)
    assert found == set(vertices), 'incomplete or incorrect vertex set'

    def dimension(face):
        base = vertices[face[0]]
        return rank([[x - y for x, y in zip(vertices[i], base)] for i in face[1:]])

    complete = tuple(range(len(vertices)))
    assert dimension(complete) == 4
    facets = set()
    for row in inequalities:
        face = tuple(i for i, point in enumerate(vertices) if value(row, point) == 0)
        if face and dimension(face) == 3:
            facets.add(face)
    assert facets == {tuple(face) for _, face in data['facets']}
    stats = {'faces_checked': 0, 'simplex_chains_checked': 0}
    seen = set()

    def face_check(face, simplices):
        face = tuple(sorted(face))
        simplices = tuple(sorted(tuple(sorted(cell)) for cell in simplices))
        key = face, simplices
        if key in seen:
            return
        seen.add(key)
        stats['faces_checked'] += 1
        stats['simplex_chains_checked'] += len(simplices)
        dimension_here = dimension(face)
        assert simplices and len(simplices) == len(set(simplices))
        assert all(len(cell) == dimension_here + 1 and set(cell) <= set(face)
                   and dimension(cell) == dimension_here for cell in simplices)
        if dimension_here == 0:
            assert simplices == (face,)
            return
        axes = next(axes for axes in combinations(range(4), dimension_here)
                    if rank([[vertices[i][j] - vertices[face[0]][j] for j in axes]
                             for i in face[1:]]) == dimension_here)
        boundary = defaultdict(int)
        for cell in simplices:
            det = determinant([[vertices[i][j] - vertices[cell[0]][j] for j in axes]
                               for i in cell[1:]])
            assert det
            orientation = 1 if det > 0 else -1
            for omitted in range(dimension_here + 1):
                boundary[cell[:omitted] + cell[omitted + 1:]] += orientation * (-1) ** omitted
        boundary = {cell: weight for cell, weight in boundary.items() if weight}
        assert all(abs(weight) == 1 for weight in boundary.values())
        subfacets = set()
        for row in inequalities:
            subface = tuple(i for i in face if value(row, vertices[i]) == 0)
            if subface and dimension(subface) == dimension_here - 1:
                subfacets.add(subface)
        groups = {subface: [] for subface in subfacets}
        for cell in boundary:
            containing = [subface for subface in subfacets if set(cell) <= set(subface)]
            assert len(containing) == 1, 'internal boundary or ambiguous boundary facet'
            groups[containing[0]].append(cell)
        assert groups and all(groups.values()), 'missing convex boundary facet'
        for subface, cells in groups.items():
            face_check(subface, cells)

    face_check(complete, data['simplices'])
    return {'vertices': len(vertices), 'facets': len(facets),
            'four_simplices': len(data['simplices']), **stats}
