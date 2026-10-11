"""Independent model45, global gamma, Pascal coefficients, faces and mutations."""
from copy import deepcopy
from fractions import Fraction as F
from math import comb, factorial, lcm
from pathlib import Path
import argparse
import hashlib
import json
import signal
import sys
import time

from independent_model import sources, ROOT
from pascal_coefficients import direct_coefficients

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from polynomial_exact import plus, scaled, times, variable, constant, divide_linear, evaluate
from bernstein_exact import affine_integer, integer_from_bernstein
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import digest, polynomial_digest


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational_nu(poly, denominator_degree):
    p, q, t = variable(2), variable(3), variable(4)
    numerator = plus(p, q, scaled(times(q, t), 3))
    denominator = plus(p, scaled(q, 4))
    npowers, dpowers = [constant(1)], [constant(1)]
    for _ in range(denominator_degree):
        npowers.append(times(npowers[-1], numerator))
        dpowers.append(times(dpowers[-1], denominator))
    require(all(key[4] <= denominator_degree for key in poly), 'nu denominator power')
    return plus(*(times({key[:4] + (0,): value}, npowers[key[4]], dpowers[denominator_degree - key[4]])
                  for key, value in poly.items()))


def remove_total_once(poly):
    quotient, remainder = divide_linear(poly, 2, 3)
    require(not remainder, 'exact removed factor p+q')
    _, extra_remainder = divide_linear(quotient, 2, 3)
    require(bool(extra_remainder), 'no undocumented second total factor')
    return quotient


def change_interval(poly):
    out = {}
    for key, value in poly.items():
        for j in range(key[4] + 1):
            target = key[:4] + (j,)
            out[target] = out.get(target, F(0)) + value * comb(key[4], j) * F(1, 3) ** (key[4] - j) * F(2, 3) ** j
    return {key: value for key, value in out.items() if value}


def parameter_faces(coefficients, degree, vertices):
    # Enumerate every nonempty face.  At 0<t<1 every interval Bernstein
    # basis is positive, so only parameter support determines a zero face.
    support = [set(i for i, exponent in enumerate((degree - sum(key[:4]),) + key[:4]) if exponent)
               for key, value in coefficients.items() if value > 0]
    null = []
    for mask in range(1, 32):
        face = set(i for i in range(5) if mask & (1 << i))
        if not any(item <= face for item in support):
            null.append(mask)
    maximal = [mask for mask in null if not any(mask != other and mask & other == mask for other in null)]
    rows = []
    for mask in maximal:
        ids = [i for i in range(5) if mask & (1 << i)]
        excluded = []
        for name, row in [('p', (0, 0, 1, 0)), ('q', (0, 0, 0, 1)),
                          ('2p-q', (0, 0, 2, -1)), ('2q-p', (0, 0, -1, 2))]:
            if all(sum(F(a) * x for a, x in zip(row, vertices[i])) == 0 for i in ids):
                excluded.append(name)
        rows.append({'vertices': ids, 'excluded_by_strict_size_or_ratio': excluded})
    require(all(row['excluded_by_strict_size_or_ratio'] for row in rows), 'unexcluded zero face')
    return rows


def coefficient_row(poly, vertices, degree, interval_degree, target_scale=None):
    power, scale = affine_integer(poly, vertices, degree)
    if target_scale is not None:
        converted = {key: F(value * target_scale, scale) for key, value in power.items()}
        require(all(value.denominator == 1 for value in converted.values()), 'integer common normalization')
        power = {key: value.numerator for key, value in converted.items()}
        scale = target_scale
    coefficients, b = direct_coefficients(power, degree, interval_degree)
    require(integer_from_bernstein(coefficients, degree, interval_degree) == power, 'inverse polynomial identity')
    require(all(value > 0 for value in coefficients.values()), 'negative coefficient')
    faces = parameter_faces(coefficients, degree, vertices)
    count = comb(degree + 4, 4) * (interval_degree + 1)
    row = {'parameter_degree': degree, 'basis_count': count,
           'positive_count': len(coefficients), 'negative_count': 0, 'zero_count': count - len(coefficients),
           'positive_scale': [scale, b],
           'power_digest': digest([(list(key), value) for key, value in sorted(power.items())]),
           'coefficient_digest': digest([(list(key), value) for key, value in sorted(coefficients.items())]),
           'negative_examples': [], 'interior_zero_faces': faces,
           'strict_for_positive_sizes_and_strict_ratio': True}
    return row, coefficients


