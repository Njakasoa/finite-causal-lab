"""Independent exact validation of commensurate calendar constructions.

This checks finite combinatorial witnesses and quadratic identities.  The
asymptotic optimum and recovery by dense regularization remain analytical.
"""

import argparse
from fractions import Fraction as F
import json
from math import gcd
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from certificates.integer_gap_limits import (
    cell_map, exact_json, fields, fraction, matrix, require,
)


MODEL_FIELDS = set('id m T r g M R d k rho D f q0 t t0 j parity_branch offsets '
                   'high_states negative_states delta dominant_cells dominant_margins '
                   'dominant_high_counts dominant_negative_counts intersections intersection_sum '
                   'lower upper laplacian_delta delta_squared_norm phi_value predicted_gap_constant'.split())
SCOPE = 'commensurate_integer_gap_construction'
CLAIM = 'finite combinatorial certificates; asymptotic optimality uses CG and IV regularization'


def integer_list(value, size, limit):
    require(type(value) is list and len(value) == size, 'integer list size')
    require(all(type(i) is int and 0 <= i < limit for i in value), 'integer list range')
    require(len(set(value)) == size, 'duplicate state')
    return value


def degrees(cells, m, T):
    result = [[0]*m for _ in range(T)]
    for cell, count in cells.items():
        for mode, state in enumerate(cell):
            result[mode][state] += count
    return result


def check_layer(layer, m, T, high, expected_mass, expected_degree, high_count):
    fields(layer, 'mass cells degrees high_counts_by_mode'.split())
    cells = cell_map(layer['cells'], m, T, integer=True)
    mass = sum(cells.values())
    require(layer['mass'] == mass == expected_mass, 'seed layer mass')
    require(all(sum(state in high for state in cell) == high_count for cell in cells), 'seed cell layer')
    actual = degrees(cells, m, T)
    require(layer['degrees'] == actual == expected_degree, 'seed prescribed degrees')
    counts = [sum(row[state] for state in high) for row in actual]
    require(layer['high_counts_by_mode'] == counts, 'seed high counts')
    return len(cells)


