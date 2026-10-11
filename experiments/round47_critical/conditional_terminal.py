"""Two physically signed corrections motivated by the lowest local component."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time

from critical_model import model, ROOT
from terminal_structure import terminal

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import strip_positive_size, digest
from bernstein_exact import affine_integer, integer_to_bernstein
from polynomial_exact import plus, scaled, times, variable, constant


def interval(c, h, ca, ha):
    low, high = F(0), None
    lower_row, upper_row, impossible = None, None, []
    for key in sorted(set(c) | set(h)):
        x, y = F(c.get(key, 0), ca), F(h.get(key, 0), ha)
        if y > 0:
            bound = -x / y
            if bound > low:
                low, lower_row = bound, key
        elif y < 0:
            bound = x / -y
            if high is None or bound < high:
                high, upper_row = bound, key
        elif x < 0:
            impossible.append(list(key))
    return {'lower': str(low), 'upper': None if high is None else str(high),
            'lower_row': None if lower_row is None else list(lower_row),
            'upper_row': None if upper_row is None else list(upper_row),
            'uncorrectable_rows': impossible,
            'feasible': not impossible and (high is None or low <= high)}


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'conditional_terminal.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    al, rho, p, q, nu = [variable(i) for i in range(5)]
    v0 = plus(scaled(al, 6), scaled(rho, 3), scaled(p, -2), q, constant(-3))
    H = scaled(plus(data['R'][4], times(v0, data['source']['hardfactor'], data['NX'])), -1)
    critical, removed = strip_positive_size(terminal(data['critical']))
    assert removed == 1
    n = max(sum(key[:4]) for key in critical)
    power, ca = affine_integer(critical, vertices, n)
    c, cb = integer_to_bernstein(power, n, 0)
    rows = []
    for name, source, monomial in [('beta2^5 H', H, (0, 5, 0, 0, 0)),
                                    ('-beta1^3 beta2^5 J', scaled(data['order'], -1), (3, 5, 0, 0, 0))]:
        poly, factors = strip_positive_size(terminal(source))
        assert factors == 1
        degree = max(sum(key[:4]) for key in poly)
        raw, ha = affine_integer(poly, vertices, degree)
        shifted = {tuple(k + v for k, v in zip(key, monomial)): value for key, value in raw.items()}
        assert max(sum(key[:4]) for key in shifted) <= n
        h, hb = integer_to_bernstein(shifted, n, 0)
        assert cb == hb
        result = interval(c, h, ca, ha)
        rows.append({'form': name, 'correction_degree': degree + sum(monomial),
                     'positive_scale': [ha, hb], 'monomial': list(monomial),
                     'coefficient_digest': digest([(list(key), value) for key, value in sorted(h.items())]),
                     'interval': result})
    report = {'status': 'CONDITIONAL_TERMINAL_DIAGNOSTIC', 'domain_digest': digest(domain),
              'vertex_indices': ids, 'parameter_degree': n, 'critical_scale': [ca, cb],
              'critical_coefficient_digest': digest([(list(key), value) for key, value in sorted(c.items())]),
              'scope': 'Two corrections prescribed by the local homogeneous orders; each is nonpositive at physical stationarity. Terminal coefficients only.',
              'records': rows, 'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(report, sort_keys=True))


if __name__ == '__main__':
    main()
