"""Read-only, independent polynomial-coefficient review of the FX certificate.

Only Python's standard library is used. The constructor, its rational-function
algebra, and the primary checker are not imported. The displayed formulas in
FX are reconstructed with explicit common denominators and compared exactly
coefficient by coefficient. This checks identities, not sampled parameter
values. The CLI prints JSON to stdout and never writes an artifact.
"""

import argparse
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import signal


def trim(values):
    result = list(map(F, values))
    while result and result[-1] == 0:
        result.pop()
    return tuple(result)


def add(*polynomials):
    size = max(map(len, polynomials), default=0)
    return trim(sum(p[i] if i < len(p) else F(0) for p in polynomials)
                for i in range(size))


def scale(polynomial, scalar):
    return trim(scalar * value for value in polynomial)


def sub(left, right):
    return add(left, scale(right, -1))


def mul(*polynomials):
    result = (F(1),)
    for polynomial in polynomials:
        if not result or not polynomial:
            return ()
        product = [F(0)] * (len(result) + len(polynomial) - 1)
        for i, left in enumerate(result):
            for j, right in enumerate(polynomial):
                product[i + j] += left * right
        result = trim(product)
    return result


def power(polynomial, exponent):
    return mul(*(polynomial for _ in range(exponent)))


def shifted(polynomial):
    return trim(sum(polynomial[j] * comb(j, k) * 4 ** (j - k)
                    for j in range(k, len(polynomial)))
                for k in range(len(polynomial)))


def pair(encoded):
    numerator = trim(encoded['numerator'])
    denominator = trim(encoded['denominator'])
    if not denominator:
        raise ValueError('Zero archived denominator')
    return numerator, denominator


def form(*values):
    return sub(scale(add(*(power(value, 2) for value in values)), 3),
               power(add(*values), 2))


