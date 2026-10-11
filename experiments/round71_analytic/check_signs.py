"""Independent exact audit of a resultant/necessary-sign certificate.

The stationary polynomials are reconstructed from the frozen independent
round68_review moments. No discovery script or historical Bernstein converter
is imported. All substitutions use direct binomial expansion, and every
Bernstein conversion is inverted coefficient by coefficient.
"""
from fractions import Fraction as F
from copy import deepcopy
from hashlib import sha256
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path
import argparse
import json
import signal

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round68_review.full_stationarity import mass_polynomials
from .model import divide_monomial, reconstruct, same, t_parts

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def source(k):
    z, q, a, unused, unused2, t = map(variable, range(6))
    model = mass_polynomials(114, -1, 1, 0, 1)
    replacement = (z*q, 1-k*q, z*q, q, a, t)
    U = model['angular'].substitute(replacement)
    V = model['radial'].substitute(replacement)
    N = model['N_h'].substitute(replacement)
    u0, u1 = t_parts(U)
    v0, v1 = t_parts(V)
    n0, n1 = t_parts(N)
    E = u0*v1-u1*v0
    Fexp = u0+u1*(1+a-a*a)
    Ftheta = u1*n0-n1*u0
    # Identities establishing the necessary signs use no division by a slope.
    same(E, U*v1-u1*V)
    same(Fexp, U+u1*(1+a-a*a-t))
    same(Ftheta, u1*N-n1*U)
    rows = {}
    for name, poly, power in [('A1', u1, 4), ('E', E, 9),
                              ('Fexp', Fexp, 5), ('Ftheta', Ftheta, 9)]:
        rows[name] = divide_monomial(poly, (0, power, 0, 0, 0, 0))
    # Match the hard-normal reconstruction without importing the other agent.
    nr = reconstruct(k)
    same(rows['Ftheta'], 9*z*z*nr['angular'].substitute((z, q, a, 0, 0, 0)))
    return rows


def rational_box(poly, L0, L1, lower, upper, clearing_degree):
    """L^degree P(z,v/L,(1+tau)/2), z=lower+(upper-lower)x."""
    expanded = {}
    for key, value in poly.terms.items():
        assert not any(key[3:])
        iz, iq, ia = key[:3]
        remaining = clearing_degree-iq
        assert remaining >= 0
        for j in range(remaining+1):
            coefficient = value*comb(remaining, j)*L0**(remaining-j)*L1**j
            if not coefficient:
                continue
            power_z = iz+j
            for x in range(power_z+1):
                zco = coefficient*comb(power_z, x)*lower**(power_z-x)*(upper-lower)**x
                for tau in range(ia+1):
                    target = (x, iq, tau)
                    expanded[target] = expanded.get(target, F(0))+zco*F(comb(ia, tau), 2**ia)
    return {key: value for key, value in expanded.items() if value}


def bernstein(power, degrees):
    out = dict(power)
    for axis, degree in enumerate(degrees):
        converted = {}
        for key, value in out.items():
            i = key[axis]
            assert i <= degree
            for j in range(i, degree+1):
                target = list(key)
                target[axis] = j
                target = tuple(target)
                converted[target] = converted.get(target, F(0))+value*F(comb(j, i), comb(degree, i))
        out = {key: value for key, value in converted.items() if value}
    return {key: out.get(key, F(0)) for key in product(*(range(n+1) for n in degrees))}


def inverse_bernstein(values, degrees):
    out = dict(values)
    for axis, degree in enumerate(degrees):
        converted = {}
        for target in product(*(range(n+1) for n in degrees)):
            power = target[axis]
            value = F(0)
            for j in range(power+1):
                key = list(target)
                key[axis] = j
                value += (-1)**(power-j)*comb(power, j)*out.get(tuple(key), F(0))
            value *= comb(degree, power)
            if value:
                converted[target] = value
        out = converted
    return out


