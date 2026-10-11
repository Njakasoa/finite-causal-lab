"""Universal HO incidence and dual certificate; no IG instance calculation."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import signal
import sys
import time


def polynomial(terms):
    return {key: F(value) for key, value in terms.items() if value}


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, F(0))+value
    return polynomial(out)


def scale(poly, factor):
    return polynomial({key: factor*value for key, value in poly.items()})


def mul(*polys):
    result = {(0, 0, 0): F(1)}
    for poly in polys:
        out = {}
        for key, value in result.items():
            for other, coefficient in poly.items():
                target = tuple(a+b for a, b in zip(key, other))
                out[target] = out.get(target, F(0))+value*coefficient
        result = polynomial(out)
    return result


def encoded(poly):
    return [[*key, str(value)] for key, value in sorted(poly.items())]


def cube_counts(layer, I, J, K):
    return ([1-I, I, 1-J, J, 1-K, K, 0, 0] if layer == 1 else
            [1-I, I, 1-J, J, 0, 0, 1-K, K])


def line_counts(layer, n, L):
    return ([2-n, n, 0, 0, 0, 0, 1-L, L] if layer == 1 else
            [0, 0, 2-n, n, 1-L, L, 0, 0])


def dual_slacks():
    one = {(0, 0, 0): F(1)}
    a, b, t = ({key: F(1)} for key in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    ab, a2b = mul(a, b), mul(a, a, b)
    result = []
    for kind in ('hard1000', 'soft_d_zero', 'soft_d_positive'):
        rows = []
        for I, J, K in product((0, 1), repeat=3):
            if kind == 'hard1000':
                cost = add(scale(ab, -I+J*K), scale(a, I*J), scale(b, I*K))
                bound = scale(ab, -1+J+K)
            else:
                cost = add(scale(a2b, J), scale(a, I*J), scale(t, I*K), scale(mul(a, t), J*K))
                bound = {} if kind == 'soft_d_zero' else scale(a2b, J)
            rows.append(dict(kind='cube', indices=[I, J, K], slack=encoded(add(cost, scale(bound, -1)))))
        for n, L in product(range(3), (0, 1)):
            if kind == 'hard1000':
                cost = add(scale(one, int(n == 2)), scale(t, n*L))
                bound = {}
            else:
                cost = add(scale(mul(a, a), int(n == 2)), scale(ab, n*L))
                bound = {} if kind == 'soft_d_zero' else scale(a2b, n+L-1)
            rows.append(dict(kind='line', indices=[n, L], slack=encoded(add(cost, scale(bound, -1)))))
        result.append(dict(case=kind, rows=rows))
    return result


def build():
    layers = [
        [cube_counts(1, *word) for word in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1))]
        + [line_counts(1, *word) for word in ((0, 0), (1, 0), (0, 1))],
        [cube_counts(2, *word) for word in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))]
        + [line_counts(2, *word) for word in ((0, 0), (1, 0), (0, 1))]]
    kernels = [[1, -1, -1, 1, 1, -1, 0], [-1, 0, 1, 0, 1, -1, 0]]
    raw = [(0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
           (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 0, 1)]
    moments = []
    for columns, kernel in zip(layers, kernels):
        matrix = [[F(0)]*5 for _ in range(5)]
        for counts, weight in zip(columns, kernel):
            row = [sum(counts[i]*raw[i][j] for i in range(8)) for j in range(5)]
            for i in range(5):
                for j in range(5):
                    matrix[i][j] += weight*row[i]*row[j]
        moments.append(matrix)
    return dict(schema='finite-causal-lab/outer-hard-universal/v1',
                normalized_variables=['a=z/x', 'b=u/x', 't=w/x'],
                domains=['0<a<1', '0<b<1', 't>0'],
                columns=layers, kernels=kernels, raw_moments=moments,
                dual_slacks=dual_slacks(),
                singular_controls=[
                    dict(name='finite_limit_requires_kernel_component',
                         matrix_constant=[[1, 0], [0, 0]], matrix_linear=[[0, 1], [1, 1]],
                         linear=[1, 0], energy_numerator=[1], energy_denominator=[1, -1],
                         energy_limit='1', derivative_limit='1', potential_limit=['1', '-1'],
                         minimum_norm_boundary_solution=['1', '0']),
                    dict(name='infinite_left_limit',
                         matrix_constant=[[1, 0], [0, 0]], matrix_linear=[[0, 1], [1, 1]],
                         linear=[0, 1], energy_numerator=[1], energy_denominator=[0, 1, -1],
                         energy_limit='+infinity', derivative_limit='-infinity'),
                    dict(name='constant_without_hard_point',
                         matrix_constant=[[0, 0], [0, 1]], matrix_linear=[[1, 0], [0, 0]],
                         linear=[0, 1], energy_numerator=[1], energy_denominator=[1],
                         energy_limit='1', derivative_limit='0', potential_limit=['0', '1'])],
                scope='Only strict hard1000, mu1<=1, nu>0,w>0 with feasible P2.')


if __name__ == '__main__':
    signal.alarm(580)
    start = time.monotonic()
    Path(sys.argv[1]).write_text(json.dumps(build(), default=str, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(status='constructed', seconds=time.monotonic()-start)))
