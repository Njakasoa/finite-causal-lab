"""One size-balanced mass correction on the complete necessary nu interval."""
from fractions import Fraction as F
from pathlib import Path
from math import comb, factorial, lcm
import argparse
import json
import signal
import sys
import time

from critical_model import model, ROOT
from inspect_critical import reduction
from elevate_degree import elevate
from balanced_terminal import multiplier
from conditional_terminal import interval

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round46'))
from reverse_low_plus import restrict_nu
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import digest, polynomial_digest, zero_faces
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from polynomial_exact import plus, scaled, times, variable, constant, evaluate


def at_prescribed_point(coefficients, n, m, a, b):
    # Exact evaluation at bary=(5,12,5,1,0)/23,t=1/2, with one
    # common denominator.  This explicitly checks the reported scales.
    numerators = (5, 12, 5, 1, 0)
    numerator = 0
    for key, value in coefficients.items():
        alpha = (n - sum(key[:4]),) + key[:4]
        if alpha[4]:
            continue
        weight = factorial(n)
        for power, coordinate in zip(alpha, numerators):
            weight = weight // factorial(power)
        weight *= comb(m, key[4])
        for power, coordinate in zip(alpha, numerators):
            weight *= coordinate ** power
        numerator += value * weight
    return F(numerator, a * b * 23 ** n * 2 ** m)


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'conditional_critical.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    critical, denpower = restrict_nu(data['critical'])
    cp, cfactors = reduction(critical)
    assert cfactors == {'positive_monomial': [0] * 5, 'positive_total_factors': 1}
    n, m = max(sum(key[:4]) for key in cp), max(key[4] for key in cp)
    assert (n, m, denpower) == (23, 6, 6)
    cpower, ca = affine_integer(cp, vertices, n)
    c, b = integer_to_bernstein(cpower, n, m)
    assert integer_from_bernstein(c, n, m) == cpower
    al, rho, p, q, nu = [variable(i) for i in range(5)]
    v0 = plus(scaled(al, 6), scaled(rho, 3), scaled(p, -2), q, constant(-3))
    H = scaled(plus(data['R'][4], times(v0, data['source']['hardfactor'], data['NX'])), -1)
    hchanged, hdenpower = restrict_nu(H)
    assert hdenpower == 4
    R = plus(p, scaled(q, 4))
    hp, hfactors = reduction(times(hchanged, R, R))
    assert hfactors == {'positive_monomial': [0] * 5, 'positive_total_factors': 1}
    hn = max(sum(key[:4]) for key in hp)
    assert hn == 16
    hpower, ha = affine_integer(hp, vertices, hn)
    hpower = multiplier(hpower, 3, 2)
    ha *= 30 ** 3
    h, hb = integer_to_bernstein(hpower, n, m)
    assert hb == b and integer_from_bernstein(h, n, m) == hpower
    feasible = interval(c, h, ca, ha)
    scale = lcm(ca, ha)
    combined = {key: value for key in set(c) | set(h)
                if (value := c.get(key, 0) * (scale // ca) + h.get(key, 0) * (scale // ha))}
    expected_power = {key: value for key in set(cpower) | set(hpower)
                      if (value := cpower.get(key, 0) * (scale // ca) + hpower.get(key, 0) * (scale // ha))}
    assert integer_from_bernstein(combined, n, m) == expected_power
    bad = [(list(key), value) for key, value in sorted(combined.items()) if value < 0]
    faces = zero_faces(combined, n, vertices) if not bad else []
    strict = not bad and all(face['excluded_by_strict_size_or_ratio'] for face in faces)
    # Independent rational evaluation also checks the elevation scale24.
    bary = (F(5, 23), F(12, 23), F(5, 23), F(1, 23), F(0))
    parameters = tuple(sum(weight * vertex[j] for weight, vertex in zip(bary, vertices)) for j in range(4))
    Tval, Rval = parameters[2] + parameters[3], parameters[2] + 4 * parameters[3]
    nuval = (Tval + 3 * parameters[3] * F(1, 2)) / Rval
    point = parameters + (nuval,)
    expected_c = Rval ** 6 * evaluate(data['critical'], point) / Tval
    actual_c = at_prescribed_point(c, n, m, ca, b)
    elevated = elevate(c, n)
    actual_elevated = at_prescribed_point(elevated, n + 1, m, ca, (n + 1) * b)
    assert actual_c == actual_elevated == expected_c, 'explicit positive scale, including factor24'
    expected_combined = Rval ** 6 / Tval * (evaluate(data['critical'], point) + Tval ** 3 * bary[2] ** 2 * evaluate(H, point))
    actual_combined = at_prescribed_point(combined, n, m, scale, b)
    assert actual_combined == expected_combined, 'mass correction normalization'
    count = comb(n + 4, 4) * (m + 1)
    report = {
        'status': 'CONDITIONAL_POSITIVE_PENDING_INDEPENDENT_CHECK' if strict else 'CONDITIONAL_REPRESENTATION_FAILED',
        'scope': 'Cnu+(p+q)^3 beta2^2 H; H=-Rw-v0 tau NX. Sign implication requires physical NX>0, not assumed by this coefficient calculation.',
        'domain_digest': digest(domain), 'vertex_indices': ids, 's': 1, 'triangle': 'low',
        'ordering': 'A<B', 'event': 'p10', 'simplex': 1, 'nu_map': '(p+q+3q t)/(p+4q)',
        't_interval': ['0', '1'], 'parameter_degree': n, 'nu_degree': m,
        'basis_count': count, 'positive_count': sum(value > 0 for value in combined.values()),
        'zero_count': count - len(combined), 'negative_count': len(bad), 'negative_examples': bad[:8],
        'coefficient_interval': feasible, 'interior_zero_faces': faces,
        'strict_for_positive_sizes_and_strict_ratio': strict, 'positive_scale': [scale, b],
        'critical_digest': polynomial_digest(data['critical']), 'mass_obstruction_digest': polynomial_digest(H),
        'critical_coefficient_digest': digest([(list(key), value) for key, value in sorted(c.items())]),
        'correction_coefficient_digest': digest([(list(key), value) for key, value in sorted(h.items())]),
        'coefficient_digest': digest([(list(key), value) for key, value in sorted(combined.items())]),
        'power_digest': digest([(list(key), value) for key, value in sorted(expected_power.items())]),
        'rational_evaluation': {'parameters': list(map(str, parameters)), 't': '1/2', 'nu': str(nuval),
                                'critical': str(actual_c), 'elevated_critical': str(actual_elevated),
                                'combined': str(actual_combined), 'factor24_verified': True},
        'elapsed_seconds': time.monotonic() - start,
    }
    args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(report, sort_keys=True))


if __name__ == '__main__':
    main()
