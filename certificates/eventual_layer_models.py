"""Independent exact checks of compressed EC calendars and feasible kernels.

No constructor or src module is imported. Analytical eventual optimality
and the O(q^-3) bound are dependencies, not conclusions of finite checks.
"""

import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from math import comb, prod
from pathlib import Path


SUCCESS_CLAIM = ('weighted models are feasible; the O(q^-3) statement concerns the '
                 'optimized tensor norm via EC, not these fixed weights')
CONTRACT = {
    'common_encoder_all_preparations': True,
    'common_transducer_all_preparations_policies': True,
    'adaptive_policies_allowed': True,
    'time_external': True,
    'hidden_persistent_memory': False,
    'counted_memory': 'm states before and after every emission',
    'action_order': 'current action is received before output at every round',
    'action_alphabet': 'integers modulo n',
    'output': '(emitted label + current action) modulo n',
    'encoder': 'a label is encoded as its first cell coordinate',
    'nextstate': ("the next coordinate of the emitted label's cell; "
                  'at the final round the current state is preserved'),
    'label_intervals': ('cells in lexicographic order partition labels 0,...,n-1 into '
                        'intervals starting at first_label with length multiplicity'),
    'probability_per_label': ('from the matching current cell coordinate, weight/block_mass; '
                              'zero from other states'),
    'success_claim': SUCCESS_CLAIM,
}
MODEL_FIELDS = ('id', 'm', 'T', 'r', 'q', 'n', 'l', 'k', 'a', 'b', 'constants',
                'floors', 'residual', 'cells', 'margins', 'layer_degrees', 'root',
                'point', 'block_masses', 'minimum_success', 'maximum_abs_cell_defect',
                'residual_mass', 'norm_lower', 'norm_upper', 'norm_upper_by_vertex',
                'norm_lower_power', 'ec_analytic_gap_bound')
CELL_FIELDS = ('states', 'layer', 'multiplicity', 'base_multiplicity',
               'residual_multiplicity', 'reference_mass', 'defect', 'weight',
               'first_label', 'probability_per_label', 'constant_success')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(value, names):
    require(type(value) is dict and set(value) == set(names), 'incorrect fields')


def exact_json(value):
    require(type(value) in (dict, list, str, int), 'inexact JSON value')
    if type(value) is dict:
        require(all(type(key) is str for key in value), 'nonstring key')
        for child in value.values():
            exact_json(child)
    elif type(value) is list:
        for child in value:
            exact_json(child)


def rational(value):
    require(type(value) is str, 'fraction must be text')
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError('invalid fraction') from error
    require(str(result) == value, 'noncanonical fraction')
    return result


def vector(value, length):
    require(type(value) is list and len(value) == length, 'wrong vector size')
    return value


def fraction_matrix(value, rows, columns):
    return [[rational(x) for x in vector(row, columns)] for row in vector(value, rows)]


