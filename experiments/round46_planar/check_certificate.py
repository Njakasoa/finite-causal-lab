"""Independent pair model40, explicit rational edge numerators and direct Bernstein.

Neither region_model nor build_certificate nor the counts model45 is imported.
Generic sparse arithmetic and affine substitution are reused; coefficients
are reconstructed by the direct falling-factorial formula and inverted.
"""
from copy import deepcopy
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial, lcm
from pathlib import Path
import argparse
import json
import signal
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import digest, polynomial_digest
from polynomial_exact import plus, scaled, times, constant, variable
from bernstein_exact import affine_integer, integer_from_bernstein

SELECTION = ((-1, 'low', [5, 6, 7, 8] + list(range(17, 30))),
             (1, 'high', list(range(7, 18))))
EDGES = ('zero', 'diagonal', 'stationarity')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source_parts(s, triangle):
    model = full_model(s, triangle, 'A<B', 'p10')
    m, b, tau = model['M'], model['b'], model['hardfactor']
    require(all(key[4] == 0 for row in m for entry in row for key in entry), 'fixed model matrix')
    require(all(key[4] == 0 for entry in b for key in entry), 'fixed model vector')
    alpha_s = plus(variable(0), scaled(variable(2), -s))
    by, bz = b[1], b[2]
    psi_y0, psi_z0 = plus(m[1][0], m[1][1], m[1][4]), plus(m[2][0], m[2][1], m[2][4])
    # F=A+B lambda+C nu+D lambda nu, before the common positive factor p is removed.
    parts = [plus(times(bz, psi_y0), scaled(times(by, psi_z0), -1),
                  scaled(times(alpha_s, tau, bz), -2)),
             plus(times(bz, m[1][2]), scaled(times(by, m[2][2]), -1)),
             plus(times(bz, m[1][3]), scaled(times(by, m[2][3]), -1),
                  scaled(times(alpha_s, tau, by), 2)),
             plus(scaled(times(bz, m[1][1]), -1), times(by, m[2][1]))]
    source = {}
    for (i, j), part in zip(((0, 0), (1, 0), (0, 1), (1, 1)), parts):
        for key, value in part.items():
            require(key[4] == 0 and key[2] >= 1, 'bilinear source and common p')
            source[key[:4] + (i, j)] = value
    reduced = [{key[:2] + (key[2] - 1, key[3], 0): value for key, value in part.items()} for part in parts]
    return source, reduced


def edge_numerator(parts, name):
    p, q, z = variable(2), variable(3), variable(4)
    total, ratio_den = plus(p, q), plus(p, scaled(q, 4))
    three_q = scaled(q, 3)
    a, b, c, d = parts
    if name == 'zero':
        n = plus(total, times(plus(scaled(q, 2), scaled(p, -1)), z))
        result = plus(times(three_q, a), times(n, c))
        maps = [{}, constant(1), n, three_q]
        powers = (0, 1)
    elif name == 'diagonal':
        n = plus(total, scaled(times(q, z), 3))
        result = plus(times(ratio_den, ratio_den, a), times(ratio_den, n, plus(b, c)), times(n, n, d))
        maps = [n, ratio_den, n, ratio_den]
        powers = (1, 1)
    elif name == 'stationarity':
        ln = times(total, plus(constant(1), scaled(z, -1)))
        nn = times(total, plus(three_q, times(total, z)))
        result = plus(times(three_q, ratio_den, ratio_den, a), times(three_q, ratio_den, ln, b),
                      times(ratio_den, nn, c), times(ln, nn, d))
        maps = [ln, ratio_den, nn, times(three_q, ratio_den)]
        powers = (1, 1)
    else:
        raise ValueError(name)
    serialized = [[[list(key + (0,)), str(value)] for key, value in sorted(part.items())] for part in maps]
    normalization = {'lambda_denominator_power': powers[0], 'nu_denominator_power': powers[1],
                     'removed_positive_monomial': [0, 0, 1, 0, 0, 0], 'removed_positive_linear_factors': []}
    return result, serialized, normalization


