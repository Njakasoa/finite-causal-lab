"""Try one exact square at the unique negative terminal coefficient."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import argparse
import json
import signal
import sys
import time

from critical_model import model, ROOT
from terminal_structure import terminal

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import strip_positive_size, digest, polynomial_digest
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein


def multinomial(alpha):
    value = factorial(sum(alpha))
    for power in alpha:
        value //= factorial(power)
    return value


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'terminal_square.json')
    args = parser.parse_args()
    start = time.monotonic()
    data = model()
    domain = next(d for d in json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
                  if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    poly, factor = strip_positive_size(terminal(data['critical']))
    assert factor == 1
    n = max(sum(key[:4]) for key in poly)
    power, a = affine_integer(poly, vertices, n)
    coefficients, b = integer_to_bernstein(power, n, 0)
    assert integer_from_bernstein(coefficients, n, 0) == power
    negative = [(key, value) for key, value in coefficients.items() if value < 0]
    assert len(negative) == 1
    target, value = negative[0]
    alpha = (n - sum(target[:4]),) + target[:4]
    assert alpha == (5, 6, 5, 1, 0)
    homogeneous = {(n - sum(key[:4]),) + key[:4]: coefficient * multinomial((n - sum(key[:4]),) + key[:4])
                   for key, coefficient in coefficients.items()}
    first = (5, 7, 4, 1, 0)
    second = (5, 5, 6, 1, 0)
    A, minus_B, C = homogeneous.get(first, 0), homogeneous[alpha], homogeneous.get(second, 0)
    discriminant_margin = 4 * A * C - minus_B * minus_B
    pairs = []
    if not (A > 0 and C > 0 and discriminant_margin >= 0):
        # Exhaust only the finite symmetric monomial pairs in this one polynomial.
        # No parameter point is sampled and no degree is changed.
        for left, left_value in sorted(homogeneous.items()):
            right = tuple(2 * k - j for k, j in zip(alpha, left))
            if left >= right or min(right) < 0 or right not in homogeneous:
                continue
            right_value = homogeneous[right]
            margin = 4 * left_value * right_value - minus_B * minus_B
            if left_value > 0 and right_value > 0 and margin >= 0:
                pairs.append({'left': list(left), 'right': list(right), 'margin': margin})
    result = {
        'status': 'SQUARE_POSITIVE_PENDING_INDEPENDENT_CHECK' if A > 0 and C > 0 and discriminant_margin >= 0 else 'PROPOSED_NEIGHBOR_SQUARE_FAILED',
        'scope': 'Homogeneous monomial coefficients, with the multinomial factor included; only the terminal polynomial is tested.',
        'domain_digest': digest(domain), 'vertex_indices': ids, 'parameter_degree': n,
        'positive_total_factors': factor, 'source_digest': polynomial_digest(poly), 'positive_scale': [a, b],
        'coefficient_digest': digest([(list(key), value) for key, value in sorted(coefficients.items())]),
        'homogeneous_digest': digest([(list(key), value) for key, value in sorted(homogeneous.items())]),
        'negative_exponent': list(alpha), 'left_exponent': list(first), 'right_exponent': list(second),
        'A': A, 'B': -minus_B, 'C': C, 'discriminant_margin': discriminant_margin,
        'alternative_pairs': pairs, 'elapsed_seconds': time.monotonic() - start,
    }
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
