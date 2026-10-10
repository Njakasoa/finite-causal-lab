"""Independent rational checks of Laplacian energies and boundary obstructions.

No builder, numerical solver or research kernel is imported.  The asymptotic
interpretation remains conditional on the separately reviewed analytical proofs.
"""

import argparse
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


COMMON = set('id m T r k c beta variance cells margins layer_degrees delta '
             'delta_squared_norm laplacian components maximizing_tangent '
             'stationarity phi'.split())
EXPECTED = {
    'binary_T3': (2, 3, 1, F(9, 320)),
    'binary_T4': (2, 4, 1, F(1, 128)),
    'ternary_T3_r1': (3, 3, 1, F(1, 81)),
    'binary_T4_disconnected_compatible': (2, 4, 1, F(1, 128)),
    'direct_sum_boundary_warning': (4, 3, 2, F(27, 640)),
}
SCOPE = 'exact quadratic controls, not finite-q spectral optimality certificates'
NORMALIZATION = 'Phi=-c*delta.h/T-m*h.L_B.h/(2*T^2), with tangent sums zero in every mode'
DEPENDENCIES = [
    'eventual_integer_structure.md', 'eventual_layer_counterexamples.md',
    'binary_three_round_construction.md', 'binary_four_round_global.md',
    'the proposed general variational limit for the ternary asymptotic optimum',
]
LIMITATIONS = [
    'quadratic stationarity is exact and sufficient since L_B is positive semidefinite',
    'the ternary sharp constant uses the general variational limit and dense regularization',
    'a boundary Phi value need not equal the asymptotic gap of every realizing sequence',
    'no external originality assessment or compiled formalization is claimed',
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def exact_json(value):
    require(type(value) in (dict, list, str, int), 'nonexact JSON type')
    if type(value) is dict:
        require(all(type(key) is str for key in value), 'nonstring JSON key')
        for child in value.values():
            exact_json(child)
    elif type(value) is list:
        for child in value:
            exact_json(child)


def fields(value, names):
    require(type(value) is dict and set(value) == set(names), 'incorrect fields')


def fraction(value):
    require(type(value) is str, 'fraction must be a string')
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('invalid fraction') from None
    require(str(result) == value, 'noncanonical fraction')
    return result


def vector(value, size):
    require(type(value) is list and len(value) == size, 'vector size')
    return [fraction(x) for x in value]


def matrix(value, rows, columns):
    require(type(value) is list and len(value) == rows, 'matrix size')
    return [vector(row, columns) for row in value]


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


def tangent(x, m, T):
    require(all(sum(x[t*m:(t+1)*m]) == 0 for t in range(T)), 'not tangent')


def cell_map(rows, m, T, integer=False):
    result = {}
    key = 'multiplicity' if integer else 'weight'
    require(type(rows) is list and rows, 'empty cells')
    for row in rows:
        fields(row, ('states', key))
        states = row['states']
        require(type(states) is list and len(states) == T, 'cell size')
        require(all(type(i) is int and 0 <= i < m for i in states), 'state outside memory')
        states = tuple(states)
        require(states not in result, 'duplicate cell')
        value = row[key]
        if integer:
            require(type(value) is int, 'integer multiplicity required')
        else:
            value = fraction(value)
        require(value > 0, 'nonpositive weight')
        result[states] = value
    return result


def geometry(m, T, r, cells):
    k = T*r//m
    degrees = [[[F(0) for _ in range(m)] for _ in range(T)] for _ in range(2)]
    for cell, weight in cells.items():
        j = sum(i >= m-r for i in cell)
        require(j in (k, k+1), 'cell outside central layers')
        for t, i in enumerate(cell):
            degrees[j-k][t][i] += weight
    margins = [[sum(degrees[j][t][i] for j in range(2)) for i in range(m)] for t in range(T)]
    # Pair marginals give the off-diagonal entries, rather than trusting
    # an archived matrix or importing the generator's edge construction.
    size = m*T
    lap = [[F(0) for _ in range(size)] for _ in range(size)]
    for v in range(size):
        t, i = divmod(v, m)
        lap[v][v] = (T-1)*margins[t][i]
        for w in range(size):
            u, j = divmod(w, m)
            if t != u:
                lap[v][w] = -sum(weight for cell, weight in cells.items() if cell[t] == i and cell[u] == j)
    remaining, components = set(range(size)), []
    while remaining:
        component = {min(remaining)}
        while True:
            expanded = component | {w for v in component for w in remaining if lap[v][w] < 0}
            if expanded == component:
                break
            component = expanded
        components.append(sorted(component))
        remaining -= component
    return margins, degrees, lap, components


def parameters(m, T, r):
    alpha = F(r, m)
    k = T*r//m
    beta = T*alpha-k
    variance = T*T*alpha*(1-alpha)-beta*(1-beta)
    return k, beta, variance, T*alpha*(1-alpha)/variance


def check_polytope(m, T, r, margins, degrees):
    require(margins == [[1]*m for _ in range(T)], 'limit margins')
    k, _, _, _ = parameters(m, T, r)
    slope = m-(T*r-k*m)
    for t in range(T):
        for i in range(m):
            lower = F(k*slope, T*r) if i >= m-r else F((T-k)*slope, T*(m-r))
            require(degrees[0][t][i] == lower and degrees[1][t][i] == 1-lower,
                    'incorrect separate layer limit degrees')


def check_seed(seed, m, T, r, delta):
    fields(seed, 'q cells margins lower_layer_degrees centered_degrees'.split())
    q = seed['q']
    require(type(q) is int and q >= 1, 'seed parameter')
    cells = cell_map(seed['cells'], m, T, integer=True)
    margins, degrees, _, _ = geometry(m, T, r, cells)
    require(sum(cells.values()) == m*q+r, 'seed mass')
    require(margins == seed['margins'] == [[q]*(m-r)+[q+1]*r for _ in range(T)], 'seed margins')
    require(degrees[0] == seed['lower_layer_degrees'], 'seed layer degrees')
    k = T*r//m
    a = (k+1)*(m*q+r)-T*r*(q+1)
    actual = [degrees[0][t][i] - (F(k*a, T*r) if i >= m-r else F((T-k)*a, T*(m-r)))
              for t in range(T) for i in range(m)]
    require(vector(seed['centered_degrees'], m*T) == actual == delta, 'seed centered profile')


def check_patterns(coverage):
    fields(coverage, 'allowed_cells multiset_size patterns squared_norm_counts minimum_squared_norm'.split())
    allowed = [cell for cell in product(range(3), repeat=3) if cell.count(2) == 2]
    require(coverage['allowed_cells'] == [list(cell) for cell in allowed], 'upper allowed cells')
    require(coverage['multiset_size'] == 2, 'upper multiset mass')
    # Independently enumerate occupation vectors, including repeated cells.
    expected = {}
    for occupation in product(range(3), repeat=len(allowed)):
        if sum(occupation) != 2:
            continue
        indices = tuple(i for i, count in enumerate(occupation) for _ in range(count))
        degrees = [[sum(count for cell, count in zip(allowed, occupation) if cell[t] == i)
                    for i in range(3)] for t in range(3)]
        delta = [F(4 if i == 2 else 1, 3)-degrees[t][i] for t in range(3) for i in range(3)]
        expected[indices] = (degrees, delta, dot(delta, delta))
    seen, counts = set(), {}
    require(type(coverage['patterns']) is list, 'patterns type')
    for row in coverage['patterns']:
        fields(row, 'cell_indices upper_degrees delta squared_norm'.split())
        raw_indices = row['cell_indices']
        require(type(raw_indices) is list and len(raw_indices) == 2
                and all(type(i) is int and 0 <= i < len(allowed) for i in raw_indices),
                'invalid pattern indices')
        indices = tuple(raw_indices)
        require(indices in expected and indices not in seen, 'duplicate or invalid pattern')
        seen.add(indices)
        degrees, delta, squared = expected[indices]
        require(row['upper_degrees'] == degrees, 'upper pattern degrees')
        require(vector(row['delta'], 9) == delta, 'upper pattern profile')
        require(fraction(row['squared_norm']) == squared, 'upper pattern norm')
        counts[str(squared)] = counts.get(str(squared), 0)+1
    require(seen == set(expected) and len(seen) == 21, 'incomplete upper pattern coverage')
    require(coverage['squared_norm_counts'] == counts == {'2': 12, '4': 3, '6': 6}, 'upper norm counts')
    require(fraction(coverage['minimum_squared_norm']) == min(x[2] for x in expected.values()) == 2,
            'upper minimum norm')
    return len(seen)


def check_finite(model):
    require(type(model) is dict, 'control must be an object')
    id_ = model.get('id')
    require(type(id_) is str and id_ in EXPECTED, 'unknown finite control')
    extra = set()
    if id_ in ('binary_T3', 'binary_T4'):
        extra = {'q_classes'}
    elif id_ == 'ternary_T3_r1':
        extra = {'seed', 'universal_lower_bound', 'upper_pattern_coverage'}
    elif id_ == 'direct_sum_boundary_warning':
        extra = {'actual_sequence_limit', 'actual_limit_dependency'}
    fields(model, COMMON | extra)
    m, T, r, target = EXPECTED[id_]
    require((model['m'], model['T'], model['r']) == (m, T, r), 'control parameters')
    k, beta, variance, c = parameters(m, T, r)
    require(model['k'] == k and fraction(model['beta']) == beta, 'layer parameters')
    require(fraction(model['variance']) == variance and fraction(model['c']) == c, 'Taylor parameters')
    cells = cell_map(model['cells'], m, T)
    margins, degrees, lap, components = geometry(m, T, r, cells)
    check_polytope(m, T, r, margins, degrees)
    require(matrix(model['margins'], T, m) == margins, 'archived margins')
    require(type(model['layer_degrees']) is list and len(model['layer_degrees']) == 2, 'layer shape')
    require([matrix(x, T, m) for x in model['layer_degrees']] == degrees, 'archived layer degrees')
    size = m*T
    require(matrix(model['laplacian'], size, size) == lap, 'archived Laplacian')
    require(model['components'] == components, 'archived components')
    delta, h = vector(model['delta'], size), vector(model['maximizing_tangent'], size)
    tangent(delta, m, T)
    require(sum(delta[t*m+i] for t in range(T) for i in range(m-r, m)) == 0,
            'high group centered sum')
    tangent(h, m, T)
    squared = dot(delta, delta)
    require(fraction(model['delta_squared_norm']) == squared, 'profile norm')
    lh = [dot(row, h) for row in lap]
    residual = [-c*d/T-F(m, T*T)*v for d, v in zip(delta, lh)]
    require(vector(model['stationarity'], size) == residual == [0]*size, 'nonstationary quadratic witness')
    phi = -c*dot(delta, h)/T-F(m, 2*T*T)*dot(h, lh)
    require(fraction(model['phi']) == phi == target, 'quadratic value')
    require(phi >= c*c*squared/(2*m*T), 'universal coercive bound')
    if 'q_classes' in extra:
        expected_classes = ({'modulus': 3, 'same_delta': [2], 'opposite_delta': [0], 'exact_relaxation': [1]}
                            if T == 3 else {'modulus': 1, 'same_delta': [0], 'opposite_delta': [], 'exact_relaxation': []})
        require(model['q_classes'] == expected_classes, 'arithmetic classes')
        modulus = expected_classes['modulus']
        for name, sign in (('same_delta', 1), ('opposite_delta', -1)):
            for residue in expected_classes[name]:
                q = residue + 2*m*T*modulus
                a = (k+1)*(m*q+r)-T*r*(q+1)
                for t in range(T):
                    for i in range(m):
                        reference = F(k*a, T*r) if i >= m-r else F((T-k)*a, T*(m-r))
                        require((reference+sign*delta[t*m+i]).denominator == 1,
                                'profile outside class integer lattice')
    patterns = 0
    if id_ == 'ternary_T3_r1':
        check_seed(model['seed'], m, T, r, delta)
        patterns = check_patterns(model['upper_pattern_coverage'])
        require(squared == 2 and fraction(model['universal_lower_bound']) == c*c*squared/(2*m*T) == phi,
                'sharp ternary lower bound')
    if id_ == 'direct_sum_boundary_warning':
        require(all(value.denominator == 1 for value in delta), 'direct sum profile integer lattice')
        require(len(components) == 2 and all(len(comp) == 6 for comp in components), 'direct sum components')
        require(all(delta[v] == 0 for v in components[0]), 'first component not exact')
        require(fraction(model['actual_sequence_limit']) == 2*phi == F(27, 320), 'direct sum maximum')
        require(model['actual_limit_dependency'] ==
                'maximum of direct-sum component norms; connected binary T3 Taylor expansion',
                'analytical dependency changed')
    return id_, str(phi), patterns


def check_divergent(model):
    fields(model, 'id m T r cells delta ray_direction laplacian laplacian_times_ray positive_linear_slope seed claim'.split())
    require(model['id'] == 'binary_T4_disconnected_incompatible', 'divergent id')
    m, T, r = model['m'], model['T'], model['r']
    require((m, T, r) == (2, 4, 1), 'divergent parameters')
    margins, degrees, lap, _ = geometry(m, T, r, cell_map(model['cells'], m, T))
    check_polytope(m, T, r, margins, degrees)
    require(matrix(model['laplacian'], 8, 8) == lap, 'divergent Laplacian')
    delta, ray = vector(model['delta'], 8), vector(model['ray_direction'], 8)
    tangent(delta, m, T)
    tangent(ray, m, T)
    lr = [dot(row, ray) for row in lap]
    require(vector(model['laplacian_times_ray'], 8) == lr == [0]*8, 'ray outside kernel')
    slope = -F(1, 4)*dot(delta, ray)/T
    require(fraction(model['positive_linear_slope']) == slope and slope > 0, 'nonpositive ray slope')
    check_seed(model['seed'], m, T, r, delta)
    require(model['claim'] == 'Phi is infinite; the seeded sequence has q^3 norm gap tending to infinity',
            'divergent scope changed')


def verify(document):
    exact_json(document)
    fields(document, 'schema_version scope normalization primary_controls finite_boundary_controls divergent_boundary_control analytical_dependencies limitations'.split())
    require(document['schema_version'] == 1 and document['scope'] == SCOPE, 'scope or version')
    require(document['normalization'] == NORMALIZATION, 'normalization changed')
    require(document['analytical_dependencies'] == DEPENDENCIES and document['limitations'] == LIMITATIONS,
            'analytical scope changed')
    require(type(document['primary_controls']) is list and type(document['finite_boundary_controls']) is list,
            'control lists')
    require(all(type(x) is dict for x in document['primary_controls']+document['finite_boundary_controls']),
            'control must be an object')
    primary_ids = [x.get('id') for x in document['primary_controls']]
    boundary_ids = [x.get('id') for x in document['finite_boundary_controls']]
    require(primary_ids == ['binary_T3', 'binary_T4', 'ternary_T3_r1'], 'primary coverage')
    require(boundary_ids == ['binary_T4_disconnected_compatible', 'direct_sum_boundary_warning'], 'boundary coverage')
    results = [check_finite(row) for row in document['primary_controls']+document['finite_boundary_controls']]
    check_divergent(document['divergent_boundary_control'])
    return {'verified': True, 'finite_controls': len(results), 'primary_controls': 3,
            'divergent_controls': 1, 'upper_patterns': sum(row[2] for row in results),
            'primary_constants': {id_: value for id_, value, _ in results[:3]},
            'scope': 'Exact quadratic identities and finite coverage; asymptotic interpretations depend on analytical proofs.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    arguments = parser.parse_args()
    print(json.dumps(verify(json.loads(arguments.certificate.read_text())), indent=2, sort_keys=True))
