"""Reconstruct and cross-check the six planar bilinear forms, without inverses."""
from pathlib import Path
import hashlib
import json
import signal
import sys
import time

from planar_model import build, plus, scaled, times, variable, divide_linear

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model


def serial(poly):
    return [[list(key), str(value)] for key, value in sorted(poly.items())]


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def information(poly):
    minima = tuple(min(key[i] for key in poly) for i in range(6))
    stripped = {tuple(key[i] - minima[i] for i in range(6)): value for key, value in poly.items()}
    size_factors = 0
    while True:
        quotient, remainder = divide_linear(stripped, 2, 3)
        if remainder:
            break
        stripped = quotient
        size_factors += 1
    return {'terms': len(poly), 'parameter_degree': max(sum(key[:4]) for key in poly),
            'lambda_degree': max(key[4] for key in poly), 'nu_degree': max(key[5] for key in poly),
            'positive_monomial': list(minima), 'positive_size_factors': size_factors,
            'reduced_parameter_degree': max(sum(key[:4]) for key in stripped),
            'digest': digest(serial(poly)), 'reduced': serial(stripped)}


def main():
    signal.alarm(520)
    start = time.monotonic()
    records = []
    for s in (-1, 1):
        for triangle in ('low', 'high'):
            model = build(s, triangle)
            frozen = full_model(s, triangle, 'A<B', 'p10')
            convert = lambda poly: {key + (0,): value for key, value in poly.items()}
            for i in range(5):
                assert model['b'][i] == convert(frozen['b'][i])
                for j in range(5):
                    assert model['M'][i][j] == convert(frozen['M'][i][j]), (s, triangle, i, j)
            # This is exactly elimination of the amplitude between y and z, not C.
            by, bz = model['b4'][0], model['b4'][2]
            assert plus(times(model['beta'], model['psi'][0]),
                        scaled(times(by, model['gamma']), -1)) == model['Theta']
            assert model['beta'] == plus(bz, scaled(times(variable(5), by), -1))
            row = {'s': s, 'triangle': triangle, 'matrix_linear_identities': 30,
                   'planar_identities': 2, 'Psi0': [[serial(poly) for poly in line] for line in model['Psi0']],
                   'b4': [serial(poly) for poly in model['b4']],
                   'beta': serial(model['beta']), 'gamma': serial(model['gamma']),
                   'Theta': information(model['Theta']),
                   'forms': {name: information(poly) for name, poly in model['forms'].items()}}
            records.append(row)
            print(json.dumps({'s': s, 'triangle': triangle, 'identities': 32,
                              'forms': {name: {k: value[k] for k in ('terms', 'reduced_parameter_degree', 'positive_monomial', 'positive_size_factors')}
                                        for name, value in row['forms'].items()}}, sort_keys=True), flush=True)
    result = {'status': 'PASS', 'scope': 'planar model and six bilinear necessary inequalities; no physical exclusion',
              'variables': ['alpha', 'rho', 'p', 'q', 'lambda', 'nu'],
              'normalization': 'Mhat=9pq(p+q)M, bhat=3pq b, theta=Theta/(tau beta), tau=3(p+q)(2q-p)',
              'identities': sum(row['matrix_linear_identities'] + row['planar_identities'] for row in records),
              'records': records, 'elapsed_seconds': time.monotonic() - start}
    (HERE / 'planar_forms.json').write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')


if __name__ == '__main__':
    main()
