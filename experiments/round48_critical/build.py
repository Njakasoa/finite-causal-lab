"""High-plus certificate from the pair-difference model40, no mass corrector."""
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
from certificate_tools import chart_certificate, strip_positive_size, polynomial_digest, digest


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'certificate.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'high' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    critical, removed = strip_positive_size(data['critical'])
    assert removed == 1
    assert (max(sum(k[:4]) for k in critical), max(k[4] for k in critical)) == (17, 6)
    charts = []
    for index in range(7):
        ids = domain['simplices'][index]
        vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
        records = []
        for name, poly in [('NZ', data['NZ']), ('Cnu/T', critical)]:
            row = chart_certificate(poly, vertices, F(1, 3), F(1), False)
            assert row['strict_for_positive_sizes_and_strict_ratio'], (index, name)
            row.update(form=name, source_digest=polynomial_digest(poly), nu_interval=['1/3', '1'])
            records.append(row)
        charts.append(dict(simplex=index, vertex_indices=ids, records=records))
        print(json.dumps(dict(simplex=index, forms=[dict(form=r['form'], positive=r['positive_count'], zero=r['zero_count']) for r in records]), sort_keys=True), flush=True)
    result = dict(version=1, theorem='MH48', s=1, triangle='high', event='p10', ordering='A<B',
                  simplex_indices=list(range(7)), domain_digest=digest(domain),
                  critical_sign=1, critical_identity='Cnu=2(NZ Ry-NX Ru)',
                  removed_positive_factor='p+q', multiplier='1',
                  raw_critical_digest=polynomial_digest(data['critical']), charts=charts,
                  basis_count=sum(r['basis_count'] for c in charts for r in c['records']),
                  scope='High-plus simplexes0..6 only. Cnu/T>0 contradicts the polynomial stationarity identity Cnu=0, including D=0. NZ is an auxiliary exact sign check. MS46 covers7..17 for the full domain; no mass corrector or critical inversion is used.')
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status='BUILT_PENDING_INDEPENDENT_CHECK', basis_count=result['basis_count'], certificate_digest=digest(result), elapsed_seconds=time.monotonic()-start), sort_keys=True))


if __name__ == '__main__':
    main()
