"""Independent exact certificate audit for pure-line cards 54 and 55.

No discovery, LP or historical Bernstein constructor is imported. The local
algebra module reconstructs categorical moments and all margin constraints. Affine
expansion uses explicit multinomial sums; Bernstein conversion uses falling
factorials, and its inverse expands the Bernstein basis by binomial sums.
All arithmetic is integer/Fraction; one process, 540 seconds at most.
"""
import argparse
from fractions import Fraction as F
from functools import lru_cache
import hashlib
from itertools import product
import json
from math import comb, factorial, lcm, prod
from pathlib import Path
import signal
import sys
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round64_review.coverage import verify as verify_coverage
from .algebra import mass_polynomials, high_bounds

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DEFAULT_CANDIDATE = ROOT / 'experiments/round68/certificate.json'
ZERO4 = (0, 0, 0, 0)


def cleaned(poly):
    return {key: value for key, value in poly.items() if value}


def add_term(poly, key, value):
    poly[key] = poly.get(key, 0) + value


def combine(polys, scalars):
    assert len(polys) == len(scalars)
    out = {}
    for poly, scalar in zip(polys, scalars):
        if scalar:
            for key, value in poly.items():
                add_term(out, key, scalar * value)
    return cleaned(out)


def evaluate(poly, point):
    return sum((coefficient * prod(x ** k for x, k in zip(point, powers))
                for powers, coefficient in poly.items()), F(0))


@lru_cache(None)
def compositions(total, length):
    if length == 1:
        return ((total,),)
    return tuple((first,) + rest for first in range(total + 1)
                 for rest in compositions(total - first, length - 1))


@lru_cache(None)
def simplex_indices(degree):
    return tuple(key for total in range(degree + 1) for key in compositions(total, 4))


def interval_substitution(poly):
    """Expand a=(1+tau)/2, t=1/2+(1+tau^2)*v/4 directly.

    This is t=1/2+(1/2-a+a^2)*v; no denominator is cleared, since
    it is one. The input has t-degree at most one. Variables remain
    (alpha,rho,p,q,tau,v); no Poly.substitute or root68 transform is used.
    """
    out = {}
    for key, coefficient in poly.items():
        assert key[5] in (0, 1)
        for j in range(key[4] + 1):
            value = coefficient * F(comb(key[4], j), 2 ** key[4])
            choices = ((j, 0, F(1)),) if not key[5] else (
                (j, 0, F(1, 2)), (j, 1, F(1, 4)), (j + 2, 1, F(1, 4)))
            for tau_degree, v_degree, factor in choices:
                add_term(out, key[:4] + (tau_degree, v_degree), factor * value)
    return cleaned(out)


def source_polynomials(index, sign):
    """Rebuild source order from the frozen independent categorical model."""
    data = mass_polynomials(index, sign, 0, 1, -1)
    alpha, rho, p, q, a, t = map(variable, range(6))
    S, C, R = p + q, data['c_scale'], data['r_scale']
    assert not (C - p * (1 - rho - sign * q) * (3 * rho + sign * q)).terms
    assert not (data['theta_denominator'] - data['H'] * C).terms
    assert not (data['phi_denominator'] - 2 * a * data['J'] * C).terms
    rows = data['mass_numerators']
    names = [f"mass{row['layer']}:{row['kind']}{row['cell']}" for row in rows]
    inequalities = [row['reduced_numerator'] for row in rows]
    names += ['R', 'X<=1/2', 'w<=1/2', 'CO_S_low', 'CO_S_high']
    inequalities += [R, data['scale_bounds']['X'], data['scale_bounds']['w'],
        S * C * (4 * a * S + 2 * (2 * q - p)) - q * R,
        S * C * (6 * p * t + 3 * p - 2 * a * (2 * p - q)) - p * R]
    exact = high_bounds(index, sign, data)
    inequalities += [exact['lower'], exact['upper']]
    names += ['CO_S_high_exact_soft_lower', 'CO_S_high_exact_soft_upper']
    assert len(rows) == 14 and len(inequalities) == 21
    raw = [data['angular'].terms, data['radial'].terms] + [P.terms for P in inequalities]
    assert all(key[5] <= 1 for poly in raw for key in poly)
    return names, raw, data