def at(poly, z):
    result = {}
    for key, value in poly.items():
        target = key[:4] + (0,)
        result[target] = result.get(target, F(0)) + value * z ** key[4]
    return {key: value for key, value in result.items() if value}


def rational_boundary_checks():
    p, q = variable(2), variable(3)
    t, r, three_q = plus(p, q), plus(p, scaled(q, 4)), scaled(q, 3)
    tests = 0
    for edge in EDGES:
        _, encoded, _ = edge_numerator([{}, {}, {}, {}], edge)
        maps = [{tuple(key[:5]): F(value) for key, value in part} for part in encoded]
        ln, ld, nn, nd = maps
        endpoints = {'zero': (({}, constant(1), t, three_q), ({}, constant(1), constant(1), constant(1))),
                     'diagonal': ((t, r, t, r), (constant(1), constant(1), constant(1), constant(1))),
                     'stationarity': ((t, r, t, r), ({}, constant(1), t, three_q))}[edge]
        for z in (0, 1):
            expected = endpoints[z]
            for numerator, denominator, en, ed in ((ln, ld, expected[0], expected[1]),
                                                    (nn, nd, expected[2], expected[3])):
                require(plus(times(at(numerator, z), ed), scaled(times(at(denominator, z), en), -1)) == {},
                        'rational boundary endpoint')
                tests += 1
        if edge == 'stationarity':
            require(plus(times(three_q, nn, ld), scaled(times(t, plus(ld, scaled(ln, -1)), nd), -1)) == {},
                    'ST edge identity')
            tests += 1
        if edge == 'diagonal':
            require(plus(times(ln, nd), scaled(times(nn, ld), -1)) == {}, 'diagonal edge identity')
            tests += 1
    return tests


