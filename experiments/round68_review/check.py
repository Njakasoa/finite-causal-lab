"""Exact independent margin formulas and the uniform two-mass identities."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round64_review.check import column, raw_sum
from experiments.round68_review.full_stationarity import (
    CONTEXTS, closed_layers, mass_polynomials, dot, matvec, same,
)
from experiments.round68_review.conditional_co import check_conditional_identities, high_bounds, a_low_bound

HERE = Path(__file__).resolve().parent


def matrix_from_explicit_masses(layers, sign):
    """Category outer products, using the displayed closed margin formulas."""
    alpha, rho, p, q, a, t = map(variable, range(6))
    als, rhs, S = alpha - sign * p, rho + sign * q, p + q
    raw = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
           (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))
    population = (q * (1 - alpha), q * alpha, p * (1 - rho), p * rho,
                  q * (1 - als), q * als, p * (1 - rhs), p * rhs)
    M = [[Poly(0) for _ in range(5)] for _ in range(5)]
    Dh = [[Poly(0) for _ in range(5)] for _ in range(5)]
    Ds = [[Poly(0) for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for j in range(5):
            M[i][j] = sum((27 * S * population[k] * (2 if k < 4 else 1)
                           * row[i] * row[j] for k, row in enumerate(raw)), Poly(0))
    for layer, (cells, base, direction, _) in enumerate(layers, 1):
        slope = 2 * q - p if layer == 1 else 2 * p - q
        change = Dh if layer == 1 else Ds
        for (kind, ix), mass, d in zip(cells, base, direction):
            row = raw_sum(layer, kind, ix)
            for i in range(5):
                for j in range(5):
                    M[i][j] -= 3 * S * slope * mass * row[i] * row[j]
                    change[i][j] -= 3 * S * slope * d * row[i] * row[j]
    for row, factor in (((q * alpha, p, p * rho, -q * als, -p * rhs), -18),
                        ((-2 * alpha, Poly(2), 2 * rho, -als, rhs), -2 * S * S)):
        for i in range(5):
            for j in range(5):
                M[i][j] += factor * row[i] * row[j]
    return M, Dh, Ds


def polynomial_digest(polys):
    content = [[[list(exponent), str(value)] for exponent, value in sorted(poly.terms.items())]
               for poly in polys]
    return hashlib.sha256(json.dumps(content, separators=(',', ':')).encode()).hexdigest()


def verify_case(index, sign, context, compare_root):
    eh, lh, order = context
    data = mass_polynomials(index, sign, *context)
    alpha, rho, p, q, a, t = map(variable, range(6))
    layers = closed_layers(index, sign, *context)
    for layer, (cells, base, direction, rhs) in enumerate(layers, 1):
        prefix = 'hard' if layer == 1 else 'soft'
        assert cells == data[prefix + '_cells']
        same(base, data[prefix + '_base'])
        assert direction == data[prefix + '_direction']
        same(tuple(sum((column(layer, kind, ix)[i] * mass
                        for (kind, ix), mass in zip(cells, base)), Poly(0)) for i in range(6)), rhs)
        same(tuple(sum((column(layer, kind, ix)[i] * d
                        for (kind, ix), d in zip(cells, direction)), Poly(0)) for i in range(6)),
             (Poly(0),) * 6)
    for explicit, returned in zip(matrix_from_explicit_masses(layers, sign),
                                  (data['M0'], data['Dh'], data['Ds'])):
        for left, right in zip(explicit, returned):
            same(left, right)
    same(matvec(data['M0'], data['V']), data['r'])
    # The y,z minor is nonzero on the physical domain, establishing rank two.
    same((data['dh'][1] * data['ds'][2] - data['dh'][2] * data['ds'][1],),
         (a * data['H'] * data['J'],))
    covector = (Poly(0), Poly(lh), Poly(0), Poly(0), Poly(1))
    same((dot(covector, data['dh']), dot(covector, data['ds'])), (Poly(0), Poly(0)))
    same((dot(covector, data['charge']), dot(covector, data['r'])),
         (data['c_scale'], data['r_scale']))
    # Independent factorization; no concavity or energy nonsingularity needed.
    factorization = (p * (1 - rho - sign * q) * (3 * rho + sign * q) if lh
                     else p * (rho + sign * q) * (3 * (1 - rho) - sign * q))
    same((data['c_scale'],), (factorization,))
    conditional = check_conditional_identities(data)
    for key, value in high_bounds(data).items():
        if key in ('lower', 'upper'):
            assert isinstance(value, Poly)
    assert isinstance(a_low_bound(data)['upper'], Poly)
    reduced = tuple(item['reduced_numerator'] for item in data['mass_numerators'])
    assert len(reduced) == 14 and len(data['nonnegative_polynomials']) == 17
    for item in data['mass_numerators']:
        layer = item['layer']
        denominator = data['theta_denominator'] if layer == 1 else data['phi_denominator']
        parameter_numerator = data['N_h'] if layer == 1 else data['N_s']
        same((item['reduced_numerator'],),
             (denominator * item['base'] + item['coefficient'] * parameter_numerator,))
        same((item['numerator'],),
             ((2 * a * data['J'] if layer == 1 else data['H']) * item['reduced_numerator'],))

    root_comparison = 'not requested'
    if compare_root:
        # Root obtains r from scalar differentiation, not this category matrix.
        from experiments.round68.model import reconstruct
        other = reconstruct(index, sign, eh, lh, -1 if context == (1, 1, 0) else order)
        for key in ('A', 'B', 'Ga', 'Gt', 'angular', 'radial', 'N_h', 'N_s'):
            same((data[key],), (other[key],))
        same(data['r'], other['r'])
        same((data['c_scale'], data['r_scale']), (other['C_t'], other['R_t']))
        assert len(other['mass_numerators']) == 14
        for ours, theirs in zip(data['mass_numerators'], other['mass_numerators']):
            assert all(ours[key] == theirs[key] for key in ('layer', 'kind', 'cell', 'coefficient'))
            same(tuple(ours[key] for key in ('base', 'denominator', 'reduced_numerator')),
                 tuple(theirs[key] for key in ('base', 'denominator', 'reduced_numerator')))
        root_comparison = 'PASS: independent scalar reconstruction agrees coefficient by coefficient'
    return dict(index=index, sign=sign, context=context,
                affine_margin_identities=24, explicit_masses=14,
                variation_rank=2, annihilator_dimension=3,
                exact_conditional_difference='PASS Shigh/A-low soft means, affine Shigh hard mean, and complete Shigh CO equation',
                coefficient_sha256=polynomial_digest(tuple(data[key] for key in
                    ('A', 'B', 'N_h', 'N_s', 'radial', 'angular')) + reduced),
                root_comparison=root_comparison)


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    parser.add_argument('--no-root-comparison', action='store_true')
    args = parser.parse_args()
    started = time.monotonic()
    cases = [verify_case(index, sign, context, not args.no_root_comparison)
             for index, contexts in CONTEXTS.items() for context in contexts for sign in (-1, 1)]
    report = dict(status='PASS_EXACT_RECONSTRUCTION', cases=cases, cases_count=len(cases),
                  explicit_mass_formulas_count=14 * len(cases),
                  arithmetic='Python standard library; exact rational polynomials',
                  scope='Full stationarity reconstruction only; no alignment or uniform exclusion.',
                  matrix_inverse_used=False, zero_masses_allowed=True, singular_matrices_allowed=True,
                  elapsed_seconds=time.monotonic() - started)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({key: report[key] for key in ('status', 'cases_count', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
