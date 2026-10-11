"""Exact diagnostic on continuous margin domains, not an exclusion proof.

No profile grid or numeric roots. Negative Bernstein coefficients alone do
not refute polynomial positivity. Historical62 files remain read-only.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse
import json
import signal
import time

from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round62_pure_cube.universal_polynomial import moments, variable, Poly

HERE = Path(__file__).resolve().parent


def polynomial(index, sign, label, use_st):
    docs = moments(index, sign)
    a, b = variable(4), variable(5)
    combinations = {'Ga': docs['Ga'], 'Ga_half_bGb': docs['Ga'] - F(1, 2) * b * docs['Gb'],
                    'Ga_half_Gb': docs['Ga'] - F(1, 2) * docs['Gb'],
                    'Ga_plus_half_Gb': docs['Ga'] + F(1, 2) * docs['Gb'],
                    'G': docs['G']}
    poly = combinations[label]
    if not use_st:
        return poly
    # b>=1-k(1+a), k=(2q-p)/(3q), from the singleton-low equation.
    p, q, t = variable(2), variable(3), variable(5)
    numerator = 3 * q - (2 * q - p) * (1 + a) * (1 - t)
    degree = max(k[5] for k in poly.terms)
    out = Poly(0)
    for key, value in poly.terms.items():
        base = Poly({key[:5] + (0,): value})
        out += base * numerator ** key[5] * (3 * q) ** (degree - key[5])
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--label', choices=('Ga', 'Ga_half_bGb', 'Ga_half_Gb', 'Ga_plus_half_Gb', 'G'), default='Ga')
    parser.add_argument('--ST', action='store_true')
    parser.add_argument('--output', type=Path, default=HERE / 'closed_diagnostic.json')
    args = parser.parse_args()
    signal.alarm(540)
    start = time.monotonic()
    cases = []
    for index in (218, 219):
        for sign in (-1, 1):
            data = domain(index, sign)
            poly = polynomial(index, sign, args.label, args.ST).terms
            degree = max(sum(k[:4]) for k in poly)
            contrasts = tuple(max(k[i] for k in poly) for i in (4, 5))
            rows = []
            for simplex in data['simplices']:
                vertices = [data['vertices'][i] for i in simplex]
                transformed, scale = affine_integer(poly, vertices, degree)
                coefficients, extra_scale = bernstein(transformed, degree, contrasts)
                negative = [(key, value) for key, value in coefficients.items() if value < 0]
                rows.append({'simplex': list(simplex), 'negative_coefficients': len(negative),
                             'minimum_nonzero': str(F(min(coefficients.values()), scale * extra_scale)),
                             'nonzero_coefficients': len(coefficients),
                             'first_negative': [[list(key), str(F(value, scale * extra_scale))]
                                                for key, value in negative[:2]]})
            case = {'index': index, 'sign': sign, 'parameter_degree': degree,
                    'contrast_degrees': list(contrasts), 'vertices': data['vertices'],
                    'simplices': len(rows), 'all_nonnegative': not any(row['negative_coefficients'] for row in rows),
                    'negative_simplices': sum(row['negative_coefficients'] > 0 for row in rows), 'rows': rows}
            cases.append(case)
            print(json.dumps({key: value for key, value in case.items() if key not in ('rows', 'vertices')}), flush=True)
    output = {'status': 'EXACT_CONTINUOUS_DOMAIN_DIAGNOSTIC_ONLY', 'label': args.label,
              'ST_substitution': args.ST, 'no_uniform_exclusion_claimed': True,
              'cases': cases, 'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(output, indent=2, default=str) + '\n')


if __name__ == '__main__':
    main()
