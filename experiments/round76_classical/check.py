"""Exact identities for two elementary rational SDP genericity guards.

This checks finite identities supporting the accompanying analytic proof;
it is not a compiled formalization of semidefinite duality or uniqueness.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse
import json
import time


class Q2:
    """The ordered real field Q(sqrt(2)), represented by rational pairs."""
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, other):
        other = other if isinstance(other, Q2) else Q2(other)
        return Q2(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-other if isinstance(other, Q2) else -Q2(other))

    def __mul__(self, other):
        other = other if isinstance(other, Q2) else Q2(other)
        return Q2(self.a * other.a + 2 * self.b * other.b,
                  self.a * other.b + self.b * other.a)

    __rmul__ = __mul__

    def __eq__(self, other):
        other = other if isinstance(other, Q2) else Q2(other)
        return self.a == other.a and self.b == other.b


def multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum((-1)**j * a[0][j] * determinant(
        [row[:j] + row[j+1:] for row in a[1:]]) for j in range(len(a)))


def leading_minors(a):
    return [determinant([row[:i] for row in a[:i]])
            for i in range(1, len(a) + 1)]


def dot_trace(a, b):
    return sum(a[i][j] * b[i][j] for i in range(len(a))
               for j in range(len(a)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    started = time.monotonic()
    checks = []

    # Rational data, unique irrational primal and dual optimizers.
    root = Q2(0, 1)
    x2 = [[Q2(1), root], [root, Q2(2)]]
    y2 = [[Q2(0, F(1, 2)), Q2(F(-1, 2))],
          [Q2(F(-1, 2)), Q2(0, F(1, 4))]]
    assert root * root == 2 and root != Q2(1)
    assert determinant(x2) == 0 and determinant(y2) == 0
    assert multiply(x2, y2) == [[0, 0], [0, 0]]
    assert y2[0][0] + 2 * y2[1][1] == root == x2[0][1]
    assert leading_minors([[F(1), F(0)], [F(0), F(2)]]) == [1, 2]
    assert leading_minors([[F(1), F(-1, 2)], [F(-1, 2), F(1)]]) == [1, F(3, 4)]
    checks += ['quadratic_field_identity', 'irrational_pair_KKT',
               'irrational_pair_objectives', 'irrational_pair_Slater']

    # min X11, X22=1, X12-X33=0, X PSD.
    c = [[F(1), F(0), F(0)], [F(0), F(0), F(0)], [F(0), F(0), F(0)]]
    a1 = [[F(0), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(0)]]
    a2 = [[F(0), F(1, 2), F(0)], [F(1, 2), F(0), F(0)], [F(0), F(0), F(-1)]]
    xp = [[F(2), F(1), F(0)], [F(1), F(1), F(0)], [F(0), F(0), F(1)]]
    def slack(u, v):
        return [[c[i][j] - u * a1[i][j] - v * a2[i][j]
                 for j in range(3)] for i in range(3)]
    yp = slack(F(-1), F(1))
    assert [dot_trace(a1, xp), dot_trace(a2, xp)] == [1, 0]
    assert leading_minors(xp) == [2, 1, 1]
    assert leading_minors(yp) == [1, F(3, 4), F(3, 4)]
    xstar = a1
    ystar = slack(F(0), F(0))
    assert dot_trace(c, xstar) == 0
    assert multiply(xstar, ystar) == [[0]*3 for _ in range(3)]
    assert sum(xstar[i][i] != 0 for i in range(3)) == 1
    assert sum(ystar[i][i] != 0 for i in range(3)) == 1
    checks += ['non_strict_complementarity_Slater',
               'non_strict_complementarity_KKT', 'optimal_ranks_one_plus_one']

    # The entire affine complex KKT line, verified by constant and linear parts.
    direction = [[F(0), F(0), F(0)], [F(0), F(0), F(1)], [F(0), F(1), F(0)]]
    assert dot_trace(a1, direction) == dot_trace(a2, direction) == 0
    assert dot_trace(c, direction) == 0
    assert multiply(direction, ystar) == [[0]*3 for _ in range(3)]
    # The principal (2,3) minor is exactly -t^2: a symbolic polynomial identity.
    constant_minor = xstar[1][1]*xstar[2][2] - xstar[1][2]*xstar[2][1]
    linear_minor = (xstar[1][1]*direction[2][2] + direction[1][1]*xstar[2][2]
                    - xstar[1][2]*direction[2][1] - direction[1][2]*xstar[2][1])
    quadratic_minor = direction[1][1]*direction[2][2] - direction[1][2]*direction[2][1]
    assert [constant_minor, linear_minor, quadratic_minor] == [0, 0, -1]
    checks += ['complex_KKT_affine_line', 'PSD_intersection_singleton_minor']

    document = {
        'status': 'PASS', 'checks': checks, 'check_count': len(checks),
        'arithmetic': 'fractions.Fraction and exact Q(sqrt(2)) pairs',
        'two_by_two': {'optimal_value': 'sqrt(2)', 'optimizer_field_degree': 2,
                       'both_Slater': True, 'both_optimizers_unique_analytic': True},
        'three_by_three': {'optimal_value': '0', 'primal_rank': 1, 'dual_rank': 1,
                          'both_Slater': True, 'strict_complementarity': False,
                          'both_optimizers_unique_analytic': True,
                          'complex_KKT_line': 'diag(0,1,0)+t*(E23+E32)',
                          'principal_minor_polynomial_ascending': ['0', '0', '-1']},
        'scope': 'Finite exact identities support an analytic proof. No causal theorem, generic algebraic degree, novelty or global lab exclusion follows.',
        'compiled_formalization': False,
        'elapsed_seconds': time.monotonic() - started,
        'checker_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(document, indent=2) + '\n')
    print(json.dumps(document, indent=2))


if __name__ == '__main__':
    main()
