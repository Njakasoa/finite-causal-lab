"""Finalize the frozen full-interval construction and certify the NZ prerequisite."""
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
from certificate_tools import digest, chart_certificate, polynomial_digest


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'certificate.json')
    args = parser.parse_args()
    start = time.monotonic()
    construction = json.loads((HERE / 'conditional_critical.json').read_text())
    assert construction['status'] == 'CONDITIONAL_POSITIVE_PENDING_INDEPENDENT_CHECK'
    assert construction['negative_count'] == 0 and construction['strict_for_positive_sizes_and_strict_ratio']
    data = model()
    assert polynomial_digest(data['critical']) == construction['critical_digest']
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    nz = chart_certificate(data['NZ'], vertices, F(1, 3), F(1), False)
    assert nz['strict_for_positive_sizes_and_strict_ratio']
    assert nz['basis_count'] == nz['positive_count'] + nz['zero_count']
    fields = ['parameter_degree', 'nu_degree', 'basis_count', 'positive_count', 'zero_count',
              'negative_count', 'negative_examples', 'positive_scale', 'power_digest',
              'coefficient_digest', 'interior_zero_faces', 'strict_for_positive_sizes_and_strict_ratio']
    conditional = {key: construction[key] for key in fields}
    conditional.update(form='Cnu+gammaH', nu_map='(p+q+3q t)/(p+4q)', t_interval=['0', '1'],
                       removed_positive_factor='p+q', cleared_positive_denominator='(p+4q)^6',
                       critical_digest=construction['critical_digest'], mass_obstruction_digest=construction['mass_obstruction_digest'])
    nz.update(form='NZ', source_digest=polynomial_digest(data['NZ']), nu_interval=['1/3', '1'])
    result = {
        'version': 1, 'theorem': 'ML47', 's': 1, 'triangle': 'low', 'event': 'p10',
        'ordering': 'A<B', 'simplex': 1, 'vertex_indices': ids, 'domain_digest': digest(domain),
        'gamma': '49(p+q)^3(1-alpha-rho-q)^2', 'gamma_coefficient': '1',
        'mass_obstruction': 'H=-Rw-(3mu1-3)tau NX',
        'records': [nz, conditional], 'basis_count': nz['basis_count'] + conditional['basis_count'],
        'scope': 'Remaining low-plus simplex1 only; NZ>0 excludes singular stationarity, and Cnu+gammaH>0 contradicts Cnu=0,H<=0. Combine with MR46 for the full low-plus domain.',
    }
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': 'BUILT_PENDING_INDEPENDENT_CHECK', 'basis_count': result['basis_count'],
                      'records': [{'form': row['form'], 'positive_count': row['positive_count'],
                                   'zero_count': row['zero_count']} for row in result['records']],
                      'certificate_digest': digest(result), 'elapsed_seconds': time.monotonic() - start}, sort_keys=True))


if __name__ == '__main__':
    main()
