"""Independent symbolic checks. Imports only the Python standard library."""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, gcd
from pathlib import Path
import json
import signal
import sys
import time


def need(condition, message):
    if not condition:
        raise ValueError(message)


# Laurent polynomials in n and ordinary polynomials in lambda. Neither
# construction module, any previous checker, nor a repository helper is used.
def clean(poly):
    return {key: value for key, value in poly.items() if value}


def const(value):
    return clean({(0, 0): F(value)})


def mon(n_power=0, lambda_power=0, value=1):
    return clean({(n_power, lambda_power): F(value)})


def plus(*polys):
    result = {}
    for poly in polys:
        for key, value in poly.items():
            result[key] = result.get(key, F(0)) + value
    return clean(result)


def times(*polys):
    result = const(1)
    for poly in polys:
        new = {}
        for (i, j), a in result.items():
            for (k, l), b in poly.items():
                key = (i+k, j+l)
                new[key] = new.get(key, F(0)) + a*b
        result = clean(new)
    return result


def scale(poly, value):
    return clean({key: F(value)*coefficient for key, coefficient in poly.items()})


def square(poly):
    return times(poly, poly)


def derivative(poly):
    return clean({(i, j-1): j*value for (i, j), value in poly.items() if j})


def symbolic_norm_and_pairs(sign):
    n, z = mon(1), mon(0, 1)
    x, y = const(1), plus(const(1), scale(square(z), -1))
    l, r = scale(n, 3), scale(n, 5)
    a = plus(scale(n, F(1, 3)), const(F(sign, 3)))
    b = plus(scale(n, F(14, 3)), const(F(-sign, 3)))
    low_s, high_s = plus(a, const(-sign)), plus(b, const(sign))
    alpha = plus(const(F(1, 9)), mon(-1, 0, F(sign, 9)))
    rho = plus(const(F(14, 15)), mon(-1, 0, F(-sign, 15)))
    alpha_s = plus(const(F(1, 9)), mon(-1, 0, F(-2*sign, 9)))
    rho_s = plus(const(F(14, 15)), mon(-1, 0, F(2*sign, 15)))
    t1, t2 = scale(n, F(1, 3)), scale(n, F(7, 3))
    # Sum of individual squares, including both A modes. The next two
    # expressions sum the pair products, not squared orbit sums.
    norm = plus(scale(plus(times(a, square(x)), times(r, square(y)),
                            scale(times(b, y, z), 2), times(b, square(z))), 2),
                times(low_s, square(z)), times(high_s, square(x)))
    nu1 = plus(scale(alpha, 4), const(-2), scale(rho, 2), scale(alpha_s, 2))
    nu2 = plus(scale(rho, 4), const(-4), scale(alpha, 2), scale(rho_s, 2))
    pair1 = times(t1, plus(times(x, y, plus(scale(alpha, 4), scale(nu1, -1))),
                           times(square(x), plus(nu1, rho_s, const(-1))),
                           scale(times(alpha_s, y, z), 2)))
    pair2 = times(t2, plus(square(y), times(x, y, plus(scale(alpha, 2), scale(rho_s, 2))),
                           times(x, z, plus(const(4), scale(alpha, -2), scale(rho_s, -2))),
                           times(square(x), plus(scale(alpha, 2), scale(rho_s, 2), const(-2))),
                           times(y, z, plus(nu2, scale(alpha_s, 2))),
                           times(square(z), plus(nu2, alpha_s, const(-1)))))
    group = plus(times(plus(a, scale(high_s, -1)), x), times(r, y),
                 times(plus(b, scale(low_s, -1)), z))
    type_component = plus(times(plus(times(l, high_s), scale(times(r, a), -2)), x),
                          scale(times(r, l, y), 2),
                          times(plus(scale(times(l, b), 2), scale(times(r, low_s), -1)), z))
    A = plus(scale(norm, 2), scale(pair1, -2), scale(pair2, -2),
             times(mon(-1, 0, F(-1, 4)), square(group)),
             times(mon(-3, 0, F(-16, 2025)), square(type_component)))
    B = plus(scale(y, F(-2*sign, 3)),
             times(plus(scale(a, F(16, 9)), scale(high_s, F(1, 15))), x),
             times(plus(scale(b, F(2, 15)), scale(low_s, F(8, 9))), z))
    return A, B


