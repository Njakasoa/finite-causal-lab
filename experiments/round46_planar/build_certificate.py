"""Deterministic partial-region certificate: three rational ST boundaries.

Counts model45 and rational substitution46 construct the certificate.
Only the independently checked file may support the stated obstruction.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys

from region_model import ROOT, boundary, obstruction, substitute

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, digest, polynomial_digest, zero_faces
from bernstein_exact import affine_integer, integer_to_bernstein

SELECTED = {(-1, 'low'): [5, 6, 7, 8] + list(range(17, 30)),
            (1, 'high'): list(range(7, 18))}
EDGES = ('zero', 'diagonal', 'stationarity')


def serial(poly):
    return [[list(key), str(value)] for key, value in sorted(poly.items())]


def make_certificate():
    domains = json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
    records = []
    for (s, triangle), selected in SELECTED.items():
        domain = next(d for d in domains if d['s'] == s and d['triangle'] == triangle
                      and d['ordering'] == 'A<B' and d['event'] == 'p10')
        source = obstruction(s, triangle, 'theta')
        edges = []
        for name in EDGES:
            poly, normalization = substitute(source, name)
            charts = []
            for index in selected:
                ids = domain['simplices'][index]
                vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
                row = chart_certificate(poly, vertices, F(0), F(1), False)
                row['Z_degree'] = row.pop('lambda_degree')
                assert row['strict_for_positive_sizes_and_strict_ratio']
                assert not row['negative_count']
                power, _ = affine_integer(poly, vertices, row['parameter_degree'])
                coefficients, _ = integer_to_bernstein(power, row['parameter_degree'], row['Z_degree'])
                row['Z0_zero_faces'] = zero_faces({key: value for key, value in coefficients.items() if key[4] == 0},
                                                 row['parameter_degree'], vertices)
                row['Z1_zero_faces'] = zero_faces({key: value for key, value in coefficients.items()
                                                 if key[4] == row['Z_degree']}, row['parameter_degree'], vertices)
                assert all(face['excluded_by_strict_size_or_ratio'] for endpoint in ('Z0_zero_faces', 'Z1_zero_faces') for face in row[endpoint])
                charts.append({'simplex': index, 'vertex_indices': ids, **row})
            edges.append({'edge': name, 'map': [serial(part) for part in boundary(name)],
                          'positive_normalization': normalization, 'polynomial_digest': polynomial_digest(poly),
                          'charts': charts})
        records.append({'s': s, 'triangle': triangle, 'selected_simplices': selected,
                        'domain_digest': digest(domain), 'source_digest': polynomial_digest(source), 'edges': edges})
    rows = [row for record in records for edge in record['edges'] for row in edge['charts']]
    return {'version': 1, 'ordering': 'A<B', 'event': 'p10',
            'scope': 'partial necessary margin regions; no entire phase or case is closed',
            'variables': ['alpha', 'rho', 'p', 'q', 'lambda', 'nu'],
            'necessary_region': ['0<lambda<nu<1', 'nu>=(p+q)(1-lambda)/(3q)'],
            'form': 'F=Theta-2 alphaS tau beta', 'positive_removed_factor': 'p',
            'boundary_parameter': '0<=Z<=1; interior and both endpoints strict for finite sizes and strict ratio',
            'records': records, 'parameter_charts': 28, 'boundary_charts': len(rows),
            'basis_count': sum(row['basis_count'] for row in rows),
            'positive_count': sum(row['positive_count'] for row in rows),
            'zero_count': sum(row['zero_count'] for row in rows)}


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'region_certificate.json')
    args = parser.parse_args()
    certificate = make_certificate()
    args.output.write_text(json.dumps(certificate, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': 'BUILT_PENDING_INDEPENDENT_CHECK',
                      **{name: certificate[name] for name in ('parameter_charts', 'boundary_charts',
                         'basis_count', 'positive_count', 'zero_count')}}, sort_keys=True))


if __name__ == '__main__':
    main()
