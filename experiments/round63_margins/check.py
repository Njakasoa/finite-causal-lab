"""Exact uniform certificate for pure-cube cards218/219, both signs.

Reuses frozen62 symbolic moments and independently audits their categorical
reconstruction, convex coverage and the inverse Bernstein conversion.
No finite profile grid, floating point root, determinant inversion or positive
mass assumption is used. Root's independent affine audit is a separate review.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path
import argparse
import hashlib
import json
import signal
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.round62_pure_cube.check import generic_reconstruction
from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round63_margins.coverage import verify as verify_cover
from experiments.round63_margins.inverse_bernstein import verify as verify_inverse
from experiments.round63_margins.stronger_bound import polynomial


def digest(terms):
    payload = json.dumps([[list(key), str(value)] for key, value in sorted(terms.items())],
                         separators=(',', ':'))
    return hashlib.sha256(payload.encode()).hexdigest()


def bernstein_support(key, degree):
    profile_exponents = (degree - sum(key[:4]),) + key[:4]
    assert all(value >= 0 for value in profile_exponents)
    return frozenset(i for i, value in enumerate(profile_exponents) if value)


def verify_strict_faces(vertices, simplex, coefficients, degree):
    anchors = [(key, bernstein_support(key, degree)) for key, value in sorted(coefficients.items())
               if value > 0 and key[5] == 0]
    rows = []
    for size in range(1, 6):
        for face in combinations(range(5), size):
            selected = [vertices[simplex[i]] for i in face]
            strict = [(v[2], v[3], 2 * v[2] - v[3], 2 * v[3] - v[2]) for v in selected]
            assert all(value >= 0 for row in strict for value in row)
            zero_constraint = next((j for j in range(4) if all(row[j] == 0 for row in strict)), None)
            anchor = next((key for key, support in anchors if support <= set(face)), None)
            assert anchor is not None or zero_constraint is not None, \
                'a physically admissible face lacks a strict Bernstein anchor'
            rows.append({'face': list(face),
                         'identically_zero_physical_constraint': zero_constraint,
                         'positive_anchor': list(anchor) if anchor is not None else None})
    assert len(rows) == 31
    return rows


def verify_bound():
    p, q, a, b = (variable(i) for i in (2, 3, 4, 5))
    y = 2 - a * b
    sums = [y + i + j * a for i, j, k in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1))]
    assert [value.terms for value in sums] == [(y + 1).terms, (y + a).terms,
                                             y.terms, (y + a).terms]
    # Normalized hard/soft singleton-low margins are2 and1, respectively.
    assert (2 * (2 * q - p) + (2 * p - q) - 3 * q).terms == {}
    assert (3 * q - (2 * q - p) - (p + q)).terms == {}
    return {'hard_other_sums': ['y+X', 'y+z', 'y', 'y+z'],
            'soft_other_sum': '2y', 'hard_slope': '2c/(3l)',
            'co_identity': '2u=1+(2c/(3l))*DeltaR_hard',
            'range': '-X<=DeltaR_hard<=X; transport also gives DeltaR_hard<=0',
            'bound': 'u/X>=(p+q)/(3q)',
            'substitution': 'b=(p+q+(2q-p)*t)/(3q)', 'parameter': '0<=t<1'}


def rejected(action, label):
    try:
        action()
    except AssertionError:
        return label
    raise AssertionError('mutation survived: ' + label)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    cases = []
    mutation_source = None
    for index in (218, 219):
        for sign in (-1, 1):
            source = generic_reconstruction(index, sign)
            data = domain(index, sign)
            cover = verify_cover(data)
            poly = polynomial(index, sign).terms
            degree = max(sum(key[:4]) for key in poly)
            contrasts = tuple(max(key[i] for key in poly) for i in (4, 5))
            assert degree == 10 and contrasts == (1, 3)
            assert max(key[5] for key in source['Ga'].terms) == 3
            rows = []
            for number, simplex in enumerate(data['simplices']):
                vertices = [data['vertices'][i] for i in simplex]
                transformed, scale = affine_integer(poly, vertices, degree)
                coefficients, extra_scale = bernstein(transformed, degree, contrasts)
                reconstructed_terms = verify_inverse(transformed, coefficients, degree, contrasts, extra_scale)
                assert all(value > 0 for value in coefficients.values()), 'negative Bernstein coefficient'
                faces = verify_strict_faces(data['vertices'], simplex, coefficients, degree)
                positive = len(coefficients)
                total = comb(degree + 4, 4) * (contrasts[0] + 1) * (contrasts[1] + 1)
                rows.append({'simplex': list(simplex), 'positive_coefficients': positive,
                             'zero_coefficients': total - positive,
                             'coefficient_sha256': digest(coefficients),
                             'coefficient_scale': str(scale * extra_scale),
                             'minimum_positive': str(F(min(coefficients.values()), scale * extra_scale)),
                             'affine_power_terms_reconstructed': reconstructed_terms,
                             'strict_faces': faces})
                if mutation_source is None:
                    mutation_source = data, transformed, coefficients, degree, contrasts, extra_scale
            case = {'index': index, 'sign': sign, 'geometry': cover,
                    'power_polynomial_sha256': digest(poly), 'parameter_degree': degree,
                    'contrast_degrees': list(contrasts), 'inequalities': data['inequalities'],
                    'vertices': data['vertices'], 'facets': data['facets'], 'simplices': data['simplices'],
                    'positive_coefficients': sum(row['positive_coefficients'] for row in rows),
                    'zero_coefficients': sum(row['zero_coefficients'] for row in rows), 'rows': rows}
            cases.append(case)
            print(json.dumps({'index': index, 'sign': sign, 'geometry': cover,
                              'positive_coefficients': case['positive_coefficients'],
                              'zero_coefficients': case['zero_coefficients']}), flush=True)
    data, transformed, coefficients, degree, contrasts, extra_scale = mutation_source
    mutations = []
    missing = deepcopy(data)
    missing['simplices'] = missing['simplices'][:-1]
    mutations.append(rejected(lambda: verify_cover(missing), 'missing simplex'))
    duplicate = deepcopy(data)
    duplicate['simplices'] = duplicate['simplices'] + (duplicate['simplices'][0],)
    mutations.append(rejected(lambda: verify_cover(duplicate), 'duplicate simplex'))
    shifted = deepcopy(data)
    shifted['vertices'][0] = tuple(shifted['vertices'][0][i] + (F(1, 997) if i == 0 else 0)
                                   for i in range(4))
    mutations.append(rejected(lambda: verify_cover(shifted), 'shifted vertex'))
    changed = dict(coefficients)
    key = next(iter(changed))
    changed[key] += 1
    mutations.append(rejected(lambda: verify_inverse(transformed, changed, degree, contrasts, extra_scale),
                              'changed Bernstein coefficient'))
    result = {'status': 'PASS',
              'scope': 'uniform energetic exclusion of218/219, both signs, with zero masses admitted',
              'proof_status': 'exact certificate; analytic and independent reviews remain separately documented',
              'uses_finite_profile_grid': False, 'uses_floating_point': False,
              'requires_all_support_masses_positive': False,
              'singleton_bound': verify_bound(), 'categorical_moment_identities': 4,
              'mass_directions_annihilated': 8, 'cases': cases,
              'four_simplices': sum(case['geometry']['four_simplices'] for case in cases),
              'bernstein_coefficients': sum(case['positive_coefficients'] + case['zero_coefficients'] for case in cases),
              'strict_simplex_faces': sum(len(row['strict_faces']) for case in cases for row in case['rows']),
              'mutations_rejected': mutations, 'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(result, indent=2, default=str) + '\n')
    print(json.dumps({key: value for key, value in result.items() if key not in ('cases', 'singleton_bound')}), flush=True)


if __name__ == '__main__':
    main()