def verify_model(model):
    exact_json(model)
    fields(model, MODEL_FIELDS)
    m, T, r, q = (model[key] for key in ('m', 'T', 'r', 'q'))
    require(all(type(x) is int for x in (m, T, r, q)), 'noninteger parameter')
    require(m >= 2 and T >= 2 and 0 < r < m and q >= 1, 'invalid parameter')
    l, n, k = m-r, m*q+r, T*r//m
    b = T*r*(q+1)-k*n
    a = n-b
    require([model[key] for key in ('l', 'n', 'k', 'a', 'b')] == [l, n, k, a, b],
            'incorrect arithmetic')
    require(model['id'] == f'm{m}_T{T}_r{r}_q{q}', 'incorrect identifier')
    sizes = [comb(T, j)*r**j*l**(T-j) for j in (k, k+1)]
    maximum, total, vertices = max(sizes), sum(sizes), m*T
    constants = dict(M_k=sizes[0], M_k1=sizes[1], M=maximum, R=total, N=vertices,
                     Q=max(2*m*T, 4*maximum),
                     C=64*maximum*m*m*vertices*vertices*(vertices-1)*total*total)
    require(model['constants'] == constants, 'incorrect EC constants')
    require(q >= constants['Q'] and k == T*r*(q+1)//n and 0 < a and 0 <= b < n,
            'outside stable construction regime')
    floor_counts = [mass//size for mass, size in zip((a, b), sizes)]
    remainders = [mass % size for mass, size in zip((a, b), sizes)]
    require(model['floors'] == dict(k=floor_counts[0], k1=floor_counts[1]), 'wrong floors')
    residual = model['residual']
    fields(residual, ('layer_masses', 'deficits_low', 'deficits_high', 'rows'))
    require(residual['layer_masses'] == remainders, 'wrong residual layer masses')
    allowed = {cell: sum(state >= l for state in cell)-k
               for cell in product(range(m), repeat=T)
               if sum(state >= l for state in cell) in (k, k+1)}
    require([sum(offset == j for offset in allowed.values()) for j in (0, 1)] == sizes,
            'layer-size identity failed')
    residual_count = sum(remainders)
    rows = vector(residual['rows'], residual_count)
    extra = Counter()
    extra_margins = [[0]*m for _ in range(T)]
    for row in rows:
        vector(row, T)
        require(all(type(state) is int and 0 <= state < m for state in row),
                'residual state outside memory')
        cell = tuple(row)
        require(cell in allowed, 'residual row outside allowed cells')
        extra[cell] += 1
        for t, state in enumerate(cell):
            extra_margins[t][state] += 1
    require([sum(count for cell, count in extra.items() if allowed[cell] == j)
             for j in (0, 1)] == remainders, 'residual layers differ')
    base_margins = [[0]*m for _ in range(T)]
    for cell, offset in allowed.items():
        for t, state in enumerate(cell):
            base_margins[t][state] += floor_counts[offset]
    dL, dR = q-base_margins[0][0], q+1-base_margins[0][l]
    require(min(dL, dR) >= 0 and residual['deficits_low'] == dL
            and residual['deficits_high'] == dR, 'incorrect residual deficits')
    require(extra_margins == [[dL]*l+[dR]*r for _ in range(T)], 'residual margins differ')
    require(model['residual_mass'] == residual_count < total, 'wrong residual mass')

    root = model['root']
    fields(root, ('lower', 'upper', 'lower_polynomial', 'upper_polynomial',
                  'iterations', 'expansions', 'bits'))
    bits, iterations = root['bits'], root['iterations']
    require(type(bits) is int and 80 <= bits <= 4096 and type(iterations) is int
            and iterations >= bits and root['expansions'] == 0, 'invalid root metadata')
    lo, hi = rational(root['lower']), rational(root['upper'])
    require(1 <= lo < hi and hi-lo == F(1, 2**iterations), 'invalid root interval')
    def polynomial(z):
        numerator = a*z**k+b*z**(k+1)
        derivative = k*a*z**(k-1)+(k+1)*b*z**k
        return ((l+r*z**T)*derivative-T*r*z**(T-1)*numerator)*z**(1-k)
    require(rational(root['lower_polynomial']) == polynomial(lo) > 0
            and rational(root['upper_polynomial']) == polynomial(hi) < 0,
            'root endpoint signs differ')
    point = model['point']
    fields(point, ('low', 'high', 'normalizer_power'))
    z = (lo+hi)/2
    normalizer = l+r*z**T
    require(rational(point['low']) == 1 and rational(point['high']) == z
            and rational(point['normalizer_power']) == normalizer, 'wrong evaluation point')

    counts = {cell: floor_counts[offset]+extra[cell] for cell, offset in allowed.items()}
    positive = sorted(cell for cell, count in counts.items() if count > 0)
    cells = vector(model['cells'], len(positive))
    margins = [[0]*m for _ in range(T)]
    layer_degrees = [[[0]*m for _ in range(T)] for _ in range(2)]
    masses = [[F(0)]*m for _ in range(T)]
    collatz = [[F(0)]*m for _ in range(T)]
    next_label, numerator = 0, F(0)
    for item, cell in zip(cells, positive):
        fields(item, CELL_FIELDS)
        require(item['states'] == list(cell), 'cells not complete and lexicographic')
        offset, count = allowed[cell], counts[cell]
        reference = F((a, b)[offset], sizes[offset])
        weight = (F(1), z)[offset]
        require([item[key] for key in ('layer', 'multiplicity', 'base_multiplicity',
                                      'residual_multiplicity', 'first_label')]
                == [k+offset, count, floor_counts[offset], extra[cell], next_label],
                'incorrect cell multiplicity or label interval')
        require(rational(item['reference_mass']) == reference
                and rational(item['defect']) == count-reference
                and rational(item['weight']) == weight, 'incorrect cell weight or defect')
        next_label += count
        monomial = prod(z if state >= l else F(1) for state in cell)
        numerator += count*monomial
        for t, state in enumerate(cell):
            margins[t][state] += count
            layer_degrees[offset][t][state] += count
            masses[t][state] += count*weight
            collatz[t][state] += count*monomial/(z**T if state >= l else 1)
    require(next_label == n and margins == [[q]*l+[q+1]*r for _ in range(T)]
            and model['margins'] == margins, 'incorrect full margins')
    require(model['layer_degrees'] == layer_degrees, 'incorrect layer degrees')
    require(fraction_matrix(model['block_masses'], T, m) == masses, 'incorrect block masses')
    maximum_defect = max(abs(counts[cell]-F((a, b)[offset], sizes[offset]))
                         for cell, offset in allowed.items())
    require(rational(model['maximum_abs_cell_defect']) == maximum_defect <= residual_count,
            'incorrect maximal cell defect')
    normalization = [[F(0)]*m for _ in range(T)]
    successes = []
    for item in cells:
        probabilities = [rational(item['weight'])/masses[t][state]
                         for t, state in enumerate(item['states'])]
        require(list(map(rational, vector(item['probability_per_label'], T))) == probabilities,
                'incorrect probability per label')
        success = prod(probabilities)
        require(rational(item['constant_success']) == success, 'incorrect constant success')
        successes.append(success)
        for t, state in enumerate(item['states']):
            normalization[t][state] += item['multiplicity']*probabilities[t]
    require(normalization == [[F(1)]*m for _ in range(T)], 'unnormalized compressed kernels')
    minimum, lower, upper = min(successes), numerator/normalizer, max(map(max, collatz))
    require(rational(model['minimum_success']) == minimum, 'incorrect minimum success')
    require(rational(model['norm_lower']) == lower and rational(model['norm_upper']) == upper
            and fraction_matrix(model['norm_upper_by_vertex'], T, m) == collatz,
            'incorrect norm bounds')
    require(rational(model['norm_lower_power']) == lower**T, 'incorrect norm power')
    require(0 < upper**(-T) <= minimum <= lower**(-T) <= 1, 'inconsistent feasible success bounds')
    require(rational(model['ec_analytic_gap_bound']) == F(constants['C'], q**3),
            'incorrect analytical gap bound')
    return {'id': model['id'], 'compressed_cells': len(cells), 'represented_labels': n,
            'residual_rows': residual_count, 'kernels_checked': T*m,
            'minimum_success': str(minimum), 'norm_lower': str(lower), 'norm_upper': str(upper)}


def verify(document):
    fields(document, ('schema_version', 'scope', 'contract', 'success_claim', 'models'))
    require(type(document['schema_version']) is int and document['schema_version'] == 1
            and document['scope'] == 'eventual_layer_integer_construction'
            and document['success_claim'] == SUCCESS_CLAIM, 'changed certificate scope')
    fields(document['contract'], CONTRACT)
    require(all(type(document['contract'][key]) is type(value) and document['contract'][key] == value
                for key, value in CONTRACT.items()), 'changed operational contract')
    require(type(document['models']) is list and document['models'], 'missing models')
    results = [verify_model(model) for model in document['models']]
    require(len({row['id'] for row in results}) == len(results), 'duplicate model')
    return {'verified_models': len(results),
            **{key: sum(row[key] for row in results) for key in
               ('compressed_cells', 'represented_labels', 'residual_rows', 'kernels_checked')},
            'scope': SUCCESS_CLAIM, 'model_checks': results}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    args = parser.parse_args()
    result = verify(json.loads(args.certificate.read_text()))
    result['certificate_sha256'] = sha256(args.certificate.read_bytes()).hexdigest()
    print(json.dumps(result, indent=2, sort_keys=True))
