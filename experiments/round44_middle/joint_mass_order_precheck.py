"""Exact first-obstruction check for the proposed G/J mass combination.

The tested representation is -mass2 + k alphaS tau G - e alphaS tau J,
with k,e >= 0. A negative source coefficient with G-corrector <= 0 and
J-corrector >= 0 cannot be repaired. Stop at the first such witness; this
is a representation obstruction, not a physical counterexample.
"""
from fractions import Fraction as F
from math import lcm, comb
from pathlib import Path
import json
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus, scaled, times, variable, divide_linear
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from certificate_tools import digest, polynomial_digest


def common_rows(polynomials, vertices):
    n = max(sum(key[:4]) for poly in polynomials for key in poly)
    m = max(key[4] for poly in polynomials for key in poly)
    denominator = lcm(*(v.denominator for poly in polynomials for v in poly.values()))
    rows = []
    scales = []
    for poly in polynomials:
        power, first = affine_integer(poly, vertices, n, denominator)
        bern, second = integer_to_bernstein(power, n, m)
        assert integer_from_bernstein(bern, n, m) == power
        rows.append(bern)
        scales.append((first, second))
    assert all(scale == scales[0] for scale in scales)
    return n, m, scales[0], rows


def main():
    signal.alarm(520)
    start = time.monotonic()
    domains = [d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
               if d.get('event') == 'p10' and d.get('ordering') == 'A<B']
    checked = []
    witness = None
    for domain in domains:
        model = full_model(domain['s'], domain['triangle'], 'A<B', 'p10')
        alpha_s = plus(variable(0), scaled(variable(2), -domain['s']))
        gap = plus(model['NU'], scaled(model['NX'], -1))
        order = plus(model['NU'], scaled(times(variable(4), model['NX']), -1))
        polynomials = [scaled(model['hard_mass_nums'][2], -1),
                       times(alpha_s, model['hardfactor'], gap),
                       times(alpha_s, model['hardfactor'], order)]
        removed = 0
        while True:
            quotients = [divide_linear(poly, 2, 3) for poly in polynomials]
            if any(remainder for _, remainder in quotients):
                break
            polynomials = [quotient for quotient, _ in quotients]
            removed += 1
        for index, ids in enumerate(domain['simplices']):
            vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
            n, m, scales, rows = common_rows(polynomials, vertices)
            a, b, c = rows
            keys = sorted(set(a) | set(b) | set(c))
            bad = [key for key in keys if a.get(key, 0) < 0 and b.get(key, 0) <= 0 and c.get(key, 0) >= 0]
            row = {
                's': domain['s'], 'triangle': domain['triangle'], 'simplex': index,
                'vertex_indices': ids, 'vertices': [[str(v) for v in vertex] for vertex in vertices],
                'domain_digest': digest(domain), 'parameter_degree': n, 'lambda_degree': m,
                'basis_count': comb(n + 4, 4) * (m + 1),
                'common_positive_size_factors_removed': removed,
                'common_scale': list(scales),
                'polynomial_digests': [polynomial_digest(poly) for poly in polynomials],
                'unrepairable_count': len(bad),
            }
            checked.append(row)
            if bad:
                key = bad[0]
                witness = {**row, 'key': list(key), 'source': str(a.get(key, 0)),
                           'G_corrector': str(b.get(key, 0)), 'J_corrector': str(c.get(key, 0)),
                           'inequality': 'source + k G_corrector - e J_corrector < 0 for every k,e >= 0'}
                break
        if witness:
            break
    result = {
        'scope': 'first coefficient obstruction only; no assertion about physical feasibility or stationarity',
        'candidate': '-mass2 + k alphaS tau G - e alphaS tau J',
        'lambda_interval': ['0', '1'], 'checked_charts': len(checked),
        'status': 'UNREPAIRABLE_NONNEGATIVE_MULTIPLIERS' if witness else 'NO_IMMEDIATE_OBSTRUCTION',
        'charts': checked, 'witness': witness, 'elapsed_seconds': time.monotonic() - start,
    }
    (HERE / 'joint_mass_order_precheck.json').write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({key: result[key] for key in ('status', 'checked_charts', 'witness', 'elapsed_seconds')}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
