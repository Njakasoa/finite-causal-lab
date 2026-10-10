"""Independent exact verification; does not import the witness generator."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path
import sys


def require(value, message):
    if not value:
        raise ValueError(message)


def tensor(rows):
    result = {}
    for row in rows:
        cell = tuple(row['cell'])
        require(len(cell) == 4 and all(type(i) is int and 0 <= i < 3 for i in cell), 'cell')
        require(cell.count(2) in (1, 2) and cell not in result, 'support or duplicate')
        weight = F(row['weight'])
        require(weight > 0, 'positive weight')
        result[cell] = weight
    return result


def matrix(rows):
    require(len(rows) == 4 and all(len(row) == 3 for row in rows), 'matrix size')
    return [F(x) for row in rows for x in row]


def margins(values, layer=None):
    result = [F(0)] * 12
    for cell, weight in values.items():
        if layer is None or cell.count(2) == layer:
            for t, i in enumerate(cell):
                result[3*t+i] += weight
    return result


def laplacian(values):
    result = [[F(0) for _ in range(12)] for _ in range(12)]
    for cell, weight in values.items():
        for a, b in combinations([3*t+i for t, i in enumerate(cell)], 2):
            result[a][a] += weight
            result[b][b] += weight
            result[a][b] -= weight
            result[b][a] -= weight
    return result


def action(mat, vector):
    return [sum(a*b for a, b in zip(row, vector)) for row in mat]


def profile_constraints(delta, q):
    gh = [F(3*(q-1), 4), F(3*(q-1), 4), F(q-1, 2)] * 4
    require(all((d+g).denominator == 1 for d, g in zip(delta, gh)), 'integer degrees')
    require(all(sum(delta[3*t:3*t+3]) == 0 for t in range(4)), 'mode profile sum')
    require(sum(delta[2::3]) == 0, 'high profile sum')


def calendar(values, q, delta):
    require(all(w.denominator == 1 for w in values.values()), 'integer calendar')
    require(margins(values) == [q, q, q+1] * 4, 'calendar total margins')
    require(sum(w for e, w in values.items() if e.count(2) == 1) == 2*q-2, 'calendar layer mass')
    gh = [F(3*(q-1), 4), F(3*(q-1), 4), F(q-1, 2)] * 4
    require([a-b for a, b in zip(margins(values, 1), gh)] == delta, 'calendar profile')


def verify(doc):
    require(doc['schema'] == 1 and doc['parameters'] == dict(m=3, T=4, r=1, period=4), 'parameters')
    require(doc['compiled_formalization'] is False and doc['finite_q_optimality_claimed'] is False, 'scope')
    require(F(doc['c']) == F(4, 15), 'c')
    lower = [F(3,4), F(3,4), F(1,2)] * 4
    upper = [1-x for x in lower]
    step = tensor(doc['increment'])
    require(all(x.denominator == 1 for x in step.values()), 'integer increment')
    require(margins(step, 1) == [4*x for x in lower] and
            margins(step, 2) == [4*x for x in upper], 'increment degrees')
    base = tensor(doc['symmetric_limit'])
    expected_base = {e: F(1,16) if e.count(2) == 1 else F(1,24)
                     for e in product(range(3), repeat=4) if e.count(2) in (1,2)}
    require(base == expected_base, 'symmetric limit')
    require(len(doc['seeds']) == 4 and {x['q'] for x in doc['seeds']} == {1,2,3,4}, 'seed coverage')
    seeds = {}
    for row in doc['seeds']:
        q, residue = row['q'], row['residue']
        require(residue == q % 4, 'seed residue')
        values, delta = tensor(row['cells']), matrix(row['profile'])
        profile_constraints(delta, q)
        calendar(values, q, delta)
        require(margins(values, 1) == matrix(row['lower_degrees']) and
                margins(values, 2) == matrix(row['upper_degrees']), 'reported seed degrees')
        require(sum(x*x for x in delta) == {0:F(5,2),1:0,2:F(5,2),3:2}[residue], 'minimal seed norm')
        seeds[residue] = (q, values, delta)
    require(len(doc['limits']) == 3 and {x['residue'] for x in doc['limits']} == {0,2,3}, 'limit coverage')
    limits, constants = {}, {}
    for row in doc['limits']:
        residue = row['residue']
        values, delta = tensor(row['cells']), matrix(row['profile'])
        require(delta == seeds[residue][2], 'limit profile')
        require(margins(values, 1) == lower and margins(values, 2) == upper, 'limit degrees')
        N = sum(x*x for x in delta)
        require(N == F(row['norm_squared']), 'norm')
        laws = []
        for layer in (1,2):
            law = defaultdict(F)
            for cell, weight in values.items():
                if cell.count(2) == layer:
                    law[sum(delta[3*t+i] for t,i in enumerate(cell))] += weight
            laws.append(dict(law))
        require(laws == [{F(k): F(v) for k,v in law.items()} for law in row['layer_sum_laws']], 'sum laws')
        D = F(1,2) if residue == 3 else F(5,8)
        require(sum(s*s*w for law in laws for s,w in law.items()) == D, 'minimal variance')
        eigen = 4-D/N
        require(F(row['eigenvalue']) == eigen, 'eigenvalue')
        applied = action(laplacian(values), delta)
        require(applied == [eigen*x for x in delta], 'full eigen equation')
        require(applied == matrix(row['laplacian_profile']), 'reported Laplacian action')
        phi = F(4,15)**2 * N / (6*eigen)
        require(phi == F(row['phi']) == (F(64,10125) if residue == 3 else F(16,2025)), 'constant')
        limits[residue] = values
        constants[str(residue)] = str(phi)
    expected = {(r, e) for r in (0,2,3) for e in (F(1,2),F(1,5),F(1,17))}
    require(len(doc['regularized']) == 9 and
            {(x['residue'], F(x['epsilon'])) for x in doc['regularized']} == expected, 'regularization coverage')
    checks = 0
    for row in doc['regularized']:
        r, epsilon, D = row['residue'], F(row['epsilon']), row['denominator']
        require(type(D) is int and D > 0 and D % 4 == 0, 'regularization denominator')
        values = tensor(row['cells'])
        require(values == {e:(1-epsilon)*limits[r].get(e,0)+epsilon*w for e,w in base.items()}, 'mixture')
        block = {e:D*w for e,w in values.items()}
        require(all(w.denominator == 1 for w in block.values()), 'integer block')
        require(row['tested_remainders'] == D//4 and row['tested_blocks'] == [0,1,3], 'coverage metadata')
        q0, seed, delta = seeds[r]
        for t in range(D//4):
            for u in (0,1,3):
                grown = {e:seed.get(e,0)+t*step.get(e,0)+u*block.get(e,0) for e in base}
                calendar({e:w for e,w in grown.items() if w}, q0+4*t+D*u, delta)
                checks += 1
    require(checks == doc['recovery_calendar_checks'] == 2592, 'recovery checks')
    return dict(verified=True, seeds=4, limits=3, regularized=9,
                recovery_calendars=checks, constants=constants)


if __name__ == '__main__':
    print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())), indent=2, sort_keys=True))
