"""Exact audit of Claude45 U/W/G/F formulas against the corrected pair model.

No scan, C elimination, or inverse is used. Also inspect whether F(1)>=0
can occur on the four frozen necessary domains, using low-degree Bernstein.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time

from planar_model import plus, scaled, times, variable, constant

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import chart_certificate, digest


def serial(poly):
    return [[list(key), str(value)] for key, value in sorted(poly.items())]


def audit_model(s, triangle):
    frozen = full_model(s, triangle, 'A<B', 'p10')
    lift = lambda poly: {key + (0,): value for key, value in poly.items()}
    alpha, rho, p, q, lam, nu = [variable(i) for i in range(6)]
    one = constant(1)
    total = plus(p, q)
    alpha_s = plus(alpha, scaled(p, -s))
    rho_s = plus(rho, scaled(q, s))
    kappa = plus(alpha, rho_s)
    y = plus(one, scaled(times(lam, nu), -1))
    shape = (one, y, lam, nu, one)
    tau = lift(frozen['hardfactor'])
    soft_tau = scaled(times(total, plus(scaled(p, 2), scaled(q, -1))), 3)
    mass_v = plus(scaled(alpha, 6), scaled(rho, 3), scaled(p, -2 * s), scaled(q, s), constant(-3))
    # pq times the physical rank-one P; the y coefficient is p, hence r.
    p_hat = plus(times(q, alpha), times(p, y), times(p, rho, lam),
                 scaled(times(q, alpha_s, nu), -1), scaled(times(p, rho_s), -1))
    w_hat = plus(scaled(alpha, -2), scaled(y, 2), scaled(times(rho, lam), 2),
                 scaled(times(alpha_s, nu), -1), rho_s)
    # All Phi/G expressions below are multiplied by tM=9pq(p+q).
    phi_u = plus(scaled(times(q, total, nu), 18), scaled(times(total, total, y), -6),
                 scaled(times(q, p_hat), 18), scaled(times(total, total, w_hat), 2))
    phi_w = plus(scaled(tau, 2), scaled(times(soft_tau, plus(one, scaled(lam, -1), times(lam, nu))), 2),
                 scaled(times(p, p_hat), 18), scaled(times(total, total, w_hat), -2))
    correction = scaled(times(soft_tau, plus(kappa, constant(-1)), plus(one, scaled(lam, -1))), 2) if triangle == 'high' else {}
    row = lambda matrix, i: plus(*(times(lift(matrix[i][j]), shape[j]) for j in range(5)))
    psi = [row(frozen['M'], i) for i in range(5)]
    identities = []

    def check(name, left, right):
        difference = plus(left, scaled(right, -1))
        identities.append({'name': name, 'status': 'PASS' if not difference else 'FAIL',
                           'difference': serial(difference)})

    theta_normal = (times(lam, nu), constant(-1), scaled(nu, -1), scaled(lam, -1), one)
    eta_normal = (constant(-1), {}, {}, {}, one)
    for i in range(5):
        check('theta normal row ' + str(i), row(frozen['Mt'], i), times(tau, theta_normal[i]))
        check('eta normal row ' + str(i), row(frozen['Me'], i), times(tau, eta_normal[i]))
    check('U factorization', psi[3], times(alpha_s, phi_u))
    check('W factorization', psi[4], plus(times(rho_s, phi_w), scaled(times(tau, mass_v), -1), scaled(correction, -1)))
    fa = plus(constant(3), scaled(alpha, -3), scaled(p, s))
    gr = plus(constant(3), scaled(rho, -3), scaled(q, -s))
    check('U constant', scaled(times(total, lift(frozen['b'][3])), 3), scaled(times(total, q, alpha_s, fa), 3))
    check('W constant', scaled(times(total, lift(frozen['b'][4])), 3), scaled(times(total, p, rho_s, gr), 3))
    g = plus(scaled(times(total, plus(p, times(q, alpha), scaled(times(p, rho), -1), scaled(times(p, q), -s))), 18),
             scaled(times(total, plus(scaled(times(p, rho), 3), scaled(p, -2), q), lam), 6),
             scaled(times(total, plus(q, scaled(times(q, alpha), -1), scaled(times(p, q), s)), nu), 18))
    check('G rank-one cancellation', plus(phi_u, phi_w), g)
    mixed_u = {key[:4] + (0, 0): value for key, value in phi_u.items() if key[4:] == (1, 1)}
    check('U lambda-nu coefficient', mixed_u, plus(scaled(times(total, total), 2), scaled(times(p, q), -18)))
    check('U negative mixed coefficient identity', mixed_u,
          plus(scaled(times(plus(scaled(p, 2), scaled(q, -1)), plus(scaled(q, 2), scaled(p, -1))), -1), scaled(times(p, q), -9)))
    dn = plus(total, scaled(times(q, alpha), -1), scaled(times(p, rho), -1))
    # Fhat=3p q^2 F, including its affine lambda coefficient.
    f0 = plus(scaled(times(alpha, q, q), 6), scaled(times(plus(scaled(q, 2), scaled(p, -1)), plus(q, scaled(dn, 2))), -1))
    f1 = plus(scaled(times(p, q, rho), 6), scaled(times(total, plus(q, dn)), -2))
    fhat = plus(f0, times(f1, lam))
    fend = plus(scaled(times(alpha, q), 12), scaled(times(rho, p), 12), scaled(q, -10), scaled(p, -7))
    check('F(1) closed form', plus(f0, f1), times(q, fend))
    # Original claimed 3l F(0), after multiplying by p^2 q^2.
    claimed_f0 = plus(scaled(times(alpha, q, q), 6),
                      scaled(times(plus(scaled(q, 2), scaled(p, -1)),
                                   plus(scaled(q, 3), scaled(p, 2), scaled(times(q, alpha), -2), scaled(times(p, rho), -2))), -1))
    check('F(0) closed form', f0, claimed_f0)
    a_clear = plus(plus(scaled(q, 2), scaled(p, -1)), times(total, lam), scaled(times(q, nu), 3))
    left = plus(times(q, rho_s, g), scaled(times(q, correction), -1),
                scaled(times(q, rho_s, tau, plus(one, scaled(lam, 2))), -1),
                scaled(times(total, dn, a_clear, rho_s), -6))
    high_f_correction = scaled(times(q, plus(scaled(p, 2), scaled(q, -1)), plus(kappa, constant(-1)), plus(one, scaled(lam, -1))), 2) if triangle == 'high' else {}
    right = plus(scaled(times(total, plus(times(rho_s, fhat), scaled(high_f_correction, -1))), 3),
                 scaled(times(p, q, total, rho_s, plus(one, scaled(rho_s, -1)), plus(nu, constant(-1))), -18))
    check('F-star main affine identity', left, right)
    # Extra formula from section5, checked only where its expression is supplied.
    if triangle == 'low':
        first = plus(scaled(times(rho, plus(one, scaled(rho, -1)), plus(one, scaled(lam, 2))), 2),
                     scaled(times(rho, alpha_s, plus(one, scaled(nu, -1))), -2))
        second = plus(scaled(times(plus(one, scaled(rho, -1)), plus(one, scaled(kappa, -1))), 2),
                      times(plus(times(plus(one, scaled(rho, -1)), plus(constant(6), scaled(rho, 4))), scaled(alpha_s, -2)), lam),
                      scaled(times(rho, alpha_s, nu), 2), scaled(times(plus(one, scaled(rho, -1)), lam, nu), -2))
        omega = plus(times(tau, first), times(soft_tau, second))
        check('Omega-rho low', plus(psi[2], scaled(times(rho, psi[1]), -1)), omega)
    return {'s': s, 'triangle': triangle, 'identities': identities,
            'passed': sum(item['status'] == 'PASS' for item in identities),
            'failed': sum(item['status'] == 'FAIL' for item in identities)}


def endpoint_test():
    # -3pq F(1), in the frozen five-variable parameter format.
    source = {(1, 0, 0, 1, 0): F(-12), (0, 1, 1, 0, 0): F(-12),
              (0, 0, 0, 1, 0): F(10), (0, 0, 1, 0, 0): F(7)}
    domains = [d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
               if d.get('event') == 'p10' and d.get('ordering') == 'A<B']
    records = []
    for domain in domains:
        rows = []
        for index, ids in enumerate(domain['simplices']):
            vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
            chart = chart_certificate(source, vertices, F(0), F(1), False)
            rows.append({'simplex': index, 'vertex_indices': ids, **chart})
        records.append({'s': domain['s'], 'triangle': domain['triangle'], 'domain_digest': digest(domain),
                        'charts': rows, 'strict_charts': sum(row['strict_for_positive_sizes_and_strict_ratio'] for row in rows),
                        'nonnegative_charts': sum(not row['negative_examples'] for row in rows)})
    return records


def main():
    signal.alarm(520)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'claude_formula_audit.json')
    args = parser.parse_args()
    start = time.monotonic()
    records = [audit_model(s, triangle) for s in (-1, 1) for triangle in ('low', 'high')]
    endpoint = endpoint_test()
    result = {'scope': 'Claude45 exact symbolic audit, corrected physical rank-one y coefficient r; F endpoint on necessary domains',
              'status': 'PASS' if not sum(row['failed'] for row in records) else 'FORMULA_ERRORS_FOUND',
              'identities_passed': sum(row['passed'] for row in records),
              'identities_failed': sum(row['failed'] for row in records),
              'records': records, 'negative_F1_test': endpoint, 'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'identities_passed': result['identities_passed'],
                      'identities_failed': result['identities_failed'],
                      'F1_negative': [{'s': row['s'], 'triangle': row['triangle'], 'strict': row['strict_charts'],
                                       'nonnegative': row['nonnegative_charts'], 'charts': len(row['charts'])} for row in endpoint],
                      'elapsed_seconds': result['elapsed_seconds']}, sort_keys=True))


if __name__ == '__main__':
    main()