def affine_expansion(poly, vertices, degree):
    """Substitute x_j=v0_j+sum_i(vi_j-v0_j)*u_i by multinomial sums.

    Multiply by a positive common denominator. A profile monomial of total
    degree k is multiplied by vertex_denominator^(degree-k), hence every
    monomial has the same final scale. The four u variables are independent
    simplex coordinates; lambda0=1-sum(u_i).
    """
    assert len(vertices) == 5 and all(len(point) == 4 for point in vertices)
    vertex_denominator = lcm(*(value.denominator for point in vertices for value in point))
    coefficient_denominator = lcm(*(value.denominator for value in poly.values()))
    forms = [tuple(int((vertices[i][axis] - vertices[0][axis] if i else vertices[0][axis])
                       * vertex_denominator) for i in range(5)) for axis in range(4)]

    @lru_cache(None)
    def linear_power(axis, exponent):
        terms = {}
        for powers in compositions(exponent, 5):
            coefficient = factorial(exponent) // prod(factorial(k) for k in powers)
            coefficient *= prod(c ** k for c, k in zip(forms[axis], powers))
            if coefficient:
                terms[powers[1:]] = coefficient
        return terms

    @lru_cache(None)
    def profile_power(exponents):
        result = {ZERO4: 1}
        for axis, exponent in enumerate(exponents):
            if exponent:
                answer = {}
                for left, a in result.items():
                    for right, b in linear_power(axis, exponent).items():
                        add_term(answer, tuple(i + j for i, j in zip(left, right)), a * b)
                result = cleaned(answer)
        return result

    answer = {}
    for key, coefficient in poly.items():
        assert sum(key[:4]) <= degree
        factor = int(coefficient * coefficient_denominator) * vertex_denominator ** (degree - sum(key[:4]))
        for powers, value in profile_power(key[:4]).items():
            add_term(answer, powers + key[4:], factor * value)
    return cleaned(answer), coefficient_denominator * vertex_denominator ** degree


@lru_cache(None)
def falling(n, k):
    return factorial(n) // factorial(n - k) if 0 <= k <= n else 0


@lru_cache(None)
def profile_weights(exponents, degree):
    """D! times the Bernstein coefficient of u^k on a D-simplex."""
    total = sum(exponents)
    return tuple((beta, factorial(degree - total) * prod(falling(b, k) for b, k in zip(beta, exponents)))
                 for beta in simplex_indices(degree) if all(b >= k for b, k in zip(beta, exponents)))


@lru_cache(None)
def interval_weights(exponent, degree):
    """degree! times the Bernstein coefficient of x^exponent."""
    return tuple((j, factorial(degree - exponent) * falling(j, exponent))
                 for j in range(exponent, degree + 1))


def monomials_to_bernstein(poly, degree, contrast_degree, parameter_degree=1):
    """Direct falling-factorial conversion, with positive factorial scale.

    For a monomial u^k*tau^r*v^s, the coefficient indexed by beta,j,e is
    prod_i(beta_i)_ki/(D)_(sum k) * (j)_r/(A)_r * (e)_s/(V)_s.
    Factorials below multiply all these coefficients by D!*A!*V!.
    """
    out = {}
    for key, coefficient in poly.items():
        assert sum(key[:4]) <= degree and key[4] <= contrast_degree and key[5] <= parameter_degree
        for (beta, w1), (j, w2), (e, w3) in product(
                profile_weights(key[:4], degree), interval_weights(key[4], contrast_degree),
                interval_weights(key[5], parameter_degree)):
            add_term(out, beta + (j, e), coefficient * w1 * w2 * w3)
    return cleaned(out), factorial(degree) * factorial(contrast_degree) * factorial(parameter_degree)


def inverse_bernstein(coefficients, degree, contrast_degree, parameter_degree=1):
    """Expand the simplex/tensor Bernstein basis back to all monomials.

    This inverse uses signed binomial sums; it does not call the forward
    falling-factorial transform or any historical inverse implementation.
    """
    answer = {}
    for key in simplex_indices(degree):
        profile_factor = factorial(degree) // (factorial(degree - sum(key)) * prod(factorial(n) for n in key))
        low_keys = tuple(product(*(range(n + 1) for n in key)))
        for r in range(contrast_degree + 1):
            for s in range(parameter_degree + 1):
                value = 0
                for beta in low_keys:
                    profile_weight = prod(comb(k, b) for k, b in zip(key, beta))
                    for j in range(r + 1):
                        for e in range(s + 1):
                            source = coefficients.get(beta + (j, e), 0)
                            if source:
                                value += ((-1) ** (sum(key) - sum(beta) + r - j + s - e)
                                          * profile_weight * comb(r, j) * comb(s, e) * source)
                value *= profile_factor * comb(contrast_degree, r) * comb(parameter_degree, s)
                if value:
                    answer[key + (r, s)] = value
    return answer