@lru_cache(None)
def direct_stencil(n, m):
    # b_(beta,j) = sum a_(k,t) (n-|k|)!/n! prod_i (beta_i)_(k_i)
    #                         * C(j,t)/C(m,t). The returned scale is positive.
    zscale = lcm(*(comb(m, j) for j in range(m + 1)))
    stencil = []
    for beta in product(range(n + 1), repeat=4):
        if sum(beta) > n:
            continue
        parameter_terms = []
        for key in product(*(range(value + 1) for value in beta)):
            multiplier = factorial(n - sum(key))
            for a, b in zip(key, beta):
                multiplier *= factorial(b) // factorial(b - a)
            parameter_terms.append((key, multiplier))
        for j in range(m + 1):
            terms = [(key + (t,), value * comb(j, t) * (zscale // comb(m, t)))
                     for key, value in parameter_terms for t in range(j + 1)]
            stencil.append((beta + (j,), terms))
    return stencil, factorial(n) * zscale


def direct_coefficients(power, n, m):
    stencil, scale = direct_stencil(n, m)
    out = {}
    for beta_j, terms in stencil:
        value = sum(power.get(key, 0) * multiplier for key, multiplier in terms)
        if value:
            out[beta_j] = value
    return out, scale


def faces(coefficients, n, vertices, endpoint=None):
    supports = []
    for key, value in coefficients.items():
        if not value or endpoint is not None and key[4] != endpoint:
            continue
        supports.append(set(i for i, exponent in enumerate((n - sum(key[:4]),) + key[:4]) if exponent))
    nulls = []
    for mask in range(1, 32):
        ids = {i for i in range(5) if mask & (1 << i)}
        if not any(support <= ids for support in supports):
            nulls.append(mask)
    maximal = [mask for mask in nulls if not any(mask != other and mask & other == mask for other in nulls)]
    result = []
    for mask in maximal:
        ids = [i for i in range(5) if mask & (1 << i)]
        excluded = []
        for label, linear in [('p', (0, 0, 1, 0)), ('q', (0, 0, 0, 1)),
                              ('2p-q', (0, 0, 2, -1)), ('2q-p', (0, 0, -1, 2))]:
            if all(sum(F(a) * b for a, b in zip(linear, vertices[i])) == 0 for i in ids):
                excluded.append(label)
        result.append({'vertices': ids, 'excluded_by_strict_size_or_ratio': excluded})
    return result


def expected_certificate():
    domains = json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
    records = []
    for s, triangle, selected in SELECTION:
        domain = next(d for d in domains if d['s'] == s and d['triangle'] == triangle
                      and d['ordering'] == 'A<B' and d['event'] == 'p10')
        source, parts = source_parts(s, triangle)
        edges = []
        for name, (n, m) in zip(EDGES, ((6, 1), (7, 2), (8, 2))):
            poly, mapping, normalization = edge_numerator(parts, name)
            require(max(sum(key[:4]) for key in poly) == n and max(key[4] for key in poly) == m, 'edge degrees')
            charts = []
            for index in selected:
                ids = domain['simplices'][index]
                vertices = [tuple(map(F, domain['vertices'][j])) for j in ids]
                power, a = affine_integer(poly, vertices, n)
                coefficients, b = direct_coefficients(power, n, m)
                require(a > 0 and b > 0, 'positive affine and Bernstein normalization')
                require(integer_from_bernstein(coefficients, n, m) == power, 'inverse Bernstein identity')
                require(all(value > 0 for value in coefficients.values()), 'nonnegative coefficients')
                interior = faces(coefficients, n, vertices)
                require(all(row['excluded_by_strict_size_or_ratio'] for row in interior), 'strict physical faces')
                require(all(face['excluded_by_strict_size_or_ratio'] for endpoint in (0, m) for face in faces(coefficients, n, vertices, endpoint)), 'strict physical endpoint faces')
                count = comb(n + 4, 4) * (m + 1)
                charts.append({'simplex': index, 'vertex_indices': ids, 'parameter_degree': n, 'Z_degree': m,
                               'basis_count': count, 'positive_count': len(coefficients), 'negative_count': 0,
                               'zero_count': count - len(coefficients), 'positive_scale': [a, b],
                               'power_digest': digest([(list(key), value) for key, value in sorted(power.items())]),
                               'coefficient_digest': digest([(list(key), value) for key, value in sorted(coefficients.items())]),
                               'negative_examples': [], 'interior_zero_faces': interior, 'lower_endpoint_zero_faces': [],
                               'strict_for_positive_sizes_and_strict_ratio': True,
                               'Z0_zero_faces': faces(coefficients, n, vertices, 0),
                               'Z1_zero_faces': faces(coefficients, n, vertices, m)})
            edges.append({'edge': name, 'map': mapping, 'positive_normalization': normalization,
                          'polynomial_digest': polynomial_digest(poly), 'charts': charts})
        records.append({'s': s, 'triangle': triangle, 'selected_simplices': selected,
                        'domain_digest': digest(domain), 'source_digest': polynomial_digest(source), 'edges': edges})
    rows = [row for record in records for edge in record['edges'] for row in edge['charts']]
    return {'version': 1, 'ordering': 'A<B', 'event': 'p10',
            'scope': 'partial necessary margin regions; no entire phase or case is closed',
            'variables': ['alpha', 'rho', 'p', 'q', 'lambda', 'nu'],
            'necessary_region': ['0<lambda<nu<1', 'nu>=(p+q)(1-lambda)/(3q)'],
            'form': 'F=Theta-2 alphaS tau beta', 'positive_removed_factor': 'p',
            'boundary_parameter': '0<=Z<=1; interior and both endpoints strict for finite sizes and strict ratio',
            'records': records, 'parameter_charts': 28, 'boundary_charts': len(rows),
            'basis_count': sum(row['basis_count'] for row in rows),
            'positive_count': sum(row['positive_count'] for row in rows),
            'zero_count': sum(row['zero_count'] for row in rows)}


def compare(actual, expected):
    require(actual == expected, 'independently reconstructed certificate differs')


def mutations(actual, expected):
    changes = [
        ('wrong hard sign', lambda d: d['records'][0].__setitem__('s', 1)),
        ('wrong triangle', lambda d: d['records'][0].__setitem__('triangle', 'high')),
        ('wrong ordering', lambda d: d.__setitem__('ordering', 'A>B')),
        ('wrong event', lambda d: d.__setitem__('event', 'p01')),
        ('lost ST bound', lambda d: d['necessary_region'].pop()),
        ('wrong source sign', lambda d: d.__setitem__('form', 'F=-Theta+2 alphaS tau beta')),
        ('wrong removed factor', lambda d: d.__setitem__('positive_removed_factor', 'q')),
        ('changed domain', lambda d: d['records'][0].__setitem__('domain_digest', '0' * 64)),
        ('missing parameter simplex', lambda d: d['records'][1]['selected_simplices'].pop()),
        ('missing boundary simplex', lambda d: d['records'][1]['edges'][2]['charts'].pop()),
        ('duplicated boundary simplex', lambda d: d['records'][0]['edges'][0]['charts'].append(deepcopy(d['records'][0]['edges'][0]['charts'][0]))),
        ('wrong rational edge', lambda d: d['records'][0]['edges'][2]['map'][0][0].__setitem__(1, '2')),
        ('wrong denominator power', lambda d: d['records'][0]['edges'][1]['positive_normalization'].__setitem__('lambda_denominator_power', 0)),
        ('removed vanishing factor', lambda d: d['records'][1]['edges'][0]['positive_normalization']['removed_positive_monomial'].__setitem__(4, 1)),
        ('wrong Z degree', lambda d: d['records'][0]['edges'][1]['charts'][0].__setitem__('Z_degree', 1)),
        ('changed coefficient', lambda d: d['records'][0]['edges'][0]['charts'][0].__setitem__('coefficient_digest', '0' * 64)),
        ('changed normalization', lambda d: d['records'][0]['edges'][0]['charts'][0]['positive_scale'].__setitem__(0, 1)),
        ('false interior face', lambda d: d['records'][0]['edges'][0]['charts'][0].__setitem__('interior_zero_faces', [{'vertices': [0], 'excluded_by_strict_size_or_ratio': []}])),
        ('false endpoint face', lambda d: d['records'][0]['edges'][0]['charts'][0].__setitem__('Z0_zero_faces', [{'vertices': [0], 'excluded_by_strict_size_or_ratio': []}])),
        ('moved simplex vertex', lambda d: d['records'][0]['edges'][0]['charts'][0]['vertex_indices'].reverse()),
    ]
    rejected = []
    for name, change in changes:
        altered = deepcopy(actual)
        change(altered)
        try:
            compare(altered, expected)
        except ValueError:
            rejected.append(name)
        else:
            raise AssertionError('accepted mutation: ' + name)
    return rejected


def main():
    signal.alarm(540)
    start = time.monotonic()
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificate', type=Path, default=HERE / 'region_certificate.json')
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    actual = json.loads(args.certificate.read_text())
    boundary_identities = rational_boundary_checks()
    expected = expected_certificate()
    compare(actual, expected)
    rejected = mutations(actual, expected)
    result = {'status': 'PASS',
              'scope': 'independent pair model40; explicit rational numerators; direct coefficients; inverse and all faces',
              **{key: expected[key] for key in ('parameter_charts', 'boundary_charts', 'basis_count', 'positive_count', 'zero_count')},
              'boundary_identities': boundary_identities, 'face_tests': 84 * 31 * 3,
              'strict_boundary_endpoints': 168,
              'mutations_rejected': rejected, 'certificate_digest': digest(actual),
              'elapsed_seconds': time.monotonic() - start}
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, sort_keys=True))


if __name__ == '__main__':
    main()