def expected():
    data = sources()
    domains = json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())['domains']
    domain = next(d for d in domains if d['s'] == 1 and d['triangle'] == 'low' and d['event'] == 'p10' and d['ordering'] == 'A<B')
    ids = domain['simplices'][1]
    require(ids == [0, 1, 2, 4, 5], 'remaining simplex contract')
    vertices = [tuple(map(F, domain['vertices'][i])) for i in ids]
    nz, _ = coefficient_row(change_interval(data['NZ']), vertices, 7, 3)
    nz.update(lambda_degree=3, lower_endpoint_zero_faces=[], form='NZ',
              source_digest=polynomial_digest(data['NZ']), nu_interval=['1/3', '1'])
    critical = remove_total_once(rational_nu(data['critical'], 6))
    mass = remove_total_once(rational_nu(data['H'], 6))
    combined = remove_total_once(rational_nu(data['combined'], 6))
    require(combined == plus(critical, times(data['gamma'], mass)), 'global polynomial correction')
    require(max(sum(key[:4]) for key in critical) == 23 and max(key[4] for key in critical) == 6, 'critical degrees')
    require(max(sum(key[:4]) for key in mass) == 16 and max(key[4] for key in mass) == 4, 'mass degrees')
    # Reconstruct the builder's integer scale algebraically, without importing
    # its affine barycentric multiplier or its coefficient construction.
    vertex_scale = lcm(*(x.denominator for row in vertices for x in row))
    ca = lcm(*(value.denominator for value in critical.values())) * vertex_scale ** 23
    ha = lcm(*(value.denominator for value in mass.values())) * vertex_scale ** 16 * 30 ** 3
    target_scale = lcm(ca, ha)
    conditional, coefficients = coefficient_row(combined, vertices, 23, 6, target_scale)
    conditional.update(nu_degree=6, form='Cnu+gammaH', nu_map='(p+q+3q t)/(p+4q)', t_interval=['0', '1'],
                       removed_positive_factor='p+q', cleared_positive_denominator='(p+4q)^6',
                       critical_digest=polynomial_digest(data['critical']), mass_obstruction_digest=polynomial_digest(data['H']))
    # One independent rational point additionally checks the conversion scale.
    point = tuple(sum(vertex[j] for vertex in vertices) / 5 for j in range(4)) + (F(1, 2),)
    value = evaluate(combined, point)
    numerator = 0
    for key, coefficient in coefficients.items():
        alpha = (23 - sum(key[:4]),) + key[:4]
        multinomial = factorial(23)
        for power in alpha:
            multinomial //= factorial(power)
        numerator += coefficient * multinomial * comb(6, key[4])
    direct_value = F(numerator, target_scale * conditional['positive_scale'][1] * 5 ** 23 * 2 ** 6)
    require(value == direct_value, 'rational Bernstein evaluation')
    doc = {
        'version': 1, 'theorem': 'ML47', 's': 1, 'triangle': 'low', 'event': 'p10',
        'ordering': 'A<B', 'simplex': 1, 'vertex_indices': ids, 'domain_digest': digest(domain),
        'gamma': '49(p+q)^3(1-alpha-rho-q)^2', 'gamma_coefficient': '1',
        'mass_obstruction': 'H=-Rw-(3mu1-3)tau NX', 'records': [nz, conditional],
        'basis_count': nz['basis_count'] + conditional['basis_count'],
        'scope': 'Remaining low-plus simplex1 only; NZ>0 excludes singular stationarity, and Cnu+gammaH>0 contradicts Cnu=0,H<=0. Combine with MR46 for the full low-plus domain.',
    }
    return doc, str(value)