def strict_faces(coefficients, vertices, degree, endpoint):
    """Positive tau-index0 anchors; only four physical zero faces allowed."""
    anchors = []
    for key, coefficient in sorted(coefficients.items()):
        if coefficient > 0 and key[4] == 0 and key[5] == endpoint:
            barycentric = (degree - sum(key[:4]),) + key[:4]
            support = frozenset(i for i, exponent in enumerate(barycentric) if exponent)
            anchors.append((support, key))
    excluded, witnesses = [], []
    tests = (('p', (0, 0, 1, 0)), ('q', (0, 0, 0, 1)),
             ('2p-q', (0, 0, 2, -1)), ('2q-p', (0, 0, -1, 2)))
    for mask in range(1, 32):
        face = frozenset(i for i in range(5) if mask >> i & 1)
        witness = next((key for support, key in anchors if support <= face), None)
        if witness is not None:
            witnesses.append({'face': sorted(face), 'positive_anchor': witness})
        else:
            zeros = [name for name, row in tests
                     if all(sum(x * y for x, y in zip(row, vertices[i])) == 0 for i in face)]
            assert zeros, ('Unresolved physical strictness face', sorted(face), endpoint)
            excluded.append({'face': sorted(face), 'identically_zero_physical_coordinates': zeros})
    assert len(excluded) + len(witnesses) == 31
    return excluded, witnesses


def rational_hash(poly, scale=1):
    records = [[list(key), str(F(value, scale))] for key, value in sorted(poly.items()) if value]
    return hashlib.sha256(json.dumps(records, separators=(',', ':')).encode()).hexdigest()


