"""Continuous Bernstein and strict-face diagnostic, no profile grid.

The pulling triangulation is still a dependency requiring independent
coverage review before a uniform theorem is announced.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse
import hashlib
import json
import signal
import time

from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from .stronger_bound import polynomial as strong_polynomial
from .probe_closed import polynomial as weak_polynomial

HERE = Path(__file__).resolve().parent


def support(key, degree):
    exponents = (degree - sum(key[:4]),) + key[:4]
    return {i for i, value in enumerate(exponents) if value}


def physical_faces(vertices, simplex, coefficients, degree):
    anchors = [support(key, degree) for key, value in coefficients.items() if value > 0 and key[5] == 0]
    rows = []
    for n in range(1, 6):
        for face in combinations(range(5), n):
            selected = [vertices[simplex[i]] for i in face]
            strict_values = [[v[2], v[3], 2 * v[2] - v[3], 2 * v[3] - v[2]] for v in selected]
            zero_constraint = next((j for j in range(4) if all(row[j] == 0 for row in strict_values)), None)
            witnessed = any(anchor <= set(face) for anchor in anchors)
            rows.append({'face': list(face), 'positive_anchor': witnessed,
                         'zero_physical_constraint': zero_constraint,
                         'valid': witnessed or zero_constraint is not None})
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--weak', action='store_true')
    parser.add_argument('--index', type=int, choices=(218, 219))
    parser.add_argument('--sign', type=int, choices=(-1, 1))
    parser.add_argument('--output', type=Path, default=HERE / 'strong_diagnostic.json')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    cases = []
    for index in ((args.index,) if args.index else (218, 219)):
        for sign in ((args.sign,) if args.sign else (-1, 1)):
            data = domain(index, sign)
            poly = (weak_polynomial(index, sign, 'Ga', True) if args.weak
                    else strong_polynomial(index, sign)).terms
            degree = max(sum(key[:4]) for key in poly)
            contrasts = tuple(max(key[i] for key in poly) for i in (4, 5))
            rows = []
            for simplex in data['simplices']:
                vertices = [data['vertices'][i] for i in simplex]
                transformed, scale = affine_integer(poly, vertices, degree)
                coefficients, extra_scale = bernstein(transformed, degree, contrasts)
                negative = [(key, value) for key, value in coefficients.items() if value < 0]
                faces = physical_faces(data['vertices'], simplex, coefficients, degree)
                bad_faces = [face for face in faces if not face['valid']]
                payload = json.dumps([[list(key), str(value)] for key, value in sorted(coefficients.items())], separators=(',', ':'))
                rows.append({'simplex': list(simplex), 'negative_coefficients': len(negative),
                             'positive_coefficients': sum(value > 0 for value in coefficients.values()),
                             'coefficient_sha256': hashlib.sha256(payload.encode()).hexdigest(),
                             'coefficient_scale': str(scale * extra_scale),
                             'minimum_nonzero': str(F(min(coefficients.values()), scale * extra_scale)),
                             'first_negative': [[list(key), str(F(value, scale * extra_scale))]
                                                for key, value in negative[:2]],
                             'strict_faces_checked': len(faces), 'bad_physical_faces': bad_faces})
            case = {'index': index, 'sign': sign, 'parameter_degree': degree,
                    'contrast_degrees': list(contrasts), 'inequalities': data['inequalities'],
                    'vertices': data['vertices'], 'facets': data['facets'], 'simplices': data['simplices'],
                    'all_coefficients_nonnegative': not any(row['negative_coefficients'] for row in rows),
                    'all_physical_faces_witnessed': not any(row['bad_physical_faces'] for row in rows), 'rows': rows}
            cases.append(case)
            print(json.dumps({key: value for key, value in case.items()
                              if key not in ('rows', 'vertices', 'facets', 'simplices', 'inequalities')}), flush=True)
    output = {'status': 'EXACT_STRICT_FACE_DIAGNOSTIC_PENDING_COVER_AUDIT',
              'strong_fixed_layer_bound': not args.weak, 'no_uniform_exclusion_claimed_yet': True,
              'cases': cases, 'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(output, indent=2, default=str) + '\n')


if __name__ == '__main__':
    main()