def audit_case(case):
    k = case['k']
    assert k in (2, 3)
    rows = source(k)
    lower, upper = map(F, case['z_interval'])
    L0, L1 = map(F, case['L_coefficients'])
    allowed = [(2, F(7, 8), F(8, 5), F(8), F(-2)),
               (2, F(8, 5), F(2), F(0), F(3)),
               (3, F(5, 4), F(2), F(12), F(-2))]
    assert (k, lower, upper, L0, L1) in allowed
    assert case['orientation'] == 1
    assert case['coefficient_order'] == 'lexicographic(x,v,tau)'
    assert min(L0+L1*lower, L0+L1*upper) > 0
    degrees = tuple(case['tensor_degrees'])
    assert degrees == (12, 5, 4)
    coefficients = {}
    report = {}
    for name, poly in rows.items():
        declared = case['source_normalizations'][name]
        assert declared['q_division_degree'] == dict(A1=4, E=9, Fexp=5, Ftheta=9)[name]
        assert declared['q_clearing_degree'] == max(key[1] for key in poly.terms)
        power = rational_box(poly, L0, L1, lower, upper, declared['q_clearing_degree'])
        co = bernstein(power, degrees)
        assert inverse_bernstein(co, degrees) == power
        coefficients[name] = co
        report[name] = dict(slots=len(co), positive=sum(v > 0 for v in co.values()),
                            minimum=str(min(co.values())), inverse_identity=True)
    assert min(coefficients['A1'].values()) > 0
    keys = list(product(*(range(n+1) for n in degrees)))
    expected_A1 = dict(zip(keys, map(F, case['coefficients']['A1'])))
    assert coefficients['A1'] == expected_A1
    assert len(case['coefficients']['A1']) == len(expected_A1) == 390
    assert min(expected_A1.values()) == F(case['minimum_coefficients']['A1'])
    u, v = F(case['mu']), F(case['nu'])
    assert u >= 0 and v >= 0
    combined = {key: coefficients['E'][key]
                -u*coefficients['Fexp'][key]-v*coefficients['Ftheta'][key]
                for key in coefficients['E']}
    expected = dict(zip(keys, map(F, case['coefficients']['separator'])))
    assert combined == expected
    assert len(case['coefficients']['separator']) == len(expected) == 390
    assert min(combined.values()) > 0
    assert min(combined.values()) == F(case['minimum_coefficients']['separator'])
    for name, values in [('A1', expected_A1), ('separator', expected)]:
        normalized = {'degrees': list(degrees), 'coefficients': [str(values[key]) for key in keys]}
        digest = sha256(json.dumps(normalized, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
        assert digest == case['coefficient_hashes'][name]
    witness = dict(exposure_multiplier=str(u), theta_multiplier=str(v), slots=len(combined),
                   minimum=str(min(combined.values())))
    return dict(k=k, z_interval=case['z_interval'], L_coefficients=case['L_coefficients'],
                reconstructed_identities=4, rows=report, witness=witness,
                necessary_signs='A1>0; Fexp=A1(T-t)>=0; Ftheta=A1*Nh>=0 at angular=0',
                singular_matrices_allowed=True, zero_hard_mass_allowed=True)


def old_profile_checks(data):
    archive_path = ROOT/'experiments/round70_construct/verification_large.json'
    archive = json.loads(archive_path.read_text())
    quotient_path = ROOT/'experiments/round69_construct/resultants.json'
    quotient_data = json.loads(quotient_path.read_text())
    quotient = next(row['quotient'] for row in quotient_data['rows']
                    if (row['index'], row['sign']) == (114, -1))
    reports = []
    for row in archive['negative_Q_interior_examples']:
        k = row['k']
        l, r, A, B = map(int, row['profile']['l_r_a0_b0'])
        assert A == 1 and B == r-k and k in (2, 3)
        populations = [l-1, 1, k, r-k, l-2, 2, k+1, r-k-1]
        assert all(n > 0 for n in populations)
        assert populations == list(map(int, row['profile']['populations']))
        c = 2*l-r
        assert c > 0 and 2*r-l > 0
        residue = row['profile']['CP_class']['q_residue']
        period = row['profile']['CP_class']['q_period']
        assert (2*c*residue-(2*r+4)) % (3*l) == 0
        assert (c*residue-(r+3*B-1)) % (3*r) == 0
        assert period == lcm(3*l//gcd(2*c, 3*l), 3*r//gcd(c, 3*r))
        p, q, z = F(1, l), F(1, r), F(r, l)
        theta_interval = (max(0, 4*p-2*k*q, 8*p-(4*k+2)*q),
                          min(2-2*k*q, 4*p, 8*p-(3*k+1)*q))
        phi_interval = (max(0, 1-4*k*q), min(1-2*p, 1+2*p-4*k*q))
        assert theta_interval[0] < theta_interval[1]
        assert phi_interval[0] < phi_interval[1]
        case = next(case for case in data['cases']
                    if case['k'] == k and F(case['z_interval'][0]) <= z <= F(case['z_interval'][1]))
        low, high = map(F, case['z_interval'])
        L0, L1 = map(F, case['L_coefficients'])
        x, v = (z-low)/(high-low), q*(L0+L1*z)
        assert 0 <= x <= 1 and 0 < v <= 1
        degrees = case['tensor_degrees']
        keys = list(product(*(range(n+1) for n in degrees)))
        co = dict(zip(keys, map(F, case['coefficients']['separator'])))
        angle_coefficients = []
        for h in range(degrees[2]+1):
            coefficient = sum(co[i, j, h]*comb(degrees[0], i)*x**i*(1-x)**(degrees[0]-i)
                              *comb(degrees[1], j)*v**j*(1-v)**(degrees[1]-j)
                              for i in range(degrees[0]+1) for j in range(degrees[1]+1))
            assert coefficient > 0
            angle_coefficients.append(coefficient)
        angle = F(row['a'])
        values = (p, 1-k*q, p, q, angle, F(0))
        value = sum(F(term['coefficient'])*product_fraction(x**power for x, power in zip(values, term['powers']))
                    for term in quotient)
        assert value == F(row['Q_value']) < 0
        reports.append(dict(k=k, profile=[l, r, A, B, -1], CP_residue=residue, CP_period=period,
                            z=str(z), box_number=case['number'], x=str(x), v=str(v),
                            theta_interval=list(map(str, theta_interval)), phi_interval=list(map(str, phi_interval)),
                            old_negative_Q=str(value), old_angle=str(angle),
                            separator_angle_bernstein=list(map(str, angle_coefficients)),
                            conclusion='All angular roots in [1/2,1) fail at least one necessary sign; no root isolation repeated.'))
    assert len(reports) == 2
    return reports


def product_fraction(values):
    answer = F(1)
    for value in values:
        answer *= value
    return answer


def mutation_checks(case):
    mutations = []
    changed = deepcopy(case)
    changed['source_normalizations']['E']['q_division_degree'] = 8
    mutations.append(('wrong_q_factor', changed))
    changed = deepcopy(case)
    changed['coefficients']['A1'][0] = str(F(changed['coefficients']['A1'][0])+1)
    mutations.append(('altered_A1_coefficient', changed))
    changed = deepcopy(case)
    changed['nu'] = '-1'
    mutations.append(('reversed_mass_sign', changed))
    rejected = []
    for name, changed in mutations:
        try:
            audit_case(changed)
        except AssertionError:
            rejected.append(name)
        else:
            raise AssertionError(('mutation accepted', name))
    return rejected


def main():
    signal.alarm(540)
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', type=Path, default=ROOT/'experiments/round71_construct/certificate.json')
    ap.add_argument('--k', type=int, choices=(2, 3))
    ap.add_argument('--output', type=Path, default=HERE/'signs_verification.json')
    args = ap.parse_args()
    raw = args.input.read_bytes()
    data = json.loads(raw)
    assert data['schema'] == 'finite-causal-lab.normal-compatibility-separator.v1'
    assert data['context'] == dict(index=114, sign=-1, eh=1, lh=0, order=1)
    assert len(data['cases']) == 3
    assert [case['number'] for case in data['cases']] == [0, 1, 2]
    selected = [case for case in data['cases'] if args.k is None or case['k'] == args.k]
    assert len(selected) == (3 if args.k is None else 2 if args.k == 2 else 1)
    reports = [audit_case(case) for case in selected]
    old_profiles = old_profile_checks(data)
    mutations = mutation_checks(data['cases'][0])
    out = dict(status='INDEPENDENT_EXACT_SIGN_CERTIFICATE_PASS',
               certificate_path=str(args.input.relative_to(ROOT)), certificate_sha256=sha256(raw).hexdigest(),
               cases=reports, strict_coefficient_slots=sum(2*row['witness']['slots'] for row in reports),
               old_CP_counterexamples=old_profiles, rejected_mutations=mutations,
               scope='card114-,hard10,t>1,a0=1,seven soft columns tight')
    args.output.write_text(json.dumps(out, indent=2)+'\n')
    print(out['status'], 'cases', len(reports), 'strict slots', out['strict_coefficient_slots'], flush=True)


if __name__ == '__main__':
    main()