def encoded_family(rows, sign):
    need(all(len(row) == 3 for row in rows), 'Laurent row length')
    return plus(*(plus(mon(1, j, F(row[0])), mon(0, j, sign*F(row[1])),
                       mon(-1, j, F(row[2]))) for j, row in enumerate(rows)))


def no_floats(item):
    if isinstance(item, dict):
        return all(no_floats(value) for value in item.values())
    if isinstance(item, list):
        return all(no_floats(value) for value in item)
    return not isinstance(item, float)


def verify_documents(derivation, family):
    need(no_floats(derivation) and no_floats(family), 'floating number')
    need(derivation['schema'] == 'finite-causal/central-hard-derivation/v1', 'derivation schema')
    need(derivation['branch'] == '1000 / all-M2 soft triangle / P10 P10 / u=z,w=x', 'branch')
    need(derivation['ratio'] == [3, 5], 'ratio')
    need(list(map(F, derivation['fractions'])) == [F(1, 9), F(14, 15)], 'fractions')
    need(derivation['interpolation_checks'] == 8, 'constructor metadata')
    need(family['schema'] == 'finite-causal/central-hard-family/v1', 'family schema')
    rows_a, rows_b = (derivation['coefficients'][key] for key in ('A', 'B'))
    need(len(rows_a) == 5 and len(rows_b) == 3, 'degree sizes')
    need(len(family['families']) == 2, 'family count')
    power_rows = family['cleared_critical_power_coefficients']
    need(len(power_rows) == 5 and all(len(row) == 4 for row in power_rows), 'critical row size')
    symbolic_count, positive_count = 0, 0
    for sign, minimum, entry in zip((-1, 1), (4, 5), family['families']):
        A, B = symbolic_norm_and_pairs(sign)
        need(A == encoded_family(rows_a, sign), 'symbolic A identity')
        need(B == encoded_family(rows_b, sign), 'symbolic B identity')
        symbolic_count += 2
        C = plus(scale(times(derivative(B), A), 2), scale(times(B, derivative(A)), -1))
        cleared = times(mon(1), C)
        expected = {}
        for j, row in enumerate(power_rows):
            for k, value in enumerate(map(F, row)):
                coefficient = value * (sign if k in (0, 2) else 1)
                if coefficient:
                    expected[k, j] = coefficient
        need(cleared == expected, 'critical polynomial identity')
        need(all(0 <= j <= 4 for _, j in cleared), 'critical degree at most four')
        symbolic_count += 1
        need(entry['sign'] == sign and entry['minimum_dilation'] == minimum, 'family domain')
        need(entry['coefficients_all_nonnegative'] is True and entry['constants_all_positive'] is True,
             'positivity metadata')
        bernstein = []
        for i in range(5):
            n_polynomial = [sum(cleared.get((k, j), F(0))*F(comb(i, j), comb(4, j))
                                for j in range(i+1)) for k in range(4)]
            shifted = [sum(n_polynomial[k]*comb(k, power)*minimum**(k-power)
                           for k in range(power, 4)) for power in range(4)]
            bernstein.append(shifted)
        need(bernstein == [[F(value) for value in row] for row in entry['shifted_bernstein']],
             'shifted Bernstein identity')
        need(all(value > 0 for row in bernstein for value in row), 'strict coefficient positivity')
        positive_count += sum(len(row) for row in bernstein)
    return dict(symbolic_laurent_identities=symbolic_count,
                positive_shifted_bernstein_coefficients=positive_count)