def check_model(model):
    fields(model, MODEL_FIELDS)
    require(type(model['id']) is str and model['id'], 'model id')
    m, T, r = (model[key] for key in ('m', 'T', 'r'))
    require(all(type(x) is int for x in (m, T, r)) and m >= 2 and T >= 2 and 0 < r < m,
            'model parameters')
    require(T*r % m == 0, 'noncommensurate parameters')
    g, k = gcd(m, r), T*r//m
    M, R = m//g, r//g
    d = T//M
    rho = F(k*(T-k-1), T)
    D = rho.numerator//rho.denominator
    f = rho-D
    q0 = D+1
    t, tau, j = m*f, M*f, T*f
    require(all(x.denominator == 1 for x in (t, tau, j)), 'fractional counts')
    t, tau, j = int(t), int(tau), int(j)
    derived = dict(g=g, M=M, R=R, d=d, k=k, D=D, q0=q0, t=t, t0=tau, j=j)
    require(all(type(model[key]) is int and model[key] == value for key, value in derived.items()),
            'derived integer parameters')
    require(fraction(model['rho']) == rho and fraction(model['f']) == f, 'fractional parameters')
    require(k < F(T*r*(q0+1), m*q0+r) < k+1, 'seed not in stabilized regime')
    branch = ('exact_f_zero' if not f else 'odd_M' if M % 2 else
              'even_M_even_t0' if tau % 2 == 0 else 'even_M_odd_t0')
    require(model['parity_branch'] == branch, 'parity branch')
    alternating = M % 2 == 0 and tau % 2 == 1
    require(not alternating or d % 2 == 0, 'parity obstruction')
    offsets = [b % 2 if alternating else 0 for b in range(d)]
    require(model['offsets'] == offsets, 'parity offsets')
    high = integer_list(model['high_states'], r, m)
    require(high == [c*M+a for c in range(g) for a in range(R)], 'high designation')
    high = set(high)
    require(type(model['negative_states']) is list and len(model['negative_states']) == T, 'negative groups shape')
    negative = [set(integer_list(row, t, m)) for row in model['negative_states']]
    for mode, marked in enumerate(negative):
        b, h = divmod(mode, M)
        expected = {c*M+(a+2*h+offsets[b]) % M for c in range(g) for a in range(tau)}
        require(marked == expected, 'cyclic negative group')
    intersections = [len(high & marked) for marked in negative]
    require(model['intersections'] == intersections, 'intersections')
    require(model['intersection_sum'] == sum(intersections) == T*r*f, 'intersection balance')
    delta = matrix(model['delta'], T, m)
    expected_delta = [[f-int(state in marked) for state in range(m)] for marked in negative]
    require(delta == expected_delta and all(sum(row) == 0 for row in delta), 'minimal centered profile')
    cells = cell_map(model['dominant_cells'], m, T, integer=True)
    margins = degrees(cells, m, T)
    require(model['dominant_margins'] == margins == [[1]*m for _ in range(T)], 'dominant margins')
    highs = [sum(state in high for state in cell) for cell in cells]
    negatives = [sum(state in negative[mode] for mode, state in enumerate(cell)) for cell in cells]
    require(model['dominant_high_counts'] == highs and all(value == k for value in highs), 'dominant high count')
    require(model['dominant_negative_counts'] == negatives and all(value == j for value in negatives),
            'dominant negative count')
    # Incidence identity Lx=T*degree*x-sum_e weight*sum_e x, without
    # reconstructing or trusting a stored Laplacian matrix.
    ld = [[F(0) for _ in range(m)] for _ in range(T)]
    for cell, count in cells.items():
        edge_sum = sum(delta[mode][state] for mode, state in enumerate(cell))
        require(edge_sum == 0, 'nonzero edge profile sum')
        for mode, state in enumerate(cell):
            ld[mode][state] += count*(T*delta[mode][state]-edge_sum)
    require(matrix(model['laplacian_delta'], T, m) == ld
            == [[T*x for x in row] for row in delta], 'Laplacian eigenvector identity')
    squared = sum(x*x for row in delta for x in row)
    require(fraction(model['delta_squared_norm']) == squared == T*m*f*(1-f), 'minimal squared norm')
    constant = f*(1-f)/(2*T*T)
    require(fraction(model['phi_value']) == squared/(2*m*T**3) == constant, 'quadratic energy')
    require(fraction(model['predicted_gap_constant']) == constant, 'gap coefficient')
    lower_degree = [[q0-D-int(state in marked) for state in range(m)] for marked in negative]
    upper_degree = [[D+int(state in high)+int(state in marked) for state in range(m)] for marked in negative]
    lower_count = check_layer(model['lower'], m, T, high, m*(q0-rho), lower_degree, k)
    upper_count = check_layer(model['upper'], m, T, high, r*(T-k), upper_degree, k+1)
    require(all(lower_degree[mode][state]+upper_degree[mode][state] == q0+int(state in high)
                for mode in range(T) for state in range(m)), 'combined seed margins')
    require([[F(value)-(q0-rho) for value in row] for row in lower_degree] == delta, 'seed profile')
    return {'id': model['id'], 'parameters': [m, T, r], 'branch': branch,
            'constant': str(constant), 'dominant_cells': len(cells),
            'seed_cells': lower_count+upper_count}


def verify(document):
    exact_json(document)
    fields(document, 'schema_version scope claim models'.split())
    require(document['schema_version'] == 1 and document['scope'] == SCOPE and document['claim'] == CLAIM,
            'scope or schema')
    require(type(document['models']) is list and document['models'], 'models required')
    results = [check_model(model) for model in document['models']]
    require(len({row['id'] for row in results}) == len(results), 'duplicate model id')
    require(len({tuple(row['parameters']) for row in results}) == len(results), 'duplicate parameters')
    branches = {}
    for row in results:
        branches[row['branch']] = branches.get(row['branch'], 0)+1
    return {'verified': True, 'verified_models': len(results), 'parity_branches': branches,
            'total_dominant_cells': sum(row['dominant_cells'] for row in results),
            'total_seed_cells': sum(row['seed_cells'] for row in results),
            'model_checks': results,
            'scope': 'Finite integer seeds, two simultaneous counts and exact Laplacian energies; asymptotic optimum depends on CG and IV.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    arguments = parser.parse_args()
    print(json.dumps(verify(json.loads(arguments.certificate.read_text())), indent=2, sort_keys=True))
