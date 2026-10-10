#!/usr/bin/env python3
"""Exact quadratic controls for the proposed integer-gap variational limit.

No spectral optimizer, external library, or independent checker is imported.
The finite identities here do not prove the general asymptotic theorem.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import signal
import time

ROOT = Path(__file__).resolve().parent
TIME_LIMIT = 590


def strings(vector):
    return [str(value) for value in vector]


def matrix_strings(matrix):
    return [strings(row) for row in matrix]


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), F(0))


def multiply(matrix, vector):
    return [dot(row, vector) for row in matrix]


def laplacian(m, T, cells):
    size = m * T
    result = [[F(0) for _ in range(size)] for _ in range(size)]
    for states, weight in cells:
        vertices = [t * m + state for t, state in enumerate(states)]
        for i, vertex in enumerate(vertices):
            for other in vertices[i + 1:]:
                result[vertex][vertex] += weight
                result[other][other] += weight
                result[vertex][other] -= weight
                result[other][vertex] -= weight
    return result


def components(matrix):
    remaining = set(range(len(matrix)))
    result = []
    while remaining:
        seen, stack = set(), [min(remaining)]
        while stack:
            vertex = stack.pop()
            if vertex in seen:
                continue
            seen.add(vertex)
            stack.extend(other for other, value in enumerate(matrix[vertex])
                         if value < 0 and other not in seen)
        remaining -= seen
        result.append(sorted(seen))
    return result


def model(id_, m, T, r, cells, delta, h, expected):
    alpha = F(r, m)
    k = T * r // m
    beta = T * alpha - k
    variance = T * T * alpha * (1 - alpha) - beta * (1 - beta)
    c = T * alpha * (1 - alpha) / variance
    matrix = laplacian(m, T, cells)
    margins = [[F(0)] * m for _ in range(T)]
    layer_degrees = [[[F(0)] * m for _ in range(T)] for _ in range(2)]
    for states, weight in cells:
        layer = sum(state >= m - r for state in states)
        assert layer in (k, k + 1)
        for t, state in enumerate(states):
            margins[t][state] += weight
            layer_degrees[layer - k][t][state] += weight
    assert margins == [[F(1)] * m for _ in range(T)]
    for t in range(T):
        assert sum(delta[t*m:(t+1)*m]) == 0
        assert sum(h[t*m:(t+1)*m]) == 0
    lh = multiply(matrix, h)
    stationary = [-c * d / T - F(m, T*T) * value
                  for d, value in zip(delta, lh)]
    assert all(value == 0 for value in stationary)
    value = -c * dot(delta, h) / T - F(m, 2*T*T) * dot(h, lh)
    assert value == expected
    return {
        'id': id_, 'm': m, 'T': T, 'r': r, 'k': k,
        'c': str(c), 'beta': str(beta), 'variance': str(variance),
        'cells': [{'states': list(states), 'weight': str(weight)}
                  for states, weight in cells],
        'margins': matrix_strings(margins),
        'layer_degrees': [matrix_strings(layer) for layer in layer_degrees],
        'delta': strings(delta), 'delta_squared_norm': str(dot(delta, delta)),
        'laplacian': matrix_strings(matrix), 'components': components(matrix),
        'maximizing_tangent': strings(h), 'stationarity': strings(stationary),
        'phi': str(value),
    }


def binary_delta(high):
    return [value for entry in high for value in (-entry, entry)]


def scale(values, scalar):
    return [scalar * value for value in values]


def seed_summary(m, T, r, q, cells):
    k = T*r//m
    n, a = m*q+r, m*q+r - (T*r*(q+1)-k*(m*q+r))
    margins = [[0]*m for _ in range(T)]
    lower = [[0]*m for _ in range(T)]
    for states, count in cells:
        layer = sum(state >= m-r for state in states)
        assert layer in (k, k+1)
        for t, state in enumerate(states):
            margins[t][state] += count
            if layer == k:
                lower[t][state] += count
    assert sum(count for _, count in cells) == n
    assert margins == [[q]*(m-r)+[q+1]*r for _ in range(T)]
    delta = []
    for row in lower:
        for state, count in enumerate(row):
            reference = F(k*a, T*r) if state >= m-r else F((T-k)*a, T*(m-r))
            delta.append(count-reference)
    return {'q': q, 'cells': [{'states': list(states), 'multiplicity': count}
                             for states, count in cells],
            'margins': margins, 'lower_layer_degrees': lower,
            'centered_degrees': strings(delta)}


def build():
    start = time.perf_counter()
    ternary_cells = [(bits, F(1, 3)) for bits in product(range(2), repeat=3)
                     if sum(bits) in (1, 2)]
    e3 = [F(2, 3), F(-1, 3), F(-1, 3)]
    delta3 = binary_delta(e3)
    binary3 = model('binary_T3', 2, 3, 1, ternary_cells, delta3,
                    scale(delta3, F(-27, 80)), F(9, 320))
    binary3['q_classes'] = {'modulus': 3, 'same_delta': [2],
                            'opposite_delta': [0], 'exact_relaxation': [1]}

    crossed = [((1, 0, 1, 0), F(1, 2)), ((0, 1, 0, 1), F(1, 2)),
               ((1, 0, 0, 1), F(1, 2)), ((0, 1, 1, 0), F(1, 2))]
    e4 = [F(1, 2), F(1, 2), F(-1, 2), F(-1, 2)]
    delta4 = binary_delta(e4)
    binary4 = model('binary_T4', 2, 4, 1, crossed, delta4,
                    scale(delta4, F(-1, 8)), F(1, 128))
    binary4['q_classes'] = {'modulus': 1, 'same_delta': [0],
                            'opposite_delta': [], 'exact_relaxation': []}

    upper_cells = [cell for cell in product(range(3), repeat=3)
                   if sum(state == 2 for state in cell) == 2]
    patterns = []
    for indices in combinations_with_replacement(range(len(upper_cells)), 2):
        degrees = [[0]*3 for _ in range(3)]
        for index in indices:
            for t, state in enumerate(upper_cells[index]):
                degrees[t][state] += 1
        delta = [F(4, 3) - degrees[t][state] if state == 2
                 else F(1, 3) - degrees[t][state]
                 for t in range(3) for state in range(3)]
        patterns.append({'cell_indices': list(indices), 'upper_degrees': degrees,
                         'delta': strings(delta), 'squared_norm': str(dot(delta, delta))})
    assert len(patterns) == 21
    norm_counts = {str(value): sum(F(row['squared_norm']) == value for row in patterns)
                   for value in (F(2), F(4), F(6))}
    assert norm_counts == {'2': 12, '4': 3, '6': 6}
    delta_m3 = [F(-2, 3), F(1, 3), F(1, 3),
                F(-2, 3), F(1, 3), F(1, 3),
                F(1, 3), F(1, 3), F(-2, 3)]
    m3cells = [((2, 0, 0), F(1)), ((0, 2, 1), F(1)), ((1, 1, 2), F(1))]
    m3 = model('ternary_T3_r1', 3, 3, 1, m3cells, delta_m3,
               scale(delta_m3, F(-1, 9)), F(1, 81))
    m3['seed'] = seed_summary(3, 3, 1, 1,
                             [((2, 1, 0), 1), ((1, 2, 1), 1),
                              ((0, 2, 2), 1), ((2, 0, 2), 1)])
    assert m3['seed']['centered_degrees'] == m3['delta']
    m3['universal_lower_bound'] = str(F(1, 3)**2 * F(2) / (2*3*3))
    m3['upper_pattern_coverage'] = {
        'allowed_cells': [list(cell) for cell in upper_cells],
        'multiset_size': 2, 'patterns': patterns,
        'squared_norm_counts': norm_counts, 'minimum_squared_norm': '2',
    }

    disjoint = [((1, 0, 1, 0), F(1)), ((0, 1, 0, 1), F(1))]
    compatible = model('binary_T4_disconnected_compatible', 2, 4, 1, disjoint,
                        delta4, scale(delta4, F(-1, 8)), F(1, 128))

    # Direct sum: two binary components embedded in two low/two high states.
    sum_cells = []
    for component in range(2):
        for bits, weight in ternary_cells:
            sum_cells.append((tuple(component + 2*bit for bit in bits), weight))
    delta_direct = []
    eta = [F(1), F(-1), F(0)]
    for entry in eta:
        delta_direct.extend([F(0), -entry, F(0), entry])
    direct = model('direct_sum_boundary_warning', 4, 3, 2, sum_cells,
                    delta_direct, scale(delta_direct, F(-27, 160)), F(27, 640))
    direct['actual_sequence_limit'] = '27/320'
    direct['actual_limit_dependency'] = (
        'maximum of direct-sum component norms; connected binary T3 Taylor expansion')

    bad_delta = binary_delta([F(1, 2), F(-1, 2), F(1, 2), F(-1, 2)])
    bad_laplacian = laplacian(2, 4, disjoint)
    ray = scale(bad_delta, F(-1))
    assert multiply(bad_laplacian, ray) == [F(0)]*8
    slope = -F(1, 4)*dot(bad_delta, ray)/4
    assert slope == F(1, 8)
    divergent = {
        'id': 'binary_T4_disconnected_incompatible', 'm': 2, 'T': 4, 'r': 1,
        'cells': [{'states': list(states), 'weight': str(weight)} for states, weight in disjoint],
        'delta': strings(bad_delta), 'ray_direction': strings(ray),
        'laplacian': matrix_strings(bad_laplacian),
        'laplacian_times_ray': strings(multiply(bad_laplacian, ray)),
        'positive_linear_slope': str(slope),
        'seed': seed_summary(2, 4, 1, 1,
                            [((1, 0, 1, 0), 1), ((1, 1, 0, 1), 1), ((0, 1, 1, 1), 1)]),
        'claim': 'Phi is infinite; the seeded sequence has q^3 norm gap tending to infinity',
    }
    assert divergent['seed']['centered_degrees'] == divergent['delta']

    document = {
        'schema_version': 1,
        'scope': 'exact quadratic controls, not finite-q spectral optimality certificates',
        'normalization': 'Phi=-c*delta.h/T-m*h.L_B.h/(2*T^2), with tangent sums zero in every mode',
        'primary_controls': [binary3, binary4, m3],
        'finite_boundary_controls': [compatible, direct],
        'divergent_boundary_control': divergent,
        'analytical_dependencies': [
            'eventual_integer_structure.md', 'eventual_layer_counterexamples.md',
            'binary_three_round_construction.md', 'binary_four_round_global.md',
            'the proposed general variational limit for the ternary asymptotic optimum'],
        'limitations': [
            'quadratic stationarity is exact and sufficient since L_B is positive semidefinite',
            'the ternary sharp constant uses the general variational limit and dense regularization',
            'a boundary Phi value need not equal the asymptotic gap of every realizing sequence',
            'no external originality assessment or compiled formalization is claimed'],
    }
    path = ROOT/'certificate.json'
    path.write_text(json.dumps(document, indent=2, sort_keys=True)+'\n')
    manifest = {
        'schema_version': 1, 'status': 'PASS', 'elapsed_seconds': time.perf_counter()-start,
        'command': 'python3 experiments/round16_counterexamples/build.py',
        'time_limit_seconds': TIME_LIMIT, 'processes': 1,
        'primary_controls': 3, 'finite_boundary_controls': 2,
        'divergent_boundary_controls': 1, 'ternary_upper_patterns': 21,
        'sources': {'build.py': sha256(Path(__file__).read_bytes()).hexdigest()},
        'archives': {'certificate.json': sha256(path.read_bytes()).hexdigest()},
    }
    (ROOT/'manifest.json').write_text(json.dumps(manifest, indent=2, sort_keys=True)+'\n')
    print(json.dumps(manifest, sort_keys=True))


def timeout(_signal, _frame):
    raise TimeoutError('590-second experiment limit')


if __name__ == '__main__':
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(TIME_LIMIT)
    try:
        build()
    finally:
        signal.alarm(0)
