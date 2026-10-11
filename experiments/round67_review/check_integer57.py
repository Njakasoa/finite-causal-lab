"""Exact marginal identities, CP residues, and the failed simple resultant test."""
import argparse
from fractions import Fraction as F
import json
from math import comb, lcm
from pathlib import Path
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round67_review.full_stationarity import mass_polynomials, same

HERE = Path(__file__).resolve().parent


def cp_residues(profile):
    """Verify the two canonical CP congruences directly, without AR52 code."""
    l, r, a0, b0 = profile
    c = 2 * l - r
    period = lcm(3 * l, 3 * r)
    found = {Q for Q in range(period)
             if (2 * c * Q - (2 * r + 3 * a0 - 1)) % (3 * l) == 0
             and (c * Q - (r + 3 * b0 + 1)) % (3 * r) == 0}
    if not found:
        return None
    minimal = next(D for D in range(1, period + 1) if period % D == 0
                   and {(Q + D) % period for Q in found} == found)
    residues = sorted({Q % minimal for Q in found})
    assert len(residues) == 1
    return {'residue': residues[0], 'period': minimal}


def split_t(P):
    assert all(k[5] <= 1 for k in P.terms)
    return tuple(Poly({k[:5] + (0,): v for k, v in P.terms.items() if k[5] == j}) for j in (0, 1))


def univariate_bernstein(P):
    assert all(not any(k[:4]) and k[5] == 0 for k in P.terms)
    degree = max((k[4] for k in P.terms), default=0)
    # Direct a=(1+tau)/2 binomial expansion.
    power = [F(0)] * (degree + 1)
    for k, v in P.terms.items():
        for j in range(k[4] + 1):
            power[j] += v * F(comb(k[4], j), 2 ** k[4])
    values = [sum((power[j] * F(comb(i, j), comb(degree, j)) for j in range(i + 1)), F(0))
              for i in range(degree + 1)]
    return values


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'integer57_verification.json')
    args = parser.parse_args()
    started = time.monotonic()
    data = mass_polynomials(57, 1)
    alpha, rho, p, q, a, t = map(variable, range(6))
    Fh, Fp = 3 - 4 * alpha - 3 * rho - q, -1 + alpha + rho + q
    same((data['hard_base'][4] + data['hard_base'][2], data['soft_base'][2] * F(1, 2)), (Fh, Fp))
    assert data['hard_direction'][4] + data['hard_direction'][2] == 0
    same((Fh + 3 * Fp,), (-alpha + 2 * q,))

    profiles = ((5, 3, 2, 1), (4, 4, 2, 1), (5, 5, 2, 2))
    expected = ({'residue': 19, 'period': 45}, None, None)
    witnesses = ((F(11, 30), F(2, 5)), (F(1, 2), F(0)), (F(2, 5), F(3, 5)))
    records = []
    for profile, cp, (theta, phi) in zip(profiles, expected, witnesses):
        assert cp_residues(profile) == cp
        l, r, a0, b0 = profile
        assert min(l - a0, a0, r - b0, b0, l - a0 + 1, a0 - 1, r - b0 - 1, b0 + 1) > 0
        point = (F(a0, l), F(b0, r), F(1, l), F(1, r), F(1, 2), F(1, 2))
        actual = [base.evaluate(point) + direction * theta
                  for base, direction in zip(data['hard_base'], data['hard_direction'])]
        actual += [base.evaluate(point) + direction * phi
                   for base, direction in zip(data['soft_base'], data['soft_direction'])]
        assert all(m >= 0 for m in actual)
        record = {'profile': list(profile) + [1], 'CP': cp,
                  'marginal_witness': {'theta': str(theta), 'phi': str(phi), 'masses': list(map(str, actual))}}
        if cp is not None:
            replacements = (Poly(F(a0, l)), Poly(F(b0, r)), Poly(F(1, l)), Poly(F(1, r)), a, t)
            R0, R1 = split_t(data['radial'].substitute(replacements))
            T0, T1 = split_t(data['angular'].substitute(replacements))
            resultant = R1 * T0 - R0 * T1
            values = univariate_bernstein(resultant)
            assert min(values) < 0 < max(values)
            record['failed_constant_sign_resultant'] = {
                'definition': 'R1*T0-R0*T1, radial=R0+R1*t, angular=T0+T1*t',
                'power_coefficients_a': [[k[4], str(v)] for k, v in sorted(resultant.terms.items())],
                'Bernstein_on_half_to_one': list(map(str, values)),
                'conclusion': 'mixed signs; no exclusion inferred',
            }
        records.append(record)
    discarded = (F(1, 2), F(1, 4), F(1, 6), F(1, 4), F(1, 2), F(1, 2))
    rejecting_margin = data['hard_base'][4] + data['hard_base'][1]
    same((rejecting_margin,), (3 - 6 * alpha - rho + 2 * p - q,))
    assert data['hard_direction'][4] + data['hard_direction'][1] == 0
    assert rejecting_margin.evaluate(discarded) == -F(1, 6)
    report = {'status': 'PASS_EXACT_MARGINAL_AND_CP_IDENTITIES',
              'scope': 'Three marginal integer profiles; one CP profile. No stationarity exclusion.',
              'classification_is_analytic_not_a_grid': True,
              'profiles': records,
              'discarded_intermediate_profile': {'profile': [6, 4, 3, 1, 1],
                  'CP': {'residue': 1, 'period': 9}, 'margin': '-1/6',
                  'reason': 'hard line00+cube010 is negative'},
              'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'profiles'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
