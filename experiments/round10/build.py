"""Exact rational witnesses for the asymptotic integer spectral gap.

These matrices are constructions, not assertions of finite-q optimality.
The spectral brackets use integer determinants and Sylvester's criterion.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import platform
import time


PRECISION_BITS = 192
INSTANCES = (
    (3, 18, 1), (3, 198, 1), (3, 1998, 1),
    (4, 30, 1), (4, 300, 1), (4, 3000, 1),
    (4, 32, 3), (4, 302, 3),
    (5, 30, 2), (5, 300, 2),
    (7, 40, 3), (7, 400, 3),
    (10, 60, 4), (10, 600, 4),
    (6, 40, 2), (6, 400, 2),
)


def cyclic_table(rows, columns, degree):
    """Equal row sums and consecutive column sums, using one cyclic interval."""
    quotient, remainder = divmod(degree, columns)
    return [
        [quotient + sum(value % columns == j
                        for value in range(i * remainder, (i + 1) * remainder))
         for j in range(columns)]
        for i in range(rows)
    ]


def shifted_integer_matrix(matrix, point):
    """Return denominator(point) * (point I - matrix), with integer entries."""
    numerator, denominator = point.numerator, point.denominator
    return [[(numerator if i == j else 0) - denominator * value
             for j, value in enumerate(row)]
            for i, row in enumerate(matrix)]


def positive_leading_minors(matrix, point):
    """Bareiss elimination without pivoting; stop at the first failed minor.

