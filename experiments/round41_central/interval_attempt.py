"""Continuous Bernstein attempt on the previously defined p01 domains.

Every affine and Bernstein conversion is inverted exactly. Negative
coefficients are only a failure of this representation, never a root.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model, plus, scaled, times, variable
from certificate_tools import chart_certificate, strip_positive_size, digest


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--s', type=int, choices=(-1, 1))
    parser.add_argument('--triangle', choices=('low', 'high'))
    parser.add_argument('--poly', choices=('gap', 'order_gap', 'critical'), required=True)
    parser.add_argument('--lower', required=True)
    parser.add_argument('--upper', required=True)
    parser.add_argument('--limit', type=int)
    parser.add_argument('--orientation', type=int, choices=(-1, 1), default=1)
    args = parser.parse_args(); started = time.monotonic()
    domains = json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
    chosen = [d for d in domains if d['ordering'] == 'A>B' and d['event'] == 'p01'
              and (args.s is None or d['s'] == args.s)
              and (args.triangle is None or d['triangle'] == args.triangle)]
    lower, upper = F(args.lower), F(args.upper)
    assert F(1,3) <= lower < upper <= 1
    rows = []
    for domain in chosen:
        model = full_model(domain['s'], domain['triangle'], 'A>B', 'p01')
        poly = (plus(model['NU'], scaled(model['NX'], -1)) if args.poly == 'gap' else
                plus(model['NU'], scaled(times(variable(4), model['NX']), -1)) if args.poly == 'order_gap' else
                model['critical'])
        poly, removed = strip_positive_size(scaled(poly, args.orientation))
        charts = []
        for i, indices in enumerate(domain['simplices']):
            if args.limit is not None and i >= args.limit: break
            vertices = [tuple(map(F, domain['vertices'][j])) for j in indices]
            chart = chart_certificate(poly, vertices, lower, upper, True)
            chart.update(simplex=i, vertex_indices=indices); charts.append(chart)
        record = {'s': domain['s'], 'triangle': domain['triangle'], 'domain_digest': digest(domain),
                  'removed_positive_size_factors': removed, 'charts': charts,
                  'chart_count': len(charts), 'domain_chart_count': len(domain['simplices']),
                  'nonnegative_chart_count': sum(not c['negative_count'] for c in charts),
                  'strict_chart_count': sum(c['strict_for_positive_sizes_and_strict_ratio'] for c in charts)}
        rows.append(record)
    result = {'scope': 'continuous necessary-domain attempt, not a stationary or CP scan',
              'parameters': vars(args), 'domains': rows, 'elapsed_seconds': time.monotonic()-started}
    stem = 'interval_' + args.poly + '_' + args.lower.replace('/', '_') + '_' + args.upper.replace('/', '_')
    stem += '_s' + str(args.s) + '_' + str(args.triangle) + '_o' + str(args.orientation) + '_limit' + str(args.limit)
    Path(__file__).with_name(stem + '.json').write_text(json.dumps(result, default=str, indent=2, sort_keys=True) + '\n')
    print(json.dumps({**result, 'domains': [{k:v for k,v in row.items() if k != 'charts'} for row in rows]}, default=str, sort_keys=True))


if __name__ == '__main__': main()
