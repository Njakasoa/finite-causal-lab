"""A single motivated parameter-degree elevation, 23 to 24, at fixed nu degree6."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse
import json
import signal
import sys
import time

from critical_model import model, ROOT
from inspect_critical import reduction

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round46'))
from reverse_low_plus import restrict_nu
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import digest, polynomial_digest, zero_faces, interval_lambda
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein


def elevate(coefficients, n):
    out = {}
    for key, value in coefficients.items():
        bary = (n - sum(key[:4]),) + key[:4]
        for axis in range(5):
            target = key if axis == 0 else key[:axis - 1] + (key[axis - 1] + 1,) + key[axis:]
            out[target] = out.get(target, 0) + (bary[axis] + 1) * value
    return {key: value for key, value in out.items() if value}


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'degree_elevation.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    changed, denpower = restrict_nu(data['critical'])
    poly, factors = reduction(changed)
    n = max(sum(key[:4]) for key in poly)
    m = max(key[4] for key in poly)
    assert (n, m) == (23, 6)
    power, a = affine_integer(poly, vertices, n)
    old, b = integer_to_bernstein(power, n, m)
    assert integer_from_bernstein(old, n, m) == power
    negatives = [(list(key), value) for key, value in sorted(old.items()) if value < 0]
    assert len(negatives) == 1 and negatives[0][0] == [12, 5, 1, 0, 6]
    new = elevate(old, n)
    assert integer_from_bernstein(new, n + 1, m) == power, 'degree elevation identity'
    bad = [(list(key), value) for key, value in sorted(new.items()) if value < 0]
    faces = zero_faces(new, n + 1, vertices) if not bad else []
    strict = not bad and all(face['excluded_by_strict_size_or_ratio'] for face in faces)
    count = comb(n + 5, 4) * (m + 1)
    result = {'status': 'POSITIVE_PENDING_INDEPENDENT_CHECK' if strict else 'DEGREE_ELEVATION_FAILED',
              'scope': 'one exact degree elevation; no domain change; no physical conclusion before independent check',
              's': 1, 'triangle': 'low', 'event': 'p10', 'ordering': 'A<B', 'simplex': 1,
              'vertex_indices': ids, 'domain_digest': digest(domain), 'nu_denominator_power': denpower,
              'nu_map': '(p+q+3q t)/(p+4q)', 't_interval': ['0', '1'], 'positive_factors': factors,
              'critical_digest': polynomial_digest(data['critical']), 'normalized_polynomial_digest': polynomial_digest(poly),
              'parameter_degree': n + 1, 'intrinsic_parameter_degree': n, 'nu_degree': m,
              'basis_count': count, 'positive_count': sum(value > 0 for value in new.values()),
              'negative_count': len(bad), 'zero_count': count - len(new), 'negative_examples': bad[:6],
              'interior_zero_faces': faces, 'strict_for_positive_sizes_and_strict_ratio': strict,
              'positive_scale': [a, b * (n + 1)],
              'old_coefficient_digest': digest([(list(key), value) for key, value in sorted(old.items())]),
              'old_negative_examples': negatives,
              'coefficient_digest': digest([(list(key), value) for key, value in sorted(new.items())]),
              'power_digest': digest([(list(key), value) for key, value in sorted(power.items())]),
              'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