def verify(document):
    if document['schema'] != 1 or document['parameter'] != 'r>=4':
        raise ValueError('Unexpected certificate scope or schema')
    checked = []

    def equal(left, right, label):
        left, right = trim(left), trim(right)
        if left != right:
            raise ValueError('Coefficient mismatch: ' + label)
        checked.append({'identity': label,
                        'cross_multiplied_degree': max(len(left), len(right)) - 1})

    def match(encoded, numerator, denominator, label):
        archived_numerator, archived_denominator = pair(encoded)
        equal(mul(archived_numerator, denominator),
              mul(archived_denominator, numerator), label)

    one = (F(1),)
    r, ell, m = trim((0, 1)), trim((1, 1)), trim((1, 2))
    J = trim((-34, -43, 23, 36))
    P = trim((-4, -18, -12, 13, 12))
    A = trim((48, -28, -160, 5, 108))
    G = scale(mul(r, ell), 3)
    W = mul(G, J)
    Hd = scale(P, 6)
    H = list(map(trim, [(-4, 12, 7, -12), (0, -16, -42, 7, 36),
                        (20, 30, -14, -24), (0, 10, 5, -12),
                        (24, 28, -16, -24), (24, -6, -59, -1, 36)]))
    K = [r, one, r, scale(ell, 2), trim((-2, 2)), trim((2,))]
    delta_numerators = [scale(r, -1), mul(r, trim((2, 3))),
                        scale(ell, -2), scale(r, -1), scale(ell, -2),
                        mul(ell, trim((-2, 3)))]
    weight_numerators = {
        (2, 0, 2): mul(G, trim((-36, -34, 20, 32))),
        (2, 0, 1): mul(r, ell, trim((176, 120, -192, -122, 72))),
        (2, 0, 0): mul(r, ell, J, trim((2, 1))),
        (1, 1, 1): mul(r, J, trim((-1, 1))),
        (1, 0, 1): scale(mul(r, J, trim((2, 1))), 2),
        (0, 1, 2): mul(ell, trim((136, 144, -162, -112, 48))),
        (0, 1, 1): trim((-136, -280, 52, 283, -2, -61, 36)),
        (0, 0, 2): scale(mul(ell, J, trim((2, 1))), 2),
        (0, 0, 1): scale(mul(trim((2, 1)), trim((-1, -1, 1)), J), 2),
    }
    orbit_by_counts = {}
    for a in range(3):
        for b in range(3):
            for c in range(b, 3):
                layer = int(a == 2) + int(b > 0) + int(c > 0)
                if layer not in (1, 2):
                    continue
                counts = (tuple(int(i == a) for i in range(3)) +
                          tuple(int(i == b) + int(i == c) for i in range(3)))
                orbit_by_counts[counts] = ((a, b, c), layer,
                                          weight_numerators.get((a, b, c), ()))
    archived_orbits = document['orbits']
    if (len(archived_orbits) != 13 or
            {tuple(row['counts']) for row in archived_orbits} != set(orbit_by_counts)):
        raise ValueError('Incomplete or repeated central orbit coverage')
    orbits = []
    for archived, weight in zip(archived_orbits, document['weights']):
        counts = tuple(archived['counts'])
        categories, layer, numerator = orbit_by_counts[counts]
        if (archived['layer'] != layer or
                archived['face'] != (counts[1] + counts[5] <= 1)):
            raise ValueError('Incorrect orbit metadata')
        orbits.append((categories, counts, layer, numerator))
        match(weight, numerator, W, 'archived weight ' + str(categories))
    for i in range(6):
        match(document['h'][i], H[i], Hd, 'archived h ' + str(i))
        match(document['K'][i], K[i], one, 'archived K ' + str(i))
        match(document['delta'][i], delta_numerators[i], G,
              'archived delta ' + str(i))
    for layer in (1, 2):
        for i in range(6):
            left = add(*(scale(w, counts[i]) for _, counts, j, w in orbits
                         if j == layer))
            un = mul(ell if i in (2, 4, 5) else scale(r, 2), trim((2, 1)))
            if layer == 2:
                un = sub(G, un)
            equal(left, mul(J, K[i], un),
                  'degree layer ' + str(layer) + ' category ' + str(i))
    for i in range(6):
        left = add(*(scale(mul(w, sub(scale(H[i], 3),
                     add(*(scale(H[k], counts[k]) for k in range(6))))), counts[i])
                     for _, counts, _, w in orbits))
        equal(left, mul(K[i], delta_numerators[i], J, Hd),
              'inverse category ' + str(i))
    equal(add(mul(r, H[0]), H[1], mul(r, H[2])), (), 'A centering')
    equal(add(mul(ell, H[3]), mul(trim((-1, 1)), H[4]), H[5]), (), 'B centering')
    equal(add(H[0], H[4]), add(H[2], H[3]), 'critical h identity')
    equal(add(*(mul(K[i], delta_numerators[i], H[i]) for i in range(6))),
          mul(G, A), 'closed energy numerator')
    Nn = trim((-4, 4, 9))
    Dn = trim((8, -12, -36, 13, 27))
    O1, O2 = trim((2, 4)), trim((4, 5))
    equal(add(*(mul(K[i], power(delta_numerators[i], 2)) for i in range(6))),
          mul(G, Nn), 'norm numerator')
    equal(add(mul(trim((2, 1)), O1, sub(G, O1)),
              mul(trim((-1, 1)), O2, sub(G, O2))),
          Dn, 'variance floor numerator')
    equal(add(*(mul(w, power(add(*(scale(delta_numerators[i], counts[i])
                                  for i in range(6))), 2))
                for _, counts, _, w in orbits)),
          mul(W, Dn), 'candidate variance numerator')
    potential_numerators = [
        form(H[0], H[3], H[4]), form(H[1], H[3], H[4]),
        form(H[2], H[3], H[3]), (), (),
        sub(form(H[0], H[3], H[5]), form(H[0], H[3], H[4])),
        form(H[0], H[4], H[4]), form(H[1], H[4], H[4]),
        form(H[2], H[3], H[4]), (), (),
        sub(form(H[2], H[3], H[5]), form(H[2], H[3], H[4])),
    ]
    for i, numerator in enumerate(potential_numerators):
        match(document['potentials'][i], numerator, power(Hd, 2),
              'archived potential ' + str(i))
    dn, gn = sub(H[5], H[4]), sub(H[1], H[0])
    equal(dn, mul(r, J), 'd numerator')
    slack_numerators = {
        (1, 2, 2): scale(mul(dn, add(scale(gn, 2), dn)), 2),
        (1, 1, 2): scale(mul(dn, gn), 2),
        (1, 0, 2): scale(mul(dn, gn), 2),
        (0, 2, 2): scale(power(dn, 2), 2),
    }
    for categories in sorted(orbit_by_counts.values(), key=lambda entry: entry[0]):
        (a, b, c), layer, _ = categories
        counts = next(row for row, entry in orbit_by_counts.items()
                      if entry[0] == (a, b, c))
        potential = add(*(scale(potential_numerators[(layer - 1) * 6 + i], count)
                          for i, count in enumerate(counts)))
        equal(sub(potential, form(H[a], H[3 + b], H[3 + c])),
              slack_numerators.get((a, b, c), ()),
              'simplified dual slack ' + str((a, b, c)))
    ear0 = sub(scale(mul(Nn, G), 3), Dn)
    next_numerator = add(Nn, scale(G, 2))
    ear1 = sub(scale(mul(next_numerator, G), 3), Dn)
    signs = {'P': P, 'J': J, 'g numerator': gn,
             '3N-D numerator': ear0, '3(N+2)-D numerator': ear1,
             'strict scalar gap numerator': sub(mul(A, ear0),
                                                 scale(mul(P, power(Nn, 2)), 6)),
             'other-profile exclusion numerator':
                 sub(scale(mul(P, power(next_numerator, 2)), 6), mul(A, ear1))}
    signs.update({'weight numerator ' + str(key): value
                  for key, value in weight_numerators.items()})
    positive_shift_certificates = {}
    for label, polynomial in signs.items():
        coefficients = shifted(polynomial)
        if not coefficients or coefficients[0] <= 0 or any(x < 0 for x in coefficients):
            raise ValueError('Failed positive translation: ' + label)
        positive_shift_certificates[label] = {
            'degree': len(polynomial) - 1,
            'at_four_coefficients': list(map(str, coefficients))}
    match(document['value'], A, Hd, 'archived exact energy')
    common_numerator = scale(mul(power(r, 2), power(ell, 2)), 3)
    match(document['constant'], mul(common_numerator, A),
          scale(mul(power(m, 5), P), 16), 'archived exact constant')
    match(document['ray_bound'], scale(mul(power(r, 2), power(ell, 2), power(Nn, 2)), 9),
          scale(mul(power(m, 5), ear0), 8), 'archived scalar bound')
    match(document['next_profile_bound'],
          scale(mul(power(r, 2), power(ell, 2), power(next_numerator, 2)), 9),
          scale(mul(power(m, 5), ear1), 8), 'archived next-profile bound')
    all_pairs = [pair(encoded) for key in ('delta', 'K', 'weights', 'h', 'potentials')
                 for encoded in document[key]]
    all_pairs += [pair(document[key]) for key in ('value', 'constant', 'ray_bound',
                                                  'next_profile_bound', 'face_parameter')]
    all_pairs += [pair(entry['value']) for entry in document['positivity'].values()]
    all_pairs += [(r, one), (ell, one), (m, one), (one, scale(r, 3)),
                  (one, scale(ell, 3)), (Nn, G), (Dn, power(G, 2)),
                  (G, scale(power(m, 2), 2))]
    denominators = {tuple(x / denominator[-1] for x in denominator)
                    for _, denominator in all_pairs}
    common_degree = sum(len(denominator) - 1 for denominator in denominators)
    lifted_degree = max(common_degree + len(numerator) - len(denominator)
                        for numerator, denominator in all_pairs if numerator)
    if lifted_degree < common_degree + 1:
        raise ValueError('Degree audit lost its elementary linear factor')
    if len(checked) != 86 or len(signs) != 16:
        raise ValueError('Unexpected review coverage')
    return {
        'status': 'PASS',
        'review_scope': 'Independent coefficient-level check of all displayed primal, '
                        'inverse, simplified dual and strict exclusion formulas; '
                        'analytic recovery and degree-bound audit separately documented.',
        'independent_coefficient_checks': checked,
        'positive_shift_certificates': positive_shift_certificates,
        'identity_degree_audit': {
            'common_denominator_degree': common_degree,
            'maximum_lifted_numerator_degree': lifted_degree,
            'root_checker_bound': 4 * lifted_degree + 4,
            'distinct_points': 4 * lifted_degree + 5,
            'independent_method': 'Coefficient comparison after using explicit '
                                 'denominators 3rlJ and 6P; does not import generator, '
                                 'symbolic algebra, or checker.'},
    }


def main():
    signal.alarm(590)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', nargs='?', type=Path,
                        default=Path(__file__).resolve().parents[1] /
                        'round20' / 'symbolic_family_candidate.json')
    parser.add_argument('--full', action='store_true',
                        help='Print the complete coefficient and sign report.')
    args = parser.parse_args()
    report = verify(json.loads(args.certificate.read_text()))
    if args.full:
        output = report
    else:
        output = {'status': report['status'],
                  'coefficient_identities': len(report['independent_coefficient_checks']),
                  'positive_shift_certificates': len(report['positive_shift_certificates']),
                  'maximum_cross_multiplied_degree':
                      max(entry['cross_multiplied_degree']
                          for entry in report['independent_coefficient_checks']),
                  'identity_degree_audit': report['identity_degree_audit']}
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
