"""Exact low-collision marginal domain; no stationarity assumption.

Rows c0+c1*alpha+c2*rho+c3*p+c4*q >= 0 describe a closed
relaxation. Physical sizes require p,q,2p-q,2q-p > 0, and the
strict low triangle requires 1-alpha-rho-s*q > 0.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
import piA_polytope as polytope


def inequalities(s, triangle='low'):
    assert s in (-1, 1) and triangle == 'low'
    amin, amax, rmin, rmax = (2, 1, 1, 2) if s == 1 else (1, 2, 2, 1)
    rows = [
        ('p', 0, 0, 0, 1, 0), ('q', 0, 0, 0, 0, 1),
        ('ratio_low', 0, 0, 0, 2, -1), ('ratio_high', 0, 0, 0, -1, 2),
        ('A1', 0, 1, 0, -amin, 0), ('A0', 1, -1, 0, -amax, 0),
        ('H1', 0, 0, 1, 0, -rmin), ('H0', 1, 0, -1, 0, -rmax),
        # Four nontrivial lower/upper theta comparisons. The other five
        # comparisons follow from 0 <= rho, alphaS <= 1 or equal 1.
        ('theta_v0', -3, 6, 3, -2*s, s),
        ('theta_cube_to_v0', -1, 4, 1, 0, s),
        ('theta_line_to_rho', 4, -6, -1, 2*s, -s),
        ('theta_line_to_alphaS', 4, -4, -3, 0, -s),
        ('triangle', 1, -1, -1, 0, -s),
        ('kappa_lower', -3, 1, 4, -s, 0),
        ('kappa_upper', 4, -1, -4, s, 0),
    ]
    return [(name, tuple(map(F, row))) for name, *row in rows]


def build_domain(s):
    saved = polytope.inequalities
    try:
        polytope.inequalities = inequalities
        result = polytope.domain(s, 'low')
    finally:
        polytope.inequalities = saved
    result.update(status='CLOSED_EXACT_MASS_PROJECTION_WITH_POPULATION_RELAXATION',
                  strict_rows=['p', 'q', 'ratio_low', 'ratio_high', 'triangle'],
                  coordinate_order=['alpha', 'rho', 'p', 'q'])
    return result


def main():
    signal.alarm(530)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('domains.json'))
    args = parser.parse_args()
    start = time.monotonic()
    domains = [build_domain(s) for s in (-1, 1)]
    document = dict(scope='Exact marginal projection; integrality and CP realization not asserted',
                    domains=domains, elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(document, default=str, indent=2, sort_keys=True)+'\n')
    print(json.dumps({s: [(d['s'], len(d[s])) for d in domains]
                      for s in ('vertices', 'simplices')}, sort_keys=True))


if __name__ == '__main__':
    main()
