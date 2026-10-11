"""Try the z-stationarity obstruction from the two cube upper masses.

At a physical critical point, Rz=nu*Ry and
0<=Ry/delta<=min(2rho,2alpha_s), with 0<nu<1 and delta>0.
Thus strict positivity of either Rz-2rho*delta or
Rz-2alpha_s*delta excludes that point. This is a sign test, not an
exclusion when its sufficient Bernstein representation fails.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import variable, plus, scaled, times
from certificate_tools import chart_certificate, strip_positive_size, digest, polynomial_digest


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--event', choices=('zero', 'p00'))
    parser.add_argument('--lower', type=F, default=F(1, 2))
    args = parser.parse_args()
    started = time.monotonic()
    domains = json.loads((ROOT / 'experiments/round41/lower_domains.json').read_text())['domains']
    records = []
    output = Path(__file__).with_name('residual_bound_'+str(args.event)+'.json')
    for domain in domains:
        if args.event is not None and domain['event'] != args.event:
            continue
        model = full_model(domain['s'], 'low', 'A<B', domain['event'])
        alpha, rho, p = (variable(i) for i in (0, 1, 2))
        alpha_s = plus(alpha, scaled(p, -domain['s']))
        for name, bound in (('two_rho', scaled(rho, 2)), ('two_alpha_s', scaled(alpha_s, 2))):
            source = plus(model['residual'][2], scaled(times(bound, model['theta_den']), -1))
            poly, removed = strip_positive_size(source)
            rows = []
            for i, indices in enumerate(domain['simplices']):
                vertices = [tuple(map(F, domain['vertices'][j])) for j in indices]
                rows.append({'simplex': i, 'vertex_indices': indices,
                             **chart_certificate(poly, vertices, args.lower, F(1), True)})
            record = {'s': domain['s'], 'event': domain['event'], 'bound': name,
                      'domain_digest': digest(domain), 'polynomial_digest': polynomial_digest(poly),
                      'removed_positive_size_factors': removed,
                      'lambda_interval': [str(args.lower), '1'], 'charts': rows,
                      'nonnegative_charts': sum(r['negative_count'] == 0 for r in rows),
                      'strict_charts': sum(r['strict_for_positive_sizes_and_strict_ratio'] for r in rows)}
            records.append(record)
            result = {'scope': 'cube-mass z-residual sufficient sign test; failures imply no root existence',
                      'records': records, 'elapsed_seconds': time.monotonic()-started}
            output.write_text(json.dumps(result, default=str, sort_keys=True, indent=2)+'\n')
            print(json.dumps({k: v for k, v in record.items() if k != 'charts'}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
