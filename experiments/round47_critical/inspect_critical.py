"""One motivated sign inspection on the single remaining low-plus simplex."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time
from critical_model import model, ROOT

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round46'))
from reverse_low_plus import restrict_nu
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, strip_positive_size, polynomial_digest, digest


def reduction(poly):
    minima = tuple(min(key[i] for key in poly) if i < 4 else 0 for i in range(5))
    out = {tuple(key[i] - minima[i] for i in range(5)): value for key, value in poly.items()}
    out, removed = strip_positive_size(out)
    return out, {'positive_monomial': list(minima), 'positive_total_factors': removed}


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'critical_inspection.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    critical, m = restrict_nu(data['critical'])
    poly, factors = reduction(critical)
    chart = chart_certificate(poly, vertices, F(0), F(1), False)
    result = {'scope': 'new envelope identity exact; one conditional sign target, no conclusion from mixed coefficients',
              's': 1, 'triangle': 'low', 'simplex': 1, 'vertex_indices': ids,
              'domain_digest': digest(domain), 'critical_digest': polynomial_digest(data['critical']),
              'nu_denominator_power': m, 'positive_factors': factors, 'chart': chart,
              'raw_degrees': {key: [max(sum(k[:4]) for k in data[key]), max(k[4] for k in data[key])]
                              for key in ('D', 'N', 'NX', 'NZ', 'critical')},
              'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
