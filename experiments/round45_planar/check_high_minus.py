"""Independent pair-difference40 model and direct Bernstein coefficient formula.

Only generic six-variable arithmetic is shared with the planar builder.
Neither its model construction nor its certificate construction is imported.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse
import json
import signal
import sys
import time

from planar_model import plus, scaled, times, variable

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import digest, interval_lambda
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein


def direct_coefficients(power, degree, nu_degree):
    out = {}
    for beta in product(range(degree + 1), repeat=4):
        if sum(beta) > degree:
            continue
        for j in range(nu_degree + 1):
            value = F(0)
            for key, coefficient in power.items():
                if key[4] > j or any(a > b for a, b in zip(key[:4], beta)):
                    continue
                numerator = factorial(degree - sum(key[:4]))
                for a, b in zip(key[:4], beta):
                    numerator *= factorial(b) // factorial(b - a)
                value += F(coefficient * numerator * comb(j, key[4]),
                           factorial(degree) * comb(nu_degree, key[4]))
            if value:
                out[beta + (j,)] = value
    return out


def independent_faces(coefficients, degree, vertices):
    supports = [tuple(i for i, value in enumerate((degree - sum(key[:4]),) + key[:4]) if value)
                for key in coefficients]
    null = []
    for mask in range(1, 32):
        ids = tuple(i for i in range(5) if mask & (1 << i))
        if not any(set(support) <= set(ids) for support in supports):
            null.append(mask)
    maximal = [mask for mask in null if not any(mask != other and mask & other == mask for other in null)]
    rows = []
    for mask in maximal:
        ids = [i for i in range(5) if mask & (1 << i)]
        excluded = []
        for name, row in [('p', (0, 0, 1, 0)), ('q', (0, 0, 0, 1)),
                          ('2p-q', (0, 0, 2, -1)), ('2q-p', (0, 0, -1, 2))]:
            if all(sum(F(a) * v for a, v in zip(row, vertices[i])) == 0 for i in ids):
                excluded.append(name)
        rows.append({'vertices': ids, 'excluded_by_strict_size_or_ratio': excluded})
    return rows


def reconstruct():
    model = full_model(-1, 'high', 'A<B', 'p10')
    lift = lambda poly: {key + (0,): value for key, value in poly.items()}
    # On x=w: psi_y = M_y (1,1-lambda nu,lambda,nu,1), similarly psi_z.
    shape = [{(0,) * 6: F(1)}, plus({(0,) * 6: F(1)}, scaled(times(variable(4), variable(5)), -1)),
             variable(4), variable(5), {(0,) * 6: F(1)}]
    psi_y = plus(*(times(lift(model['M'][1][j]), shape[j]) for j in range(5)))
    psi_z = plus(*(times(lift(model['M'][2][j]), shape[j]) for j in range(5)))
    by, bz = lift(model['b'][1]), lift(model['b'][2])
    beta = plus(bz, scaled(times(variable(5), by), -1))
    theta = plus(times(bz, psi_y), scaled(times(by, psi_z), -1))
    alpha_s = plus(variable(0), variable(2))
    source = plus(theta, scaled(times(alpha_s, lift(model['hardfactor']), beta), -2))
    assert min(key[2] for key in source) == 1
    assert max(sum(key[:4]) for key in source) == 6
    return source


def edge_poly(source, diagonal):
    out = {}
    for key, value in source.items():
        if not diagonal and key[4]:
            continue
        target = key[:2] + (key[2] - 1, key[3], key[5] + (key[4] if diagonal else 0))
        out[target] = out.get(target, F(0)) + value
    return {key: value for key, value in out.items() if value}


def expected_certificate():
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['event'] == 'p10' and d['ordering'] == 'A<B' and d['s'] == -1 and d['triangle'] == 'high')
    source = reconstruct()
    edges = []
    for diagonal in (False, True):
        poly = edge_poly(source, diagonal)
        n = max(sum(key[:4]) for key in poly)
        m = max(key[4] for key in poly)
        assert n == 5 and m == (2 if diagonal else 1)
        transformed = interval_lambda(poly, F(1, 3), F(1))
        rows = []
        for index, ids in enumerate(domain['simplices']):
            vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
            power, a = affine_integer(transformed, vertices, n)
            direct = direct_coefficients(power, n, m)
            coefficients, b = integer_to_bernstein(power, n, m)
            assert direct == {key: F(value, b) for key, value in coefficients.items()}
            assert integer_from_bernstein(coefficients, n, m) == power
            assert all(value > 0 for value in direct.values())
            faces = independent_faces(direct, n, vertices)
            assert all(face['excluded_by_strict_size_or_ratio'] for face in faces)
            count = comb(n + 4, 4) * (m + 1)
            rows.append({'simplex': index, 'vertex_indices': ids, 'parameter_degree': n, 'nu_degree': m,
                         'basis_count': count, 'positive_count': len(direct), 'negative_count': 0,
                         'zero_count': count - len(direct), 'positive_scale': [a, b],
                         'power_digest': digest([(list(key), value) for key, value in sorted(power.items())]),
                         'coefficient_digest': digest([(list(key), value) for key, value in sorted(coefficients.items())]),
                         'negative_examples': [], 'interior_zero_faces': faces, 'lower_endpoint_zero_faces': [],
                         'strict_for_positive_sizes_and_strict_ratio': True})
        edges.append({'edge': 'lambda=nu' if diagonal else 'lambda=0', 'charts': rows})
    return {'version': 1, 's': -1, 'triangle': 'high', 'ordering': 'A<B', 'event': 'p10',
            'scope': 'theta>2 alphaS for every 0<=lambda<=nu and 1/3<nu<1 on the necessary high-minus domain',
            'form': '(Theta - 2 alphaS tau beta)/p', 'removed_positive_factor': 'p',
            'nu_interval': ['1/3', '1'], 'domain_digest': digest(domain),
            'source_digest': digest([(list(key), str(value)) for key, value in sorted(source.items())]),
            'edges': edges, 'basis_count': sum(row['basis_count'] for item in edges for row in item['charts']),
            'positive_count': sum(row['positive_count'] for item in edges for row in item['charts'])}


def require_certificate(actual, expected):
    if actual != expected:
        raise ValueError('independently reconstructed certificate differs')


def main():
    signal.alarm(520)
    start = time.monotonic()
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificate', type=Path, default=HERE / 'high_minus_certificate.json')
    parser.add_argument('--output', type=Path, default=HERE / 'high_minus_verification.json')
    args = parser.parse_args()
    actual = json.loads(args.certificate.read_text())
    expected = expected_certificate()
    require_certificate(actual, expected)
    mutations = []
    changes = [
        ('wrong sign domain', lambda d: d.__setitem__('s', 1)),
        ('wrong nu interval', lambda d: d.__setitem__('nu_interval', ['0', '1'])),
        ('lost positive factor', lambda d: d.__setitem__('removed_positive_factor', 'q')),
        ('missing simplex', lambda d: d['edges'][0]['charts'].pop()),
        ('wrong lambda edge', lambda d: d['edges'][1].__setitem__('edge', 'lambda=1')),
        ('wrong degree', lambda d: d['edges'][0]['charts'][0].__setitem__('nu_degree', 2)),
        ('changed coefficient', lambda d: d['edges'][0]['charts'][0].__setitem__('coefficient_digest', '0' * 64)),
        ('changed scale', lambda d: d['edges'][0]['charts'][0]['positive_scale'].__setitem__(0, 1)),
        ('false zero face', lambda d: d['edges'][0]['charts'][0].__setitem__('interior_zero_faces', [{'vertices': [0], 'excluded_by_strict_size_or_ratio': []}])),
        ('changed vertices', lambda d: d['edges'][0]['charts'][0]['vertex_indices'].reverse()),
    ]
    for name, change in changes:
        altered = deepcopy(actual)
        change(altered)
        try:
            require_certificate(altered, expected)
        except ValueError:
            mutations.append(name)
        else:
            raise AssertionError('accepted mutation: ' + name)
    result = {'status': 'PASS', 'scope': 'independent pair model40, direct coefficients and all simplex zero faces',
              's': -1, 'triangle': 'high', 'basis_count': expected['basis_count'],
              'positive_count': expected['positive_count'], 'zero_count': expected['basis_count'] - expected['positive_count'],
              'charts': 6, 'edges': 2, 'mutations_rejected': mutations,
              'certificate_digest': digest(actual), 'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
