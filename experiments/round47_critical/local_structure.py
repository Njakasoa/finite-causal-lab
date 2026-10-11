"""Lowest homogeneous component at V0 and motivated mass/order factors."""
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


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'local_structure.json')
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
    sources = {'critical': data['critical'], 'mass11_obstruction': H,
               'negative_order': scaled(data['order'], -1)}
    rows = []
    for name, raw in sources.items():
        native, factors = strip_positive_size(terminal(raw))
        n = max(sum(key[:4]) for key in native)
        power, scale = affine_integer(native, vertices, n)
        face = {key: value for key, value in power.items() if key[3] == 0}
        d = min(sum(key[:4]) for key in face)
        leading = {key: value for key, value in face.items() if sum(key[:4]) == d}
        minima = [min(key[i] for key in leading) for i in range(4)]
        rows.append({'form': name, 'parameter_degree': n, 'positive_total_factors': factors,
                     'positive_scale': scale, 'face_local_minimum_degree': d,
                     'leading_common_monomial': minima,
                     'leading_terms': [[list(key), value] for key, value in sorted(leading.items())],
                     'leading_digest': digest([(list(key), value) for key, value in sorted(leading.items())])})
    result = {'status': 'EXACT_LOCAL_DIAGNOSTIC', 'domain_digest': digest(domain), 'vertex_indices': ids,
              'scope': 'Exact lowest homogeneous components at V0, restricted to the shared beta4=0 face; no sampled profile and no exclusion.',
              'records': rows, 'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
