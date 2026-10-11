"""Bounded T0 audit of Claude46; no proposed T1--T4 search is run."""
from pathlib import Path
from fractions import Fraction as F
import argparse
import json
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import constant, variable, plus, scaled, times
from phase_tables import supports
from certificate_tools import digest


def require(test, message):
    if not test:
        raise ValueError(message)


def quadratic(size=3):
    return [[{} for _ in range(size)] for _ in range(size)]


def outer(matrix, vector, weight):
    for i in range(len(vector)):
        for j in range(len(vector)):
            matrix[i][j] = plus(matrix[i][j], times(weight, vector[i], vector[j]))


def cross(matrix, left, right, weight):
    for i in range(len(left)):
        for j in range(len(left)):
            matrix[i][j] = plus(matrix[i][j], scaled(times(weight, plus(times(left[i], right[j]),
                                                                                   times(right[i], left[j]))), F(1, 2)))


def basis(index):
    return [constant(int(index == i)) for i in range(3)]


def linear(*terms):
    return [plus(*(scaled(vector[i], scalar) for scalar, vector in terms)) for i in range(3)]


def formulas(model, s, triangle):
    a, r, p, q = [variable(i) for i in range(4)]
    one = constant(1)
    total = plus(p, q)
    als, rhs = plus(a, scaled(p, -s)), plus(r, scaled(q, s))
    hard = scaled(times(total, plus(scaled(q, 2), scaled(p, -1))), 3)
    soft = scaled(times(total, plus(scaled(p, 2), scaled(q, -1))), 3)
    y, z, w = [basis(i) for i in range(3)]
    # Q1 variables are y,u,w, so z below plays the role of u for Q1 only.
    first = quadratic()
    outer(first, y, scaled(hard, 4))
    outer(first, z, scaled(times(hard, als), 4))
    cross(first, z, y, scaled(times(hard, als), -4))
    outer(first, w, scaled(times(hard, rhs), 2))
    outer(first, y, times(soft, plus(constant(6), scaled(als, -2))))
    outer(first, w, scaled(times(soft, rhs), 4))
    cross(first, w, y, scaled(times(soft, rhs), -4))
    outer(first, linear((1, y), (-1, z)), scaled(times(soft, als), 2))
    u1 = [p, scaled(times(q, als), -1), scaled(times(p, rhs), -1)]
    v1 = [constant(2), scaled(als, -1), rhs]
    outer(first, u1, constant(-18))
    outer(first, v1, scaled(times(total, total), -2))
    # Q2 variables are y,z,w.
    second = quadratic()
    yy = linear((1, y), (1, z))
    outer(second, y, scaled(times(hard, plus(one, scaled(r, -1))), 4))
    outer(second, yy, scaled(times(hard, r), 4))
    outer(second, w, scaled(times(hard, rhs), 2))
    if triangle == 'low':
        outer(second, yy, scaled(soft, 4))
        outer(second, w, scaled(times(soft, rhs), 4))
        cross(second, w, yy, scaled(times(soft, rhs), -4))
    else:
        w0 = plus(constant(2), scaled(rhs, -2))
        w1 = plus(constant(2), scaled(a, -2))
        w2 = plus(scaled(a, 2), scaled(rhs, 2), constant(-2))
        outer(second, yy, scaled(times(soft, w0), 2))
        for weight, vector in ((w1, yy), (w2, y)):
            outer(second, vector, scaled(times(soft, weight), 2))
            cross(second, vector, w, scaled(times(soft, weight), -2))
            outer(second, w, scaled(times(soft, weight), 2))
    _, cells = supports('1000', 'A<B', triangle, model['phase'])
    weights = {indices: weight for (kind, indices), weight in zip(cells, model['soft_weights']) if kind == 'line'}
    m10, m20 = weights[(1, 0)], weights[(2, 0)]
    for vector in (z, yy, y):
        outer(second, vector, times(soft, m10))
    outer(second, yy, scaled(times(soft, m20), 2))
    outer(second, y, scaled(times(soft, als), 2))
    u2 = [p, times(p, r), scaled(times(p, rhs), -1)]
    v2 = [constant(2), scaled(r, 2), rhs]
    outer(second, u2, constant(-18))
    outer(second, v2, scaled(times(total, total), -2))
    f1 = plus(one, scaled(a, -1), scaled(p, F(s, 3)))
    g1 = plus(one, scaled(r, -1), scaled(q, F(-s, 3)))
    b1 = [scaled(times(p, q), -2 * s), scaled(times(q, als, f1), 3), scaled(times(p, rhs, g1), 3)]
    b2 = [scaled(times(p, q), -2 * s), scaled(times(p, r, g1), 6), scaled(times(p, rhs, g1), 3)]
    return first, second, b1, b2