def check_transformation(raw, transformed):
    count = 0
    for point in ((F(2, 7), F(3, 11), F(1, 13), F(1, 17), F(0), F(0)),
                  (F(5, 9), F(4, 13), F(2, 19), F(3, 23), F(2, 5), F(3, 7)),
                  (F(3, 5), F(2, 3), F(1, 4), F(1, 6), F(1), F(1))):
        tau, v = point[4:]
        a = (1 + tau) / 2
        t = F(1, 2) + (F(1, 2) - a + a * a) * v
        assert t == F(1, 2) + (1 + tau * tau) * v / 4
        assert evaluate(raw, point[:4] + (a, t)) == evaluate(transformed, point)
        count += 1
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--candidate', type=Path, default=DEFAULT_CANDIDATE)
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    parser.add_argument('--root-verification', type=Path, help='Optional comparison only; not a scientific dependency')
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    candidate = json.loads(args.candidate.read_text())
    diagnostic_only = candidate['status'] == 'EXACT_PILOT_DIAGNOSTIC_ONLY'
    if diagnostic_only:
        assert candidate['exact_soft_conditional_means'] is True and candidate['family'] == 'all'
    else:
        assert candidate['status'] == 'RATIONAL_WITNESSES_FOR_EXACT_CHECK'
        assert candidate['equations'] == ['angular', 'radial']
        assert candidate['combination'] == 'orientation*angular+c*radial-sum(d_i*N_i)'
        assert candidate['multipliers_nonnegative'] is True
        assert candidate['contrast_interval'] == ['1/2', '1'] and candidate['upper_endpoint_excluded'] is True
        assert candidate['t_interval'] == ['1/2', '1-a+a^2'] and candidate['parameter_interval'] == ['0', '1']
        assert candidate['positive_denominator_cleared'] == '1'
        assert candidate['exact_soft_conditional_means'] is True and candidate['a_low_conditional_mean'] is False
        assert candidate['exceptional_profile_policy'] == 'none; only p,q,2p-q,2q-p zero faces'
        discovery_path = ROOT / candidate['discovery_source']
        assert discovery_path.resolve() == (ROOT / 'experiments/round68/cover54_55_exact.json').resolve()
        assert hashlib.sha256(discovery_path.read_bytes()).hexdigest() == candidate['discovery_source_sha256']
        discovery = json.loads(discovery_path.read_text())
        assert len(discovery['cases']) == len(candidate['cases'])
        for exported, archived in zip(candidate['cases'], discovery['cases']):
            for key, value in exported.items():
                if key != 'cells':
                    assert value == archived[key]
            assert len(exported['cells']) == len(archived['rows'])
            for cell, row in zip(exported['cells'], archived['rows']):
                attempt = next(a for a in row['attempts'] if 'c' in a and 'd' in a)
                assert {key: cell[key] for key in ('number', 'simplex')} == {key: row[key] for key in ('number', 'simplex')}
                assert cell['orientation'] == attempt['orientation']
                assert F(cell['c']) == F(attempt['c']) and list(map(F, cell['d'])) == list(map(F, attempt['d']))
    frozen_hashes = {
        'experiments/round68_review/full_stationarity.py': '65d85cfb35773162c64d3b1c2ba9f5d8263321f9d448bc604067a847c06c3279',
        'experiments/round68_review/conditional_co.py': '9db444a67e9d2f4156ee60e01850513599f2c9876909f98816546093002d4161'}
    for path, digest in frozen_hashes.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, ('Frozen source changed', path)
    assert [(case['index'], case['sign'], case['eh'], case['lh'], case['order']) for case in candidate['cases']] == [
        (54, -1, 0, 1, -1), (54, 1, 0, 1, -1), (55, -1, 0, 1, -1), (55, 1, 0, 1, -1)]
    records, geometries, source_records = [], [], []
    evaluations = 0
    for case in candidate['cases']:
        index, sign = case['index'], case['sign']
        names, raw, algebra = source_polynomials(index, sign)
        assert names == case['nonnegative_polynomials']
        polys = [interval_substitution(P) for P in raw]
        evaluations += sum(check_transformation(P, Q) for P, Q in zip(raw, polys))
        degree = max(sum(key[:4]) for P in polys for key in P)
        adegree = max(key[4] for P in polys for key in P)
        assert (degree, adegree, case['v_degree']) == (7, 4, 1)
        assert (case['profile_degree'], case['a_degree']) == (degree, adegree)
        if diagnostic_only:
            assert case['t_interval'] == ['1/2', '1-a+a^2']
        domain = case['domain']
        geometry = verify_coverage(domain, algebra['margin_rows'])
        geometries.append({'index': index, 'sign': sign, **geometry})
        cells = case['rows'] if diagnostic_only else case['cells']
        assert len(cells) == len(domain['simplices'])
        if diagnostic_only:
            assert len(cells) == case['tested_cells'] == case['total_cells']
        source_records.append({'index': index, 'sign': sign, 'sources': names,
            'raw_polynomial_sha256': [rational_hash(P) for P in raw],
            'transformed_polynomial_sha256': [rational_hash(P) for P in polys],
            'gel68_reconstruction_sha256': algebra['reviewed_polynomial_sha256']})
        points = [tuple(map(F, point)) for point in domain['vertices']]
        expected = {tuple(cell) for cell in domain['simplices']}
        seen = set()
        for row in cells:
            simplex = tuple(row['simplex'])
            assert row['number'] < len(domain['simplices']) and domain['simplices'][row['number']] == row['simplex']
            assert simplex in expected and simplex not in seen
            seen.add(simplex)
            attempt = next(a for a in row['attempts'] if 'c' in a and 'd' in a) if diagnostic_only else row
            orientation, c, dd = attempt['orientation'], F(attempt['c']), list(map(F, attempt['d']))
            assert orientation in (-1, 1) and len(dd) == len(names) and all(d >= 0 for d in dd)
            # Only the mass signs are used for these four cases. No newer
            # conditional CO inequality is needed by a nonzero multiplier.
            assert not any(dd[14:])
            combined = combine(polys, [F(orientation), c] + [-d for d in dd])
            assert combined
            vertices = [points[i] for i in simplex]
            assert len(vertices) == 5
            affine, affine_scale = affine_expansion(combined, vertices, degree)
            coefficients, bernstein_scale = monomials_to_bernstein(affine, degree, adegree)
            assert inverse_bernstein(coefficients, degree, adegree) == {
                key: value * bernstein_scale for key, value in affine.items()}
            assert all(value >= 0 for value in coefficients.values())
            if diagnostic_only:
                assert len(coefficients) == attempt['positive_coefficients']
            u = (F(1, 7), F(2, 7), F(1, 7), F(1, 7))
            barycentric = (1 - sum(u),) + u
            profile = tuple(sum(weight * point[axis] for weight, point in zip(barycentric, vertices)) for axis in range(4))
            assert evaluate(combined, profile + (F(2, 5), F(3, 7))) == F(
                evaluate(affine, u + (F(2, 5), F(3, 7))), affine_scale)
            evaluations += 1
            exclusions, anchors = [], []
            for endpoint in (0, 1):
                excluded, witnesses = strict_faces(coefficients, vertices, degree, endpoint)
                exclusions.append(excluded)
                anchors.append(witnesses)
            total_scale = affine_scale * bernstein_scale
            records.append({'index': index, 'sign': sign, 'number': row['number'], 'simplex': simplex,
                'orientation': orientation, 'c': str(c), 'd': list(map(str, dd)),
                'coefficient_slots': comb(degree + 4, 4) * (adegree + 1) * 2,
                'positive_coefficients': len(coefficients),
                'rational_coefficient_sha256': rational_hash(coefficients, total_scale),
                'excluded_faces_by_v_endpoint': exclusions, 'strict_anchor_witnesses_by_v_endpoint': anchors,
                'inverse_basis_identity': 'PASS'})
        assert seen == expected
        print(index, sign, len(seen), 'PASS', flush=True)
    assert len(records) == 66
    paired_hashes = None
    root_report_sha256 = None
    if args.root_verification is not None:
        root_verification = json.loads(args.root_verification.read_text())
        assert root_verification['status'] == 'PASS_EXACT_CONDITIONAL_MASS_CONTRADICTION'
        if not diagnostic_only:
            assert root_verification['certificate_sha256'] == hashlib.sha256(args.candidate.read_bytes()).hexdigest()
        root_rows = {(case['index'], case['sign'], cell['number'], tuple(cell['simplex'])): cell
                     for case in root_verification['cases'] for cell in case['cells']}
        assert len(root_rows) == len(records)
        for row in records:
            reference = root_rows[(row['index'], row['sign'], row['number'], tuple(row['simplex']))]
            for key in ('orientation', 'c', 'd', 'coefficient_slots', 'positive_coefficients', 'rational_coefficient_sha256'):
                assert row[key] == reference[key], ('Root/independent disagreement', key, row['index'], row['sign'], row['number'])
        paired_hashes = len(records)
        root_report_sha256 = hashlib.sha256(args.root_verification.read_bytes()).hexdigest()
    forbidden = ('experiments.round62_pure_cube.probe_universal', 'experiments.round63_review.transforms',
                 'experiments.round40_central.rational_lp', 'experiments.round64_double.strict_probe',
                 'experiments.round68.probe', 'experiments.round67_co.full_mass_probe')
    assert not any(name in sys.modules for name in forbidden), 'Unexpected discovery or historical converter import'
    dependencies = (
        'experiments/round68_certificate_review/algebra.py', 'experiments/round64_review/coverage.py',
        'experiments/round64_review/inventory.py', 'experiments/round62_pure_cube/universal_polynomial.py',
        'experiments/round51/soft_orders.json')
    report = {'status': 'PASS_INDEPENDENT_EXACT_CERTIFICATE_54_55',
        'scope': 'T3; IG/CP/PB; strict hard1000; eight positive integer populations; all seven soft columns tight; zero masses and singular matrices allowed',
        'candidate_status_retained': candidate['status'],
        'candidate_path': str(args.candidate.resolve()), 'candidate_sha256': hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
        'geometry_method': 'local rank-six margin reconstruction and exact projection, complete vertex sets, frozen facet and oriented-chain auditor',
        'geometries': geometries, 'profile_degree': 7, 'tau_degree': 4, 'v_degree': 1,
        'interval': {'a': ['1/2', '1'], 'a_upper_excluded': True, 't': ['1/2', '1-a+a^2'],
                     'substitution': 'a=(1+tau)/2; t=1/2+(1+tau^2)*v/4', 'positive_multiplier_cleared': '1'},
        'cells': len(records), 'coefficient_slots': sum(row['coefficient_slots'] for row in records),
        'positive_coefficients': sum(row['positive_coefficients'] for row in records),
        'excluded_faces': sum(len(faces) for row in records for faces in row['excluded_faces_by_v_endpoint']),
        'strict_anchor_faces': sum(len(faces) for row in records for faces in row['strict_anchor_witnesses_by_v_endpoint']),
        'arithmetic_exception_faces': 0, 'only_mass_constraints_have_nonzero_multipliers': True,
        'direct_exact_evaluation_checks': evaluations, 'inverse_basis_identities': len(records),
        'independent_rational_hashes_agree_with_root': paired_hashes,
        'optional_root_verification_sha256': root_report_sha256,
        'forbidden_modules_confirmed_absent': list(forbidden),
        'frozen_model_sources_sha256': frozen_hashes,
        'discovery_or_LP_imported': False, 'historical_Bernstein_constructor_imported': False,
        'compiled_formalization': False,
        'dependencies_sha256': {path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest() for path in dependencies},
        'source_polynomials': source_records, 'rows': records, 'elapsed_seconds': time.monotonic() - started}
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({key: report[key] for key in ('status', 'cells', 'coefficient_slots', 'positive_coefficients',
        'excluded_faces', 'strict_anchor_faces', 'arithmetic_exception_faces', 'elapsed_seconds')}, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