def bernstein_nonnegative(poly):
    need(all(i == 0 and j >= 0 for i, j in poly), 'univariate slack')
    if not poly:
        return True
    degree = max(j for _, j in poly)
    values = [sum(poly.get((0, j), F(0))*F(comb(i, j), comb(degree, j))
                  for j in range(i+1)) for i in range(degree+1)]
    return all(value >= 0 for value in values) and any(value > 0 for value in values)


def verify_transport_slacks():
    z, one = mon(0, 1), const(1)
    z2, y = square(z), plus(one, scale(square(z), -1))
    pi_soft = plus(times(z, y), z2)
    counts = []
    for layer in (1, 2):
        equality_cube, equality_line = [], []
        for I, J, K in product((0, 1), repeat=3):
            if layer == 1:
                cost = plus(scale(z, I*(J+K)), scale(z2, J*K))
                bound = scale(z2, -1+I+J+K)
            else:
                cost = plus(scale(z, I*(J+K)), const(J*K))
                bound = plus(scale(z, 2), scale(pi_soft, -2), const(-1),
                             scale(pi_soft, I),
                             scale(plus(one, scale(z, -1), pi_soft), J+K))
            slack = plus(cost, scale(bound, -1))
            need(bernstein_nonnegative(slack), 'cube slack sign')
            if not slack:
                equality_cube.append((I, J, K))
        for n, L in product(range(3), (0, 1)):
            if layer == 1:
                cost = plus(const(int(n == 2)+n*L), scale(y, -n))
                bound = plus(const(-1+L), scale(z2, n))
            else:
                cost = plus(scale(z2, int(n == 2)+n*L), scale(times(z, y), n))
                bound = plus(scale(z2, -1+L), scale(pi_soft, n))
            slack = plus(cost, scale(bound, -1))
            need(bernstein_nonnegative(slack), 'line slack sign')
            if not slack:
                equality_line.append((n, L))
        expected_cube = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)] if layer == 1 else [
            (1, 1, 0), (1, 0, 1), (0, 1, 1)]
        need(set(equality_cube) == set(expected_cube), 'cube equality set')
        need(set(equality_line) == {(1, 0), (2, 0), (0, 1), (1, 1)}, 'line equality set')
        counts.append(len(equality_cube)+len(equality_line))
    return dict(full_transport_inequalities=28, equality_columns=counts,
                strict_inequalities=28-sum(counts))


def matrix_sum(terms):
    result = [[F(0)]*5 for _ in range(5)]
    for weight, row in terms:
        for i in range(5):
            for j in range(5):
                result[i][j] -= weight*row[i]*row[j]
    return result


