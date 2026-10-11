"""Match the mass size order; retain the failed order-corrector trial separately."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse
import json
import signal
import sys
import time

from critical_model import model, ROOT
from terminal_structure import terminal
from conditional_terminal import interval

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import strip_positive_size, digest
from bernstein_exact import affine_integer, integer_to_bernstein
from polynomial_exact import plus, scaled, times, variable, constant


def multiplier(power, size_degree, beta2_degree):
    # On this exact chart p+q=beta1/5+beta3/6.  The positive
    # denominator30^size_degree is carried by the scale, never discarded.
    out = {}
    for key, value in power.items():
        for j in range(size_degree + 1):
            target = (key[0] + size_degree - j, key[1] + beta2_degree,
                      key[2] + j, key[3], key[4])
            out[target] = out.get(target, 0) + value * comb(size_degree, j) * 6 ** (size_degree - j) * 5 ** j
    return {key: value for key, value in out.items() if value}


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'balanced_terminal.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    assert [v[2] + v[3] for v in vertices] == [0, F(1, 5), 0, F(1, 6), 0]
    al, rho, p, q, nu = [variable(i) for i in range(5)]
    v0 = plus(scaled(al, 6), scaled(rho, 3), scaled(p, -2), q, constant(-3))
    H = scaled(plus(data['R'][4], times(v0, data['source']['hardfactor'], data['NX'])), -1)
    critical, removed = strip_positive_size(terminal(data['critical']))
    assert removed == 1
    n = max(sum(key[:4]) for key in critical)
    power, ca = affine_integer(critical, vertices, n)
    c, cb = integer_to_bernstein(power, n, 0)
    rows = []
    for name, source, size_degree, beta2_degree in [('T^3 beta2^2 H', H, 3, 2),
                                                   ('-T^4 beta2^4 J', scaled(data['order'], -1), 4, 4)]:
        poly, factors = strip_positive_size(terminal(source))
        assert factors == 1
        degree = max(sum(key[:4]) for key in poly)
        raw, ha = affine_integer(poly, vertices, degree)
        shifted = multiplier(raw, size_degree, beta2_degree)
        assert max(sum(key[:4]) for key in shifted) <= n
        h, hb = integer_to_bernstein(shifted, n, 0)
        assert cb == hb
        result = interval(c, h, ca, ha * 30 ** size_degree)
        rows.append({'form': name, 'correction_degree': degree + size_degree + beta2_degree,
                     'native_minimum_size_order': min(key[2] + key[3] for key in poly),
                     'positive_scale': [ha * 30 ** size_degree, hb],
                     'size_degree': size_degree, 'beta2_degree': beta2_degree,
                     'coefficient_digest': digest([(list(key), value) for key, value in sorted(h.items())]),
                     'interval': result})
    report = {'status': 'BALANCED_TERMINAL_DIAGNOSTIC', 'domain_digest': digest(domain),
              'vertex_indices': ids, 'parameter_degree': n, 'critical_scale': [ca, cb],
              'critical_minimum_size_order': min(key[2] + key[3] for key in critical),
              'critical_coefficient_digest': digest([(list(key), value) for key, value in sorted(c.items())]),
              'scope': 'The H exponent matches the exact size orders7 and4. The J trial is insufficient: its native order2 plus exponent4 remains below7. Terminal feasibility only.',
              'records': rows, 'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(report, sort_keys=True))


if __name__ == '__main__':
    main()
