"""Exact continuous lower-interval sign test, with full Bernstein inverse."""
from fractions import Fraction as F
from pathlib import Path
import argparse, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import strip_positive_size, polynomial_digest, digest, chart_certificate


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--event', choices=('zero', 'p00'))
    parser.add_argument('--s', type=int, choices=(-1, 1))
    parser.add_argument('--upper', type=F, default=F(1, 2))
    args = parser.parse_args()
    started = time.monotonic()
    domains = json.loads((ROOT / 'experiments/round41/lower_domains.json').read_text())['domains']
    records = []
    suffix = ('all' if args.event is None else args.event) + '_' + str(args.s)
    output = Path(__file__).with_name('lower_interval_' + suffix + '.json')
    for domain in domains:
        if args.event is not None and domain['event'] != args.event:
            continue
        if args.s is not None and domain['s'] != args.s:
            continue
        source = full_model(domain['s'], 'low', 'A<B', domain['event'])['critical']
        poly, removed = strip_positive_size(source)
        rows = []
        for i, indices in enumerate(domain['simplices']):
            vertices = [tuple(map(F, domain['vertices'][j])) for j in indices]
            row = chart_certificate(poly, vertices, F(0), args.upper, True)
            rows.append({'simplex': i, 'vertex_indices': indices, **row})
        record = {'s': domain['s'], 'event': domain['event'],
                  'domain_digest': digest(domain), 'polynomial_digest': polynomial_digest(poly),
                  'removed_positive_size_factors': removed,
                  'lambda_interval': ['0', str(args.upper)], 'charts': rows,
                  'total_basis_count': sum(r['basis_count'] for r in rows),
                  'negative_count': sum(r['negative_count'] for r in rows),
                  'strict': all(r['strict_for_positive_sizes_and_strict_ratio'] for r in rows)}
        records.append(record)
        result = {'scope': 'continuous exact Bernstein interval test; no global exclusion before gap audit',
                  'records': records, 'elapsed_seconds': time.monotonic() - started}
        output.write_text(json.dumps(result, default=str, sort_keys=True, indent=2)+'\n')
        print(json.dumps({k: v for k, v in record.items() if k != 'charts'}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