def verify_affine_margins():
    # Affine forms in (1,alpha,rho,alphaS,rhoS,theta,eta,kappa).
    # This check uses unrestricted formal variables, not sampled IG classes.
    def value(constant=0, **coefficients):
        labels = ('alpha', 'rho', 'alpha_s', 'rho_s', 'theta', 'eta', 'kappa')
        return [F(constant)]+[F(coefficients.get(label, 0)) for label in labels]
    def sum_forms(*items):
        return [sum(item[i] for item in items) for i in range(8)]
    def multiple(form, factor):
        return [factor*x for x in form]
    def counts_cube(layer, I, J, K):
        return ([1-I, I, 1-J, J, 1-K, K, 0, 0] if layer == 1 else
                [1-J, J, 1-I, I, 0, 0, 1-K, K])
    def counts_line(layer, n, L):
        return ([2-n, n, 0, 0, 0, 0, 1-L, L] if layer == 1 else
                [0, 0, 2-n, n, 1-L, L, 0, 0])
    v1 = value(-3, alpha=4, rho=2, alpha_s=2, rho_s=1, theta=-1)
    v2 = value(-5, alpha=2, rho=4, alpha_s=1, rho_s=2)
    layers = [
        [(counts_cube(1, 1, 0, 0), value(2, rho=-2, alpha_s=-2, theta=1)),
         (counts_cube(1, 0, 1, 0), value(rho=2, theta=-1)),
         (counts_cube(1, 0, 0, 1), value(alpha_s=2, theta=-1)),
         (counts_cube(1, 0, 1, 1), value(theta=1)),
         (counts_line(1, 1, 0), value(1, rho_s=-1, eta=-1)),
         (counts_line(1, 2, 0), value(eta=1)),
         (counts_line(1, 0, 1), sum_forms(value(rho_s=1, eta=1), multiple(v1, -1))),
         (counts_line(1, 1, 1), sum_forms(v1, value(eta=-1)))],
        [(counts_cube(2, 1, 1, 0), value(2, rho_s=-2)),
         (counts_cube(2, 1, 0, 1), value(2, alpha=-2)),
         (counts_cube(2, 0, 1, 1), value(-2, alpha=2, rho_s=2)),
         (counts_line(2, 1, 0), value(1, alpha_s=-1, kappa=-1)),
         (counts_line(2, 2, 0), value(kappa=1)),
         (counts_line(2, 0, 1), sum_forms(value(alpha_s=1, kappa=1), multiple(v2, -1))),
         (counts_line(2, 1, 1), sum_forms(v2, value(kappa=-1)))]]
    expected = [
        [value(4, alpha=-4), value(alpha=4), value(2, rho=-2), value(rho=2),
         value(2, alpha_s=-2), value(alpha_s=2), value(1, rho_s=-1), value(rho_s=1)],
        [value(2, alpha=-2), value(alpha=2), value(4, rho=-4), value(rho=4),
         value(1, alpha_s=-1), value(alpha_s=1), value(2, rho_s=-2), value(rho_s=2)]]
    for layer, target in zip(layers, expected):
        for coordinate in range(8):
            actual = sum_forms(*(multiple(weight, counts[coordinate]) for counts, weight in layer))
            need(actual == target[coordinate], 'formal category margin')
    return dict(formal_category_margin_identities=16, affine_margin_coefficients=128)


def verify_variation_directions():
    # Raw sums reconstructed directly from I,J,K and n,L, with unit layer mass.
    cube = lambda I, J, K: (I, 1, J, K, 0)
    line1 = lambda n, L: (n, 0, 0, 0, L)
    line2 = lambda n, L: (0, 2, n, L, 0)
    theta = matrix_sum([(1, cube(1, 0, 0)), (-1, cube(0, 1, 0)),
                        (-1, cube(0, 0, 1)), (1, cube(0, 1, 1)),
                        (1, line1(0, 1)), (-1, line1(1, 1))])
    eta = matrix_sum([(-1, line1(1, 0)), (1, line1(2, 0)),
                      (1, line1(0, 1)), (-1, line1(1, 1))])
    kappa = matrix_sum([(-1, line2(1, 0)), (1, line2(2, 0)),
                        (1, line2(0, 1)), (-1, line2(1, 1))])
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 1), (1, 0, 0)]
    projected = [[sum(basis[a][i]*theta[a][b]*basis[b][j]
                      for a in range(5) for b in range(5)) for j in range(3)] for i in range(3)]
    need(projected == [[2, -1, 0], [-1, 0, 0], [0, 0, -2]], 'theta equals minus twice QPhi')
    # Test polynomial vectors, so the equality holds for all lambda.
    z, y = mon(0, 1), plus(const(1), scale(mon(0, 2), -1))
    vector = [const(1), y, z, z, const(1)]
    def product_poly(matrix):
        return [plus(*(scale(vector[j], matrix[i][j]) for j in range(5))) for i in range(5)]
    need(product_poly(eta) == [const(-1), {}, {}, {}, const(1)], 'eta normal direction')
    need(product_poly(kappa) == [{}, {}, scale(z, -1), z, {}], 'kappa normal direction')
    return dict(projected_theta_coefficients=9, full_normal_direction_identities=10)


