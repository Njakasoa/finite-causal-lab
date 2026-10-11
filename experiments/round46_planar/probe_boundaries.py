"""Inspect one mass obstruction on the exact ST region's three rational edges."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time

from region_model import obstruction, substitute, ROOT

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, digest, polynomial_digest


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--target', choices=['theta', 'eta'], default='theta')
    parser.add_argument('--edge', choices=['zero', 'diagonal', 'stationarity'])
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    edges = [args.edge] if args.edge else ['zero', 'diagonal', 'stationarity']
    domains = [d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
               if d['event'] == 'p10' and d['ordering'] == 'A<B' and not (d['s'] == -1 and d['triangle'] == 'high')]
    records = []
    for domain in domains:
        source = obstruction(domain['s'], domain['triangle'], args.target)
        rows = []
        for name in edges:
            poly, factors = substitute(source, name)
            charts = []
            for index, ids in enumerate(domain['simplices']):
                vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
                certificate = chart_certificate(poly, vertices, F(0), F(1), False)
                certificate['Z_degree'] = certificate.pop('lambda_degree')
                charts.append({'simplex': index, 'vertex_indices': ids, **certificate})
            row = {'edge': name, 'positive_normalization': factors, 'polynomial_digest': polynomial_digest(poly),
                   'charts': charts, 'nonnegative_charts': sum(not row['negative_examples'] for row in charts),
                   'strict_interior_charts': sum(row['strict_for_positive_sizes_and_strict_ratio'] for row in charts)}
            rows.append(row)
            print(json.dumps({'s': domain['s'], 'triangle': domain['triangle'], 'target': args.target,
                              'edge': name, 'degree': [charts[0]['parameter_degree'], charts[0]['Z_degree']],
                              'nonnegative': row['nonnegative_charts'], 'strict': row['strict_interior_charts'],
                              'charts': len(charts), 'negative_coefficients': sum(row['negative_count'] for row in charts),
                              'elapsed_seconds': time.monotonic() - start}, sort_keys=True), flush=True)
        records.append({'s': domain['s'], 'triangle': domain['triangle'], 'domain_digest': digest(domain), 'edges': rows})
        path = args.output or HERE / ('boundary_' + args.target + ('_' + args.edge if args.edge else '') + '.json')
        result = {'scope': 'motivated exact ST+order region; individual obstruction sign only; mixed coefficients are inconclusive',
                  'target': args.target, 'edges': edges, 'records': records,
                  'elapsed_seconds': time.monotonic() - start}
        path.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')


if __name__ == '__main__':
    main()
