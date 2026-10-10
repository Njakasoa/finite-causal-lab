"""Independent rational verification of the double-rounded matrix witnesses.

No generator or project-kernel imports. Determinants use rational Gaussian
elimination, independently of the generator's fraction-free elimination.
The verifier certifies finite witnesses, never finite-q global optimality.
"""

from fractions import Fraction as F
import json
from pathlib import Path
import sys


PARAMETERS = ((3, 18, 1), (3, 198, 1), (3, 1998, 1),
              (4, 30, 1), (4, 300, 1), (4, 3000, 1),
              (4, 32, 3), (4, 302, 3), (5, 30, 2), (5, 300, 2),
              (7, 40, 3), (7, 400, 3), (10, 60, 4), (10, 600, 4),
              (6, 40, 2), (6, 400, 2))
SCOPE = ('Finite integer matrix witnesses with rational spectral brackets. '
         'No finite-q optimality or enumeration of all matrices is asserted. '
         'The asymptotic constant is an analytic prediction checked as a formula, '
         'not proved by the finite instances.')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value):
    require(type(value) is int, 'integer required')
    return value


def rational(value):
    require(type(value) is str, 'rational must be a string')
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError('invalid rational') from error
    require(str(result) == value, 'noncanonical rational')
    return result


def determinant(matrix):
    size = len(matrix)
    a = [[F(entry) for entry in row] for row in matrix]
    result = F(1)
    for column in range(size):
        pivot = next((row for row in range(column, size) if a[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            a[pivot], a[column] = a[column], a[pivot]
            result = -result
        value = a[column][column]
        result *= value
        for row in range(column + 1, size):
            factor = a[row][column] / value
            for j in range(column + 1, size):
                a[row][j] -= factor * a[column][j]
            a[row][column] = 0
    require(result.denominator == 1, 'nonintegral determinant')
    return result.numerator


def shifted(matrix, point, size):
    return [[(point.numerator if i == j else 0)
             - point.denominator * matrix[i][j]
             for j in range(size)] for i in range(size)]


def cyclic_entry(row, column, width, degree):
    base, extra = divmod(degree, width)
    return base + (((row + 1) * extra - 1 - column) // width
                   - (row * extra - 1 - column) // width)


def verify_case(case, parameters):
    m, q, r = parameters
    require(tuple(integer(case[key]) for key in ('m', 'q', 'r')) == parameters,
            'unexpected or missing instance')
    g, l = min(r, m - r), max(r, m - r)
    degree = q + (r < m - r)
    other = 2 * q + 1 - degree
    average = F(g * degree, l)
    eta = g * degree % l
    small_size, large_size = min(eta, l - eta), max(eta, l - eta)
    require(0 < eta < l and q >= 4 * m, 'parameters outside archive scope')
    matrix = case['matrix']
    require(isinstance(matrix, list) and len(matrix) == m
            and all(isinstance(row, list) and len(row) == m for row in matrix),
            'invalid matrix dimensions')
    require(all(integer(x) >= 0 for row in matrix for x in row), 'negative entry')
    require(all(matrix[i][j] == matrix[j][i] for i in range(m) for j in range(m)),
            'asymmetric matrix')
    require([sum(row) for row in matrix] == [degree] * g + [other] * l,
            'incorrect margins')
    require(all(matrix[i][j] == 0 for i in range(g) for j in range(g)),
            'forbidden first block')
    require(all(matrix[i][g + j] == cyclic_entry(i, j, l, degree)
                for i in range(g) for j in range(l)), 'first rounding differs')
    columns = [sum(matrix[i][g + j] for i in range(g)) for j in range(l)]
    floor = average.numerator // average.denominator
    high = [j for j, value in enumerate(columns) if value == floor + 1]
    low = [j for j, value in enumerate(columns) if value == floor]
    require(len(high) == eta and len(low) == l - eta, 'unbalanced subdegrees')
    small, large = (high, low) if len(high) <= len(low) else (low, high)
    d_small, d_large = other - columns[small[0]], other - columns[large[0]]
    require(small_size * d_small <= large_size * d_large, 'wrong mass orientation')
    second_columns = [sum(matrix[g + i][g + j] for i in small) for j in large]
    require(all(matrix[g + i][g + j] == 0 for i in small for j in small),
            'forbidden second block')
    require(all(matrix[g + i][g + j] == cyclic_entry(a, b, large_size, d_small)
                for a, i in enumerate(small) for b, j in enumerate(large)),
            'second rounding differs')
    require(all(matrix[g + i][g + j] ==
                (d_large - second_columns[a] if i == j else 0)
                for a, i in enumerate(large) for j in large),
            'incorrect diagonal remainder')
    expected = {'m': m, 'q': q, 'r': r, 'n': m * q + r, 'g': g, 'l': l,
                'D': degree, 'F': other, 't': str(average), 'eta': eta,
                'k': small_size, 'b': large_size, 'c': str(F(l - g, l)),
                'variance': str(F(eta * (l - eta), l)),
                'asymptotic_constant': str(F(l * eta * (l - eta), m**3)
                                          / (1 + F(l - g, l) * F(small_size, large_size))),
                'cross_column_sums': columns,
                'small_class_indices': small, 'large_class_indices': large,
                'second_layer_row_degree': d_small,
                'second_layer_large_row_degree': d_large,
                'second_layer_cross_column_sums': second_columns,
                'lambda_polynomial_ascending': [str(-degree * average),
                                                str(average - other), '1']}
    extra = {'matrix', 'lambda_interval', 'matrix_norm_interval', 'scaled_gap_interval',
             'upper_leading_principal_minors', 'lower_determinant'}
    require(set(case) == set(expected) | extra, 'unexpected case fields')
    for key, value in expected.items():
        require(case[key] == value and type(case[key]) is type(value),
                'incorrect ' + key)
    intervals = {}
    for key in ('lambda_interval', 'matrix_norm_interval', 'scaled_gap_interval'):
        require(type(case[key]) is list and len(case[key]) == 2, 'invalid interval')
        lower, upper = map(rational, case[key])
        require(lower <= upper, 'reversed interval')
        intervals[key] = lower, upper
    lam_lo, lam_hi = intervals['lambda_interval']
    norm_lo, norm_hi = intervals['matrix_norm_interval']
    require(q <= lam_lo < lam_hi <= q + 1 and q <= norm_lo < norm_hi <= q + 1,
            'spectral interval outside range')
    require(lam_hi - lam_lo == norm_hi - norm_lo == F(1, 2**192),
            'incorrect precision')
    polynomial = lambda x: x*x + (average - other)*x - degree*average
    require(polynomial(lam_lo) <= 0 < polynomial(lam_hi), 'incorrect relaxed root')
    # Constant term is negative: the quadratic has exactly one positive root.
    minors = [determinant(shifted(matrix, norm_hi, size)) for size in range(1, m + 1)]
    require(all(value > 0 for value in minors), 'upper bound is not positive definite')
    require(all(type(value) is int for value in case['upper_leading_principal_minors'])
            and case['upper_leading_principal_minors'] == minors, 'incorrect upper minors')
    lower_det = determinant(shifted(matrix, norm_lo, m))
    require(lower_det <= 0, 'lower bound lacks determinant witness')
    require(integer(case['lower_determinant']) == lower_det, 'incorrect lower determinant')
    require(intervals['scaled_gap_interval'] ==
            (q**3 * (norm_lo - lam_hi), q**3 * (norm_hi - lam_lo)), 'incorrect scaled gap')
    return {'m': m, 'q': q, 'r': r, 'eta': eta,
            'constant': expected['asymptotic_constant'], 'positive_leading_minors': m,
            'scaled_gap_interval': case['scaled_gap_interval']}


def verify(document):
    if isinstance(document, (str, Path)):
        document = json.loads(Path(document).read_text())
    def check_types(value):
        require(type(value) in (dict, list, str, int), 'inexact or unsupported scalar')
        if type(value) is dict:
            for item in value.values():
                check_types(item)
        elif type(value) is list:
            for item in value:
                check_types(item)
    check_types(document)
    require(set(document) == {'schema', 'precision_bits', 'instances',
                              'analytic_dependency', 'scope'}, 'unexpected document fields')
    require(document['schema'] == 'double-rounded-spectral-witness-v1', 'unknown schema')
    require(integer(document['precision_bits']) == 192, 'wrong precision')
    require(document['analytic_dependency'] == 'proofs/sharp_integer_gap_asymptotics.md',
            'wrong analytic dependency')
    require(document['scope'] == SCOPE, 'scope changed')
    require(type(document['instances']) is list and len(document['instances']) == 16,
            'missing or extra instances')
    cases = [verify_case(case, parameters)
             for case, parameters in zip(document['instances'], PARAMETERS)]
    return {'verified': True, 'verified_witnesses': len(cases),
            'positive_leading_minors': sum(case['m'] for case in cases),
            'finite_global_optima': 0, 'scope': SCOPE, 'cases': cases}


if __name__ == '__main__':
    print(json.dumps(verify(sys.argv[1]), indent=2, sort_keys=True))