def verify_failed_target(derivation, target):
    need(target['parameters'] == dict(m=40, T=3, r=25, q_residue=19, q_period=45), 'target parameters')
    need(target['populations'] == [[13, 2, 2, 23], [14, 1, 1, 24]], 'target populations')
    need(target['status'] == 'excluded_branch_before_coupling_search', 'target scope')
    A, B = symbolic_norm_and_pairs(1)
    C = plus(scale(times(derivative(B), A), 2), scale(times(B, derivative(A)), -1))
    coefficients = [sum(value*F(5)**i for (i, degree), value in C.items() if degree == j)
                    for j in range(5)]
    denominator = 1
    for value in coefficients:
        denominator = denominator*value.denominator//gcd(denominator, value.denominator)
    integers = [int(value*denominator) for value in coefficients]
    common = 0
    for value in integers:
        common = gcd(common, value)
    primitive = [value//common for value in integers]
    need(primitive == target['primitive_critical_power_coefficients'], 'target primitive critical')
    return dict(targeted_coefficient_evaluations=1, global_energy_instances_computed=0)


def mutated_value(container, path):
    for key in path[:-1]:
        container = container[key]
    value = container[path[-1]]
    container[path[-1]] = str(F(value)+1)


def check_mutations(derivation, family):
    paths = [('A', i, j) for i, j in ((0, 0), (0, 2), (1, 1), (2, 2), (3, 0), (4, 1))]
    paths += [('B', i, j) for i, j in ((0, 0), (1, 1), (2, 1))]
    tests = []
    for key, i, j in paths:
        d, f = deepcopy(derivation), deepcopy(family)
        mutated_value(d, ['coefficients', key, i, j])
        tests.append((f'{key}_{i}_{j}', d, f))
    for i in range(5):
        d, f = deepcopy(derivation), deepcopy(family)
        mutated_value(f, ['cleared_critical_power_coefficients', i, i % 4])
        tests.append((f'critical_{i}', d, f))
    for branch, row, coefficient in ((0, 0, 0), (0, 3, 2), (0, 4, 3), (1, 0, 1), (1, 2, 3), (1, 4, 0)):
        d, f = deepcopy(derivation), deepcopy(family)
        mutated_value(f, ['families', branch, 'shifted_bernstein', row, coefficient])
        tests.append((f'bernstein_{branch}_{row}_{coefficient}', d, f))
    d, f = deepcopy(derivation), deepcopy(family)
    d['ratio'] = [5, 3]
    tests.append(('swapped_ratio', d, f))
    d, f = deepcopy(derivation), deepcopy(family)
    f['families'][0]['minimum_dilation'] = 3
    tests.append(('wrong_family_domain', d, f))
    d, f = deepcopy(derivation), deepcopy(family)
    d['coefficients']['B'][0][0] = 0.9
    tests.append(('floating_input', d, f))
    rejected = []
    for label, d, f in tests:
        try:
            verify_documents(d, f)
        except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError):
            rejected.append(label)
        else:
            raise ValueError('mutation not rejected: '+label)
    return dict(mutations_rejected=len(rejected), mutation_labels=rejected)


def run(directory):
    derivation = json.loads((directory/'derivation.json').read_text())
    family = json.loads((directory/'family.json').read_text())
    target = json.loads((directory/'failed_target.json').read_text())
    statistics = {}
    for item in (verify_documents(derivation, family), verify_affine_margins(), verify_transport_slacks(),
                 verify_variation_directions(), verify_failed_target(derivation, target),
                 check_mutations(derivation, family)):
        statistics.update(item)
    hashes = {name: sha256((directory/name).read_bytes()).hexdigest()
              for name in ('derivation.json', 'family.json', 'failed_target.json')}
    return dict(status='PASS', schema='finite-causal/central-hard-verification/v1',
                statistics=statistics, certificate_sha256=hashes,
                limits=['one restricted hard/soft support branch only',
                        'no new global energy computed',
                        'no claim of universal central localization or rationality'])


if __name__ == '__main__':
    signal.alarm(580)
    start = time.monotonic()
    result = run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent)
    if len(sys.argv) > 2:
        Path(sys.argv[2]).write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(status=result['status'], statistics=result['statistics'],
                          seconds=time.monotonic()-start), sort_keys=True))