def inventory():
    doc = json.loads((HERE / 'manifest.json').read_text())
    owned = sorted(path.relative_to(ROOT).as_posix() for path in HERE.rglob('*')
                   if path.is_file() and '__pycache__' not in path.parts and path.name != 'manifest.json')
    owned.append('proofs/middle_low_plus_obstruction.md')
    require(sorted(owned) == sorted(row['path'] for row in doc['files'] if row['role'] == 'owned'), 'owned inventory completeness')
    for row in doc['files']:
        path = ROOT / row['path']
        require(hashlib.sha256(path.read_bytes()).hexdigest() == row['sha256'], 'manifest mismatch: ' + row['path'])
    return len(doc['files'])


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument('--certificate', type=Path, default=HERE / 'certificate.json')
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    parser.add_argument('--baseline', action='store_true')
    args = parser.parse_args()
    start = time.monotonic()
    actual = json.loads(args.certificate.read_text())
    if args.baseline:
        files = inventory()
        require(actual['theorem'] == 'ML47' and actual['basis_count'] == 124170, 'baseline scientific contract')
        print(json.dumps({'status': 'PASS', 'mode': 'frozen_inventory', 'files': files, 'elapsed_seconds': time.monotonic() - start}, sort_keys=True))
        return
    wanted, rational_value = expected()
    require(actual == wanted, 'independently reconstructed certificate differs')
    changes = [
        ('wrong sign domain', lambda d: d.__setitem__('s', -1)),
        ('wrong triangle', lambda d: d.__setitem__('triangle', 'high')),
        ('wrong order', lambda d: d.__setitem__('ordering', 'A>B')),
        ('wrong line event', lambda d: d.__setitem__('event', 'p01')),
        ('wrong simplex', lambda d: d.__setitem__('simplex', 0)),
        ('changed vertices', lambda d: d['vertex_indices'].reverse()),
        ('weakened nu bound', lambda d: d['records'][1].__setitem__('nu_map', 't')),
        ('wrong NZ interval', lambda d: d['records'][0].__setitem__('nu_interval', ['0', '1'])),
        ('wrong mass correction', lambda d: d.__setitem__('gamma', '49(p+q)^2(1-alpha-rho-q)^2')),
        ('wrong correction sign', lambda d: d.__setitem__('gamma_coefficient', '-1')),
        ('omitted NZ prerequisite', lambda d: d['records'].pop(0)),
        ('lost denominator clearing', lambda d: d['records'][1].__setitem__('cleared_positive_denominator', '(p+4q)^4')),
        ('lost total factor', lambda d: d['records'][1].__setitem__('removed_positive_factor', '1')),
        ('wrong parameter degree', lambda d: d['records'][1].__setitem__('parameter_degree', 22)),
        ('changed normalization', lambda d: d['records'][1]['positive_scale'].__setitem__(0, 1)),
        ('changed critical coefficient', lambda d: d['records'][1].__setitem__('coefficient_digest', '0' * 64)),
        ('changed NZ coefficient', lambda d: d['records'][0].__setitem__('coefficient_digest', '0' * 64)),
        ('changed polynomial identity', lambda d: d['records'][1].__setitem__('power_digest', '0' * 64)),
        ('false strict face', lambda d: d['records'][1].__setitem__('interior_zero_faces', [])),
        ('changed mass source', lambda d: d['records'][1].__setitem__('mass_obstruction_digest', '0' * 64)),
    ]
    rejected = []
    for name, change in changes:
        mutated = deepcopy(actual)
        change(mutated)
        try:
            require(mutated == wanted, name)
        except ValueError:
            rejected.append(name)
        else:
            raise AssertionError('accepted mutation: ' + name)
    report = {
        'status': 'PASS', 'theorem': 'ML47', 'basis_count': wanted['basis_count'],
        'positive_count': sum(row['positive_count'] for row in wanted['records']),
        'zero_count': sum(row['zero_count'] for row in wanted['records']),
        'forms': 2, 'parameter_faces_checked': 62, 'polynomial_identities': 17,
        'mutations_rejected': rejected, 'certificate_digest': digest(actual),
        'rational_evaluation': rational_value,
        'scope': 'Category-count model45, global gamma formula, direct Pascal binomial coefficients, exact inverse identities and all parameter faces. No builder or reverse model imported.',
        'elapsed_seconds': time.monotonic() - start,
    }
    args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(report, sort_keys=True))


if __name__ == '__main__':
    main()