def audit():
    counts = {'indifference_matrix_entries': 0, 'restricted_quadratic_entries': 0,
              'restricted_linear_entries': 0, 'polygon_mass_identities': 0}
    records = []
    for s in (-1, 1):
        for triangle in ('low', 'high'):
            model = full_model(s, triangle, 'A<B', 'p10')
            tau = model['hardfactor']
            mt, me = [[{} for _ in range(5)] for _ in range(5)], [[{} for _ in range(5)] for _ in range(5)]
            for i, j, scalar in ((0, 1, -1), (2, 3, -1), (0, 4, 1)):
                mt[i][j] = mt[j][i] = scaled(tau, scalar)
            me[0][0] = scaled(tau, -2)
            me[0][4] = me[4][0] = tau
            for name, actual, expected in (('theta', model['Mt'], mt), ('eta', model['Me'], me)):
                for i in range(5):
                    for j in range(5):
                        require(actual[i][j] == expected[i][j], 'indifference ' + name)
                        counts['indifference_matrix_entries'] += 1
            q1, q2, b1, b2 = formulas(model, s, triangle)
            require(all(isinstance(value, F) for matrix in (q1, q2) for row in matrix for entry in row for value in entry.values()), 'exact rational quadratic coefficients')
            require(all(isinstance(value, F) for vector in (b1, b2) for entry in vector for value in entry.values()), 'exact rational linear coefficients')
            for name, expected, expected_b, ids in (('Q1', q1, b1, (1, 3, 4)), ('Q2', q2, b2, (1, 2, 4))):
                for i in range(3):
                    require(model['b'][ids[i]] == expected_b[i], name + ' linear vector')
                    counts['restricted_linear_entries'] += 1
                    for j in range(3):
                        require(model['M'][ids[i]][ids[j]] == expected[i][j], name + ' quadratic form')
                        counts['restricted_quadratic_entries'] += 1
            a, r, p, q = [variable(i) for i in range(4)]
            als, rhs = plus(a, scaled(p, -s)), plus(r, scaled(q, s))
            den, th, et = model['theta_den'], model['theta_num'], model['eta_num']
            v0 = plus(scaled(a, 6), scaled(r, 3), scaled(p, -2 * s), scaled(q, s), constant(-3))
            m11 = plus(times(v0, den), scaled(th, -1), scaled(et, -1))
            expected_masses = [plus(times(plus(constant(2), scaled(r, -2), scaled(als, -2)), den), th),
                               plus(scaled(times(r, den), 2), scaled(th, -1)),
                               plus(scaled(times(als, den), 2), scaled(th, -1)), th,
                               plus(times(plus(constant(1), scaled(rhs, -1), scaled(v0, -1)), den), th, m11),
                               plus(times(v0, den), scaled(th, -1), scaled(m11, -1)),
                               plus(times(rhs, den), scaled(m11, -1)), m11]
            for actual, expected in zip(model['hard_mass_nums'], expected_masses):
                require(actual == expected, 'polygon mass identity')
                counts['polygon_mass_identities'] += 1
            records.append({'s': s, 'triangle': triangle, 'status': 'PASS',
                            'model_digest': digest([[[(list(key), str(value)) for key, value in sorted(entry.items())]
                                                     for entry in row] for row in model['M']])})
    return counts, records


def main():
    signal.alarm(520)
    start = time.monotonic()
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'claude_t0_audit.json')
    args = parser.parse_args()
    counts, records = audit()
    result = {'status': 'PASS', 'scope': 'Claude46 T0 only; corrected frozen40 model; no T1--T4 experiment',
              'counts': counts, 'identities': sum(counts.values()), 'records': records,
              'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
