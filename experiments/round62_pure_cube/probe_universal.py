"""Exact Bernstein diagnostic; negative coefficients are not counterexamples."""
from fractions import Fraction as F
from math import comb, factorial, lcm
from pathlib import Path
import argparse
import json
import signal
import time

from .profile_domain import domain
from .universal_polynomial import moments

HERE = Path(__file__).resolve().parent


def affine_integer(poly, vertices, degree):
    scale = lcm(*(x.denominator for row in vertices for x in row))
    coefficient_scale = lcm(*(v.denominator for v in poly.values()))
    forms = []
    for axis in range(4):
        base = int(vertices[0][axis] * scale)
        forms.append([base] + [int((vertices[j + 1][axis] - vertices[0][axis]) * scale)
                               for j in range(4)])
    source = {k: int(v * coefficient_scale) * scale ** (degree - sum(k[:4]))
              for k, v in poly.items()}

    def add(left, right):
        for k, v in right.items():
            left[k] = left.get(k, 0) + v
        return {k: v for k, v in left.items() if v}

    def linear_times(p, row):
        out = {}
        for k, v in p.items():
            if row[0]:
                out[k] = out.get(k, 0) + v * row[0]
            for j in range(4):
                if row[j + 1]:
                    key = k[:j] + (k[j] + 1,) + k[j + 1:]
                    out[key] = out.get(key, 0) + v * row[j + 1]
        return {k: v for k, v in out.items() if v}

    def horner(p, axis):
        if not p:
            return {}
        if axis == 4:
            return {(0, 0, 0, 0) + k[4:]: v for k, v in p.items()}
        groups = {}
        for k, v in p.items():
            groups.setdefault(k[axis], {})[k] = v
        out = {}
        for power in range(max(groups), -1, -1):
            out = linear_times(out, forms[axis])
            if power in groups:
                out = add(out, horner(groups[power], axis + 1))
        return out

    return horner(source, 0), coefficient_scale * scale ** degree


def bernstein(poly, degree, contrast_degrees=(3, 3)):
    # Multiply coefficients by degree! and binomial denominator lcms.
    out = {}
    contrast_scale = [lcm(*(comb(n, j) for j in range(n + 1))) for n in contrast_degrees]
    for k, v in poly.items():
        factor = factorial(degree - sum(k[:4]))
        for power in k[:4]:
            factor *= factorial(power)
        for i in range(k[4], contrast_degrees[0] + 1):
            for j in range(k[5], contrast_degrees[1] + 1):
                key = k[:4] + (i, j)
                value = v * factor
                value *= comb(i, k[4]) * (contrast_scale[0] // comb(contrast_degrees[0], k[4]))
                value *= comb(j, k[5]) * (contrast_scale[1] // comb(contrast_degrees[1], k[5]))
                out[key] = out.get(key, 0) + value
    out = {k: v for k, v in out.items() if v}
    for axis in range(4):
        groups = {}
        for k, v in out.items():
            groups.setdefault(k[:axis] + k[axis + 1:], {})[k[axis]] = v
        out = {}
        for other, values in groups.items():
            for i in range(degree - sum(other[:3]) + 1):
                value = sum(v * comb(i, j) for j, v in values.items() if j <= i)
                if value:
                    out[other[:axis] + (i,) + other[axis:]] = value
    return out, factorial(degree) * contrast_scale[0] * contrast_scale[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--index', type=int, choices=(78, 79, 218, 219), default=78)
    parser.add_argument('--sign', type=int, choices=(-1, 1), default=-1)
    parser.add_argument('--output', type=Path, default=HERE / 'universal_attempt.json')
    args = parser.parse_args()
    signal.alarm(540)
    start = time.monotonic()
    poly = moments(args.index, args.sign)['G'].terms
    degree = max(sum(k[:4]) for k in poly)
    data = domain(args.index, args.sign)
    print(json.dumps({'index': args.index, 'sign': args.sign, 'vertices': len(data['vertices']),
                      'simplices': len(data['simplices']), 'degree': degree}), flush=True)
    if any(len(simplex) != 5 for simplex in data['simplices']):
        out = {'status': 'LOWER_DIMENSIONAL_DIAGNOSTIC_ONLY', 'index': args.index,
               'sign': args.sign, 'vertices': data['vertices'], 'simplices': data['simplices'],
               'claim': 'No four-dimensional Bernstein transform attempted.',
               'elapsed_seconds': time.monotonic() - start}
        args.output.write_text(json.dumps(out, indent=2, default=str) + '\n')
        return
    rows = []
    for number, simplex in enumerate(data['simplices']):
        vertices = [data['vertices'][i] for i in simplex]
        transformed, scale = affine_integer(poly, vertices, degree)
        values, extra_scale = bernstein(transformed, degree)
        negative = [(k, v) for k, v in values.items() if v < 0]
        total_coefficients = comb(degree + 4, 4) * 16
        zero_coefficients = total_coefficients - len(values)
        rows.append({'simplex': list(simplex), 'negative_coefficients': len(negative),
                     'nonzero_coefficients': len(values),
                     'zero_coefficients': zero_coefficients,
                     'minimum': str(F(min([0, *values.values()]) if zero_coefficients else min(values.values()), scale * extra_scale)),
                     'maximum': str(F(max([0, *values.values()]) if zero_coefficients else max(values.values()), scale * extra_scale)),
                     'first_negative': [[list(k), str(F(v, scale * extra_scale))]
                                        for k, v in negative[:3]]})
        print(number, len(negative), flush=True)
    out = {'status': 'EXACT_BERNSTEIN_DIAGNOSTIC_ONLY', 'claim': 'No uniform exclusion yet.',
           'index': args.index, 'sign': args.sign, 'degree': degree, 'vertices': data['vertices'],
           'simplices': len(data['simplices']), 'rows': rows, 'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(out, indent=2, default=str) + '\n')


if __name__ == '__main__':
    main()
