"""Independent vertex and positive oriented-chain coverage audit."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from .inventory import rref


def rank(rows):
    return len(rref(rows)[1]) if rows else 0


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


def vertices(rows):
    found = set()
    for chosen in combinations(rows, 4):
        point = intersection(chosen)
        if point is not None and all(value(row, point) >= 0 for row in rows):
            found.add(point)
    return found


def value(row, point):
    return row[0] + sum(x * y for x, y in zip(row[1:], point))


def verify(data, independent_rows):
    root_rows = [tuple(map(F, row)) for row in data['inequalities']]
    points = [tuple(map(F, point)) for point in data['vertices']]
    # Both systems include populations, hence are bounded inside
    # [0,1]^2 x [0,1/3]^2. Equality of their complete vertex sets is sufficient.
    assert vertices(independent_rows) == vertices(root_rows) == set(points)
    assert len(points) == len(set(points)) and points

    def dimension(face):
        base = points[face[0]]
        return rank([[x - y for x, y in zip(points[i], base)] for i in face[1:]])

    complete = tuple(range(len(points)))
    assert dimension(complete) == data['dimension']
    facets = set()
    for row in root_rows:
        face = tuple(i for i, point in enumerate(points) if value(row, point) == 0)
        if face and dimension(face) == data['dimension'] - 1:
            facets.add(face)
    assert facets == {tuple(face) for face in data['facets']}
    stats = {'convex_faces': 0, 'simplex_chains': 0}
    seen = set()

    def check_face(face, simplices):
        face = tuple(sorted(face))
        simplices = tuple(sorted(tuple(sorted(cell)) for cell in simplices))
        key = face, simplices
        if key in seen:
            return
        seen.add(key)
        stats['convex_faces'] += 1
        stats['simplex_chains'] += len(simplices)
        dim = dimension(face)
        assert simplices and len(simplices) == len(set(simplices))
        assert all(len(cell) == dim + 1 and set(cell) <= set(face)
                   and dimension(cell) == dim for cell in simplices)
        if dim == 0:
            assert simplices == (face,)
            return
        axes = next(axes for axes in combinations(range(4), dim)
                    if rank([[points[i][j] - points[face[0]][j] for j in axes]
                             for i in face[1:]]) == dim)
        boundary = defaultdict(int)
        for cell in simplices:
            det = determinant([[points[i][j] - points[cell[0]][j] for j in axes]
                               for i in cell[1:]])
            assert det
            orientation = 1 if det > 0 else -1
            for omitted in range(dim + 1):
                boundary[cell[:omitted] + cell[omitted + 1:]] += orientation * (-1) ** omitted
        boundary = {cell: weight for cell, weight in boundary.items() if weight}
        assert all(abs(weight) == 1 for weight in boundary.values())
        subfacets = set()
        for row in root_rows:
            subface = tuple(i for i in face if value(row, points[i]) == 0)
            if subface and dimension(subface) == dim - 1:
                subfacets.add(subface)
        groups = {subface: [] for subface in subfacets}
        for cell in boundary:
            containing = [subface for subface in subfacets if set(cell) <= set(subface)]
            assert len(containing) == 1
            groups[containing[0]].append(cell)
        assert groups and all(groups.values())
        for subface, cells in groups.items():
            check_face(subface, cells)

    check_face(complete, data['simplices'])
    return {'vertices': len(points), 'dimension': data['dimension'],
            'facets': len(facets), 'simplices': len(data['simplices']), **stats}
