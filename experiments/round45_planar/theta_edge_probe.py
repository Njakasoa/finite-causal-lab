"""Two upper-theta obstructions on the motivated planar ST relaxation.

ST and lambda<nu imply nu>1/3. Each theta bound is affine in lambda,
so checking lambda=0 and lambda=nu suffices on this relaxed triangle.
Mixed coefficients are retained as representation failures.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import signal
import sys
import time

from planar_model import build, scaled

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, digest


def edge(poly, diagonal):
    out = {}
    assert min(key[2] for key in poly) >= 1
    for key, value in poly.items():
        if not diagonal and key[4]:
            continue
        powers = key[:2] + (key[2] - 1, key[3], key[5] + (key[4] if diagonal else 0))
        out[powers] = out.get(powers, F(0)) + value
    return {key: value for key, value in out.items() if value}


def main():
    signal.alarm(520)
    start = time.monotonic()
    domains = [d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
               if d.get('event') == 'p10' and d.get('ordering') == 'A<B']
    records = []
    for domain in domains:
        model = build(domain['s'], domain['triangle'])
        rows = []
        for name in ('upper_alphaS', 'upper_rho'):
            source = scaled(model['forms'][name], -1)
            for diagonal in (False, True):
                poly = edge(source, diagonal)
                charts = []
                for index, ids in enumerate(domain['simplices']):
                    vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
                    chart = chart_certificate(poly, vertices, F(1, 3), F(1), False)
                    chart['nu_degree'] = chart.pop('lambda_degree')
                    charts.append({'simplex': index, 'vertex_indices': ids, **chart})
                row = {'form': '-' + name, 'edge': 'lambda=nu' if diagonal else 'lambda=0',
                       'removed_positive_factor': 'p', 'charts': charts,
                       'nonnegative_charts': sum(not chart['negative_examples'] for chart in charts),
                       'strict_charts': sum(chart['strict_for_positive_sizes_and_strict_ratio'] for chart in charts)}
                rows.append(row)
        record = {'s': domain['s'], 'triangle': domain['triangle'], 'domain_digest': digest(domain), 'edges': rows}
        records.append(record)
        print(json.dumps({'s': domain['s'], 'triangle': domain['triangle'],
                          'edges': [{'form': row['form'], 'edge': row['edge'], 'strict': row['strict_charts'],
                                     'nonnegative': row['nonnegative_charts'], 'charts': len(row['charts']),
                                     'negative_coefficients': sum(c['basis_count'] - c['positive_count'] - c['zero_count'] for c in row['charts'])}
                                    for row in rows]}, sort_keys=True), flush=True)
    result = {'scope': 'two affine-in-lambda upper-theta obstructions; necessary ST relaxation nu>1/3; no inversion or C',
              'nu_interval': ['1/3', '1'], 'lambda_edges': ['0', 'nu'], 'records': records,
              'elapsed_seconds': time.monotonic() - start}
    (HERE / 'theta_edge_probe.json').write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')


if __name__ == '__main__':
    main()
