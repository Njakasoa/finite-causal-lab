"""One representative high-plus terminal chart before any full critical expansion."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time

from critical_model import model, ROOT

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import digest, polynomial_digest, strip_positive_size
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from polynomial_exact import evaluate


def terminal(poly):
    out = {}
    for key, value in poly.items():
        target = key[:4] + (0,)
        out[target] = out.get(target, F(0)) + value
    return {key: value for key, value in out.items() if value}


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'terminal_probe.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'high' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][0]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    point = tuple(sum(vertex[j] for vertex in vertices) / 5 for j in range(4)) + (F(1),)
    rows = []
    for name, raw in [('critical', data['critical']), ('line11_obstruction', data['H'])]:
        native, factors = strip_positive_size(terminal(raw))
        n = max(sum(key[:4]) for key in native)
        power, a = affine_integer(native, vertices, n)
        coefficients, b = integer_to_bernstein(power, n, 0)
        assert integer_from_bernstein(coefficients, n, 0) == power
        minimum_local = min(sum(key[:4]) for key in power)
        leading = {key: value for key, value in power.items() if sum(key[:4]) == minimum_local}
        rows.append({'form': name, 'positive_total_factors': factors, 'parameter_degree': n,
                     'native_size_order': min(key[2] + key[3] for key in native),
                     'affine_size_order': min(key[0] + key[1] for key in power),
                     'minimum_local_degree_at_V0': minimum_local,
                     'leading_terms': [[list(key), value] for key, value in sorted(leading.items())],
                     'positive_count': sum(value > 0 for value in coefficients.values()),
                     'negative_count': sum(value < 0 for value in coefficients.values()),
                     'positive_scale': [a, b],
                     'negative_examples': [[list(key), value] for key, value in sorted(coefficients.items()) if value < 0][:10],
                     'positive_examples': [[list(key), value] for key, value in sorted(coefficients.items()) if value > 0][:6],
                     'source_digest': polynomial_digest(native),
                     'power_digest': digest([(list(key), value) for key, value in sorted(power.items())]),
                     'coefficient_digest': digest([(list(key), value) for key, value in sorted(coefficients.items())]),
                     'value_at_prescribed_point': str(evaluate(raw, point))})
    values = {name: evaluate(data[name], point) for name in ('critical', 'H', 'D', 'NX', 'NZ', 'order')}
    values['lambda'] = values['NZ'] / values['NX']
    values['X'] = 3 * (point[2] + point[3]) * values['NX'] / values['D']
    report = {'status': 'REPRESENTATIVE_TERMINAL_DIAGNOSTIC', 'domain_digest': digest(domain),
              'simplex': 0, 'vertex_indices': ids, 'records': rows,
              'raw_degrees': {name: [max(sum(key[:4]) for key in data[name]), max(key[4] for key in data[name])]
                              for name in ('critical', 'H', 'NX', 'NZ', 'D')},
              'point': list(map(str, point)), 'values': {name: str(value) for name, value in values.items()},
              'scope': 'Only one representative chart, nu=1, exact coefficients and vanishing orders. No full-interval sign or physical impossibility is inferred.',
              'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps({key: value for key, value in report.items() if key != 'records'}, sort_keys=True))
    print(json.dumps([{'form': row['form'], 'degree': row['parameter_degree'], 'size_order': row['native_size_order'],
                       'positive': row['positive_count'], 'negative': row['negative_count'],
                       'first_negative': row['negative_examples'][:2],
                       'local_degree': row['minimum_local_degree_at_V0']} for row in rows], sort_keys=True))


if __name__ == '__main__':
    main()
