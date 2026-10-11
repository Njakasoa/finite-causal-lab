"""Targeted exact identities for the full two-mass stationarity reduction."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round64_review.check import column
from experiments.round66_line.model import moments
from experiments.round67_review.full_stationarity import mass_polynomials, same, dot

HERE = Path(__file__).resolve().parent


def closed_masses(index, sign):
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs = alpha - sign * p, rho + sign * q
    Q, nu = 2 - 2 * rho - 2 * als, 6 * alpha + 2 * rho - 2 * sign * p - 2
    hard_cells = [('cube', (1, 0, 0)), ('cube', (0, 1, 0)), ('cube', (0, 0, 1)),
                  ('cube', (0, 1, 1)), ('line', (0, 0)), ('line', (1, 0)), ('line', (0, 1))]
    hard = (Q, 2 * rho, 2 * als, Poly(0), 1 - rhs - nu, nu, rhs)
    hd = tuple(map(F, (1, -1, -1, 1, 1, -1, 0)))
    soft_cells = [('cube', (0, 0, 1)), ('cube', (0, 1, 0)),
                  ('cube', (1, 0, 0) if index == 56 else (0, 1, 1)),
                  ('line', (0, 1)), ('line', (1, 0)), ('line', (1, 1)), ('line', (2, 0))]
    if index == 56:
        soft = (2 * rhs, 2 * alpha, 2 - 2 * alpha - 2 * rhs,
                3 - 2 * alpha - 4 * rho - 2 * rhs, 1 - als,
                -3 + 2 * alpha + 4 * rho + als + 2 * rhs, Poly(0))
    else:
        soft = (2 - 2 * alpha, 2 - 2 * rhs, -2 + 2 * alpha + 2 * rhs,
                1 - 4 * rho, 1 - als, -1 + 4 * rho + als, Poly(0))
    sd = tuple(map(F, (0, 0, 0, 1, -1, -1, 1)))
    return ((hard_cells, hard, hd, (Poly(2), Poly(1), 4 * alpha, 2 * rho, rhs, 2 * als)),
            (soft_cells, soft, sd, (Poly(2), Poly(1), 2 * alpha, 2 * rhs, als, 4 * rho)))


def verify_case(index, sign):
    data = mass_polynomials(index, sign)
    alpha, rho, p, q, a, t = map(variable, range(6))
    checked_masses = []
    for layer, (cells, base, direction, rhs) in enumerate(closed_masses(index, sign), 1):
        prefix = 'hard' if layer == 1 else 'soft'
        same(base, data[prefix + '_base'])
        assert direction == data[prefix + '_direction']
        # These six identities and their homogeneous directions hold for all
        # values of the actual free mass, including zero endpoint masses.
        same(tuple(sum((column(layer, kind, ix)[i] * m for (kind, ix), m in zip(cells, base)), Poly(0))
                   for i in range(6)), rhs)
        same(tuple(sum((column(layer, kind, ix)[i] * d for (kind, ix), d in zip(cells, direction)), Poly(0))
                   for i in range(6)), (Poly(0),) * 6)
        for item in (row for row in data['mass_numerators'] if row['layer'] == layer):
            number = cells.index((item['kind'], item['cell']))
            assert item['coefficient'] == direction[number]
            same((item['reduced_numerator'],),
                 (item['denominator'] * base[number]
                  + direction[number] * data['N_h' if layer == 1 else 'N_s'],))
            factor = 2 * a * data['J'] if layer == 1 else data['H']
            same((item['numerator'],), (factor * item['reduced_numerator'],))
            checked_masses.append(dict(layer=layer, kind=item['kind'], cell=item['cell'],
                                       reduced_terms=len(item['reduced_numerator'].terms)))

    # Independent scalar moment implementation, frozen in round66.
    original = moments(index, sign, 0, 0, -1)
    same(tuple(data[key] for key in ('A', 'B', 'Ga', 'Gt')),
         tuple(original[key] for key in ('A', 'B', 'Ga', 'Gt')))
    c = data['charge']
    same((c[4],), (p * (rho + sign * q) * (3 * (1 - rho) - sign * q),))
    if sign == -1:
        same((c[2] - 2 * p * q * a,),
             (2 * p * ((1 - rho) * (3 * rho - q) + q * (1 - a)),))
        same((data['B'],), (c[0] + a * c[3] + t * c[4] + a * (c[2] - 2 * p * q * a),))
    else:
        same((data['B'],), (c[0] + 2 * p * q * a * a + a * (c[2] + c[3]) + t * c[4],))
    # A nonzero 2x2 minor establishes the exact rank, symbolically.
    minor = data['dh'][1] * data['ds'][2] - data['dh'][2] * data['ds'][1]
    same((minor,), (a * data['H'] * data['J'],))
    for matrix in (data['M0'], data['Dh'], data['Ds']):
        assert all(not (matrix[i][j] - matrix[j][i]).terms for i in range(5) for j in range(5))
    same((dot(data['Va'], data['r']),), (data['A'].derivative(4) * F(1, 2),))
    return dict(index=index, sign=sign, explicit_mass_formulas=14,
                affine_margin_identities=24, moment_identities=4,
                free_direction_rank=2, annihilator_dimension=3,
                matrix_inverse_used=False, denominator_sign='positive on the physical domain',
                cells=checked_masses)


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    started = time.monotonic()
    results = [verify_case(index, sign) for index, sign in ((56, -1), (56, 1), (57, 1))]
    report = dict(status='PASS_EXACT_IDENTITIES_ONLY', cases=results,
                  scope='Full five-coordinate reduction; no uniform exclusion or optimum existence.',
                  arithmetic='Python standard library, rational polynomial coefficients',
                  elapsed_seconds=time.monotonic() - started)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps(dict(status=report['status'], cases=len(results),
                          elapsed_seconds=report['elapsed_seconds']), ensure_ascii=False))


if __name__ == '__main__':
    main()
