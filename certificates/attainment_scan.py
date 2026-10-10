"""Independent exact checks of stored linear systems, without a simplex solver.

These checks validate the archived systems and their certificates. They do not
certify that the exploration covered every parameter or encoded every orbit.
"""
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys


def require(value, message):
    if not value:
        raise ValueError(message)


def check_linear(A, b, certificate):
    require(len(A) == len(b) and bool(A), 'linear row dimensions')
    n = len(A[0])
    require(all(len(row) == n for row in A), 'linear column dimensions')
    if certificate['feasible']:
        w = list(map(F, certificate['weights']))
        require(len(w) == n and all(x >= 0 for x in w), 'primal weights')
        require(all(sum(a*x for a, x in zip(row, w)) == rhs
                    for row, rhs in zip(A, b)), 'primal equality')
        return 'feasible'
    y = list(map(F, certificate['dual']))
    require(len(y) == len(A), 'dual dimension')
    require(all(sum(y[i]*A[i][j] for i in range(len(A))) >= 0
                for j in range(n)), 'Farkas column inequality')
    value = sum(x*rhs for x, rhs in zip(y, b))
    require(value == F(certificate['dual_value']) and value < 0, 'strict Farkas separation')
    return 'infeasible'


def verify_record(doc):
    require(doc['status'] == 'verified_exact_linear_system', 'archive status')
    A = [[F(x) for x in row] for row in doc['A']]
    b = list(map(F, doc['b']))
    end = doc['margin_count']
    require(type(end) is int and 0 < end <= len(A), 'margin row count')
    margins = check_linear(A[:end], b[:end], doc['margins'])
    if margins == 'infeasible':
        require(doc.get('joint') is None, 'infeasible margins should end exploration')
        return 'margin_obstruction'
    joint = check_linear(A, b, doc['joint'])
    return 'attained' if joint == 'feasible' else 'eigen_obstruction'


def verify(path):
    counts = Counter(verify_record(json.loads(line)) for line in path.read_text().splitlines())
    return dict(records=sum(counts.values()), **dict(sorted(counts.items())),
                scope='stored rational systems only; not a proof of parameter or orbit coverage')


if __name__ == '__main__':
    print(json.dumps(verify(Path(sys.argv[1])), indent=2, sort_keys=True))
