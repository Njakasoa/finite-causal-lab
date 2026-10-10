"""Bounded exact circuit analysis of the central 2+1 orbit configuration."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.round29_canonical.structure import columns, forms, nullspace, BASIS
from experiments.round21_escape.search import rref
from experiments.round19.analyze_obstruction import solve


def rank(A):
    return len(rref(A, [F(0)] * len(A))[2])


def primitive(vector):
    denominator = lcm(*(v.denominator for v in vector))
    values = [int(v * denominator) for v in vector]
    divisor = gcd(*values)
    values = [v // divisor for v in values]
    if next(v for v in values if v) < 0:
        values = [-v for v in values]
    return values


def evaluate(matrix, point):
    return sum(point[i] * matrix[i][j] * point[j]
               for i in range(5) for j in range(5))


def circuits(layer):
    cols = columns(layer, (1, 2))
    A = [[F(v) for v in row] for row in zip(*cols)]
    out = []
    for size in range(3, 8):
        for selected in combinations(range(len(cols)), size):
            sub = [[row[j] for j in selected] for row in A]
            ker = nullspace(sub)
            if len(ker) != 1 or not all(ker[0]):
                continue
            local = primitive(ker[0])
            direction = [F(0)] * len(cols)
            for j, d in zip(selected, local):
                direction[j] = F(d)
            matrix = forms(cols, [direction])[0]
            out.append(dict(support=selected, direction=direction,
                            matrix=matrix, quadratic_rank=rank(matrix)))
    return cols, A, out


def exposed_examples(cols, A, items):
    """Finite rational candidates test exposure, never energetic optimality."""
    out = []
    for item in items:
        if item['quadratic_rank'] <= 2:
            continue
        matrix = item['matrix']
        for extra in combinations([i for i in range(len(cols)) if i not in item['support']],
                                  7-len(item['support'])):
            selected = sorted(list(item['support']) + list(extra))
            if rank([[row[i] for i in selected] for row in A]) != 6:
                continue
            for x, z, u, w in product((1, 2, 3), repeat=4):
                point = list(map(F, (x, 0, z, u, w)))
                coefficient = 2 * sum(matrix[1][j] * point[j] for j in range(5))
                if not coefficient or matrix[1][1]:
                    continue
                point[1] = -evaluate(matrix, point) / coefficient
                h = [sum(a * b for a, b in zip(row, point)) for row in BASIS]
                costs = [sum(c * p for c, p in zip(col, h)) ** 2 for col in cols]
                try:
                    dual = solve([[row[i] for row in A] for i in selected],
                                 [costs[i] for i in selected])
                except ValueError:
                    continue
                slacks = [cost - sum(c * v for c, v in zip(col, dual))
                          for col, cost in zip(cols, costs)]
                if all(slacks[i] > 0 for i in range(len(cols)) if i not in selected):
                    out.append(dict(circuit=item, extended_support=selected,
                                    point=point, potential=h,
                                    lower_dual=dual, slacks=slacks))
                    break
    return out


def run():
    result = {}
    for layer in (1, 2):
        cols, A, items = circuits(layer)
        result[str(layer)] = dict(columns=cols, rank=rank(A), circuits=items,
                                 exposed=exposed_examples(cols, A, items))
    return result


if __name__ == '__main__':
    signal.alarm(460); start = time.monotonic(); result = run()
    Path(sys.argv[1]).write_text(json.dumps(result, default=str, indent=2,
                                          sort_keys=True) + '\n')
    print(json.dumps(dict(seconds=time.monotonic()-start,
        layers={name:dict(circuits=len(doc['circuits']),
                         rank_distribution={str(k):sum(c['quadratic_rank']==k for c in doc['circuits'])
                                            for k in range(1,6)},
                         exposed_nonfactorized=len(doc['exposed']))
                for name, doc in result.items()}), sort_keys=True))