When all preceding pivots are positive, each pivot is the next leading
principal determinant. Stopping after a nonpositive pivot is sufficient
to reject positive definiteness by Sylvester's criterion.
"""
    work = shifted_integer_matrix(matrix, point)
    previous = 1
    minors = []
    for pivot_index in range(len(work)):
        pivot = work[pivot_index][pivot_index]
        minors.append(pivot)
        if pivot <= 0:
            return False, minors
        if pivot_index + 1 == len(work):
            break
        for i in range(pivot_index + 1, len(work)):
            for j in range(pivot_index + 1, len(work)):
                numerator = (pivot * work[i][j]
                             - work[i][pivot_index] * work[pivot_index][j])
                value, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError('Nonexact Bareiss division')
                work[i][j] = value
        previous = pivot
    return True, minors


def determinant(matrix):
    """Exact determinant with row-pivoted fraction-free elimination."""
    work = [row[:] for row in matrix]
    size = len(work)
    previous = 1
    sign = 1
    for k in range(size - 1):
        pivot_row = next((i for i in range(k, size) if work[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            work[k], work[pivot_row] = work[pivot_row], work[k]
            sign = -sign
        pivot = work[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = pivot * work[i][j] - work[i][k] * work[k][j]
                value, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError('Nonexact pivoted Bareiss division')
                work[i][j] = value
        previous = pivot
    return sign * work[-1][-1]


def check_deadline(deadline):
    if deadline is not None and time.monotonic() > deadline:
        raise TimeoutError('Witness generation exceeded 590 seconds')


def build_case(m, q, r, deadline=None):
    if not (m >= 3 and q >= 4 * m and 0 < r < m):
        raise ValueError('Unsupported witness parameters')
    if r < m - r:
        g, l, degree, other_degree = r, m - r, q + 1, q
    else:
        g, l, degree, other_degree = m - r, r, q, q + 1
    average = F(g * degree, l)
    eta = g * degree % l
    if not eta:
        raise ValueError('This archive contains obstructed progressions only')
    small_size, large_size = min(eta, l - eta), max(eta, l - eta)
    cross = cyclic_table(g, l, degree)
    columns = [sum(row[j] for row in cross) for j in range(l)]
    floor_average = average.numerator // average.denominator
    high = [j for j, value in enumerate(columns) if value > floor_average]
    low = [j for j, value in enumerate(columns) if value == floor_average]
    small, large = (high, low) if len(high) <= len(low) else (low, high)
    small_degree = other_degree - columns[small[0]]
    large_degree = other_degree - columns[large[0]]
    if small_size * small_degree > large_size * large_degree:
        raise ValueError('Second layer mass inequality is not yet satisfied')
    second = cyclic_table(small_size, large_size, small_degree)
    second_columns = [sum(row[j] for row in second) for j in range(large_size)]
    lower = [[0] * l for _ in range(l)]
    for i, left in enumerate(small):
        for j, right in enumerate(large):
            lower[left][right] = lower[right][left] = second[i][j]
    for j, index in enumerate(large):
        lower[index][index] = large_degree - second_columns[j]
    matrix = [[0] * g + row for row in cross]
    matrix += [[cross[i][j] for i in range(g)] + lower[j] for j in range(l)]
    expected_margins = [degree] * g + [other_degree] * l
    if [sum(row) for row in matrix] != expected_margins:
        raise ArithmeticError('Incorrect row margins')
    if any(matrix[i][j] != matrix[j][i] or matrix[i][j] < 0
           for i in range(m) for j in range(m)):
        raise ArithmeticError('Construction is not nonnegative symmetric')

    polynomial = [-degree * average, average - other_degree, F(1)]

    def evaluate(value):
        return value * value + polynomial[1] * value + polynomial[0]

    lambda_lower, lambda_upper = F(q), F(q + 1)
    if not evaluate(lambda_lower) < 0 < evaluate(lambda_upper):
        raise ArithmeticError('Invalid initial relaxed-root bracket')
    for _ in range(PRECISION_BITS):
        check_deadline(deadline)
        middle = (lambda_lower + lambda_upper) / 2
        if evaluate(middle) <= 0:
            lambda_lower = middle
        else:
            lambda_upper = middle

    norm_lower, norm_upper = F(q), F(q + 1)
    if positive_leading_minors(matrix, norm_lower)[0]:
        raise ArithmeticError('Initial lower endpoint exceeds Perron root')
    if not positive_leading_minors(matrix, norm_upper)[0]:
        raise ArithmeticError('Initial upper endpoint is not positive definite')
    for _ in range(PRECISION_BITS):
        check_deadline(deadline)
        middle = (norm_lower + norm_upper) / 2
        if positive_leading_minors(matrix, middle)[0]:
            norm_upper = middle
        else:
            norm_lower = middle
    positive, upper_minors = positive_leading_minors(matrix, norm_upper)
    lower_det = determinant(shifted_integer_matrix(matrix, norm_lower))
    if not positive or lower_det > 0:
        raise ArithmeticError('Final witness does not certify the norm bracket')

    variance = F(eta * (l - eta), l)
    constant = F(l * l * small_size * large_size * large_size,
                 m**3 * (l * l - g * small_size))
    scaled_lower = q**3 * (norm_lower - lambda_upper)
    scaled_upper = q**3 * (norm_upper - lambda_lower)
    return {
        'm': m, 'q': q, 'r': r, 'n': m * q + r,
        'g': g, 'l': l, 'D': degree, 'F': other_degree,
        't': str(average), 'eta': eta, 'k': small_size, 'b': large_size,
        'c': str(F(l - g, l)), 'variance': str(variance),
        'asymptotic_constant': str(constant),
        'matrix': matrix, 'cross_column_sums': columns,
        'small_class_indices': small, 'large_class_indices': large,
        'second_layer_row_degree': small_degree,
        'second_layer_large_row_degree': large_degree,
        'second_layer_cross_column_sums': second_columns,
        'lambda_polynomial_ascending': [str(value) for value in polynomial],
        'lambda_interval': [str(lambda_lower), str(lambda_upper)],
        'matrix_norm_interval': [str(norm_lower), str(norm_upper)],
        'scaled_gap_interval': [str(scaled_lower), str(scaled_upper)],
        'upper_leading_principal_minors': upper_minors,
        'lower_determinant': lower_det,
    }


def build(timing_rows=None):
    deadline = time.monotonic() + 590
    instances = []
    for parameters in INSTANCES:
        start = time.perf_counter()
        instances.append(build_case(*parameters, deadline=deadline))
        if timing_rows is not None:
            timing_rows.append({'m': parameters[0], 'q': parameters[1],
                                'r': parameters[2],
                                'elapsed_seconds': time.perf_counter() - start})
    return {
        'schema': 'double-rounded-spectral-witness-v1',
        'precision_bits': PRECISION_BITS,
        'instances': instances,
        'analytic_dependency': 'proofs/sharp_integer_gap_asymptotics.md',
        'scope': ('Finite integer matrix witnesses with rational spectral brackets. '
                  'No finite-q optimality or enumeration of all matrices is asserted. '
                  'The asymptotic constant is an analytic prediction checked as a formula, '
                  'not proved by the finite instances.'),
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--timings', type=Path)
    arguments = parser.parse_args()
    started = time.perf_counter()
    per_instance_timings = []
    certificate = build(per_instance_timings)
    with arguments.output.open('x') as stream:
        stream.write(json.dumps(certificate, indent=2, sort_keys=True) + '\n')
    if arguments.timings is not None:
        timings = {
            'schema': 'double-rounded-spectral-timings-v1',
            'python': platform.python_version(),
            'workers': 1,
            'timeout_seconds': 590,
            'elapsed_seconds': time.perf_counter() - started,
            'instances': per_instance_timings,
            'command': ('python3 -B -m experiments.round10.build '
                        '--output experiments/round10/certificate.json '
                        '--timings experiments/round10/timings.json'),
        }
        with arguments.timings.open('x') as stream:
            stream.write(json.dumps(timings, indent=2, sort_keys=True) + '\n')
