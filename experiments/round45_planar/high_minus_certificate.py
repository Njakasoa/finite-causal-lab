"""Deterministic certificate for the high-triangle, s=-1 theta obstruction."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys

from planar_model import build, scaled
from theta_edge_probe import edge

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, digest


def make_certificate():
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['event'] == 'p10' and d['ordering'] == 'A<B' and d['s'] == -1 and d['triangle'] == 'high')
    source = scaled(build(-1, 'high')['forms']['upper_alphaS'], -1)
    edges = []
    for diagonal in (False, True):
        poly = edge(source, diagonal)
        rows = []
        for index, ids in enumerate(domain['simplices']):
            vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
            chart = chart_certificate(poly, vertices, F(1, 3), F(1), False)
            chart['nu_degree'] = chart.pop('lambda_degree')
            assert not chart['negative_examples']
            assert chart['strict_for_positive_sizes_and_strict_ratio']
            rows.append({'simplex': index, 'vertex_indices': ids, **chart})
        edges.append({'edge': 'lambda=nu' if diagonal else 'lambda=0', 'charts': rows})
    return {'version': 1, 's': -1, 'triangle': 'high', 'ordering': 'A<B', 'event': 'p10',
            'scope': 'theta>2 alphaS for every 0<=lambda<=nu and 1/3<nu<1 on the necessary high-minus domain',
            'form': '(Theta - 2 alphaS tau beta)/p', 'removed_positive_factor': 'p',
            'nu_interval': ['1/3', '1'], 'domain_digest': digest(domain),
            'source_digest': digest([(list(key), str(value)) for key, value in sorted(source.items())]),
            'edges': edges, 'basis_count': sum(row['basis_count'] for item in edges for row in item['charts']),
            'positive_count': sum(row['positive_count'] for item in edges for row in item['charts'])}


def main():
    signal.alarm(520)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'high_minus_certificate.json')
    args = parser.parse_args()
    certificate = make_certificate()
    args.output.write_text(json.dumps(certificate, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': 'BUILT_PENDING_INDEPENDENT_CHECK', 'basis_count': certificate['basis_count'],
                      'positive_count': certificate['positive_count'], 'charts': 6, 'edges': 2}, sort_keys=True))


if __name__ == '__main__':
    main()
