"""Exact critical-polynomial certificate on the four necessary domains.

The lower-half conversion uses an exact binomial restriction of the full
lambda Bernstein coefficients, followed by a second inverse identity.
"""
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import strip_positive_size, zero_faces, digest, polynomial_digest
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from phase_tables import supports

VERSION = 1
STATUS = 'EXACT_PREFIX_AND_LOWER_HALF_STRICT'
NORMALIZATION = {
    'Mhat': '9pq(p+q)M', 'bhat': '3pq b',
    'physical_amplitudes': '3(p+q)(NX,NU)/D',
    'critical': 'Nprime D-N Dprime', 'positive_factor_removed': 'p+q',
    'prefix': 'b0>0,b1..b5>=0; b6 unrestricted',
    'lower_half': 'lambda=Z/2; Bernstein coefficients multiplied by64',
    'independent_determinant': 'LD42 D>0 on[0,1)',
}


def get_domain(s, event):
    domains = json.loads((ROOT / 'experiments/round41/lower_domains.json').read_text())['domains']
    return next(d for d in domains if d['s'] == s and d['event'] == event)


def cells(event):
    _, rows = supports('1000', 'A<B', 'low', 0 if event == 'zero' else 2)
    return [[kind, list(indices)] for kind, indices in rows]


def restrict_half(bern, degree=6):
    """64 times coefficients of B(lambda) with lambda=Z/2."""
    groups = {}
    for key, value in bern.items():
        groups.setdefault(key[:4], {})[key[4]] = value
    out = {}
    for key, values in groups.items():
        for j in range(degree+1):
            value = 2**(degree-j)*sum(comb(j,k)*v for k,v in values.items() if k <= j)
            if value:
                out[key+(j,)] = value
    return out


def primitive_digest(coeff):
    common = 0
    for value in coeff.values():
        common = gcd(common,abs(value))
    assert common > 0
    return digest([(list(k),v//common) for k,v in sorted(coeff.items())])


def make_certificate(model, s, event):
    domain = get_domain(s, event)
    poly, removed = strip_positive_size(model['critical'])
    n = max(sum(key[:4]) for key in poly)
    m = max(key[4] for key in poly)
    assert n == 17 and m == 6 and removed == 1
    rows = []
    for i, indices in enumerate(domain['simplices']):
        vertices = [tuple(map(F, domain['vertices'][j])) for j in indices]
        power, a = affine_integer(poly, vertices, n)
        bern, b = integer_to_bernstein(power, n, m)
        assert integer_from_bernstein(bern, n, m) == power
        negative = [[list(key), value] for key,value in sorted(bern.items()) if value < 0]
        counts = [sum(key[4] == j and value < 0 for key,value in bern.items()) for j in range(m+1)]
        assert not any(counts[:m])
        prefix = {key:value for key,value in bern.items() if key[4] < m}
        prefix_faces = zero_faces(prefix, n, vertices, True)
        assert all(face['excluded_by_strict_size_or_ratio'] for face in prefix_faces)
        half = restrict_half(bern, m)
        half_power = {key:value*2**(m-key[4]) for key,value in power.items()}
        assert integer_from_bernstein(half, n, m) == half_power
        assert all(value >= 0 for value in half.values())
        half_faces = zero_faces(half, n, vertices)
        half_zero_faces = zero_faces(half, n, vertices, True)
        half_terminal = {key[:4]+(0,):value for key,value in half.items() if key[4] == m}
        half_upper_faces = zero_faces(half_terminal, n, vertices, True)
        assert all(face['excluded_by_strict_size_or_ratio'] for face in half_faces+half_zero_faces+half_upper_faces)
        rows.append({'simplex': i, 'vertex_indices': indices,
                     'parameter_degree': n, 'lambda_degree': m,
                     'basis_count': comb(n+4,4)*(m+1),
                     'positive_scale': [a,b],
                     'power_digest': digest([(list(k),v) for k,v in sorted(power.items())]),
                     'coefficient_digest': digest([(list(k),v) for k,v in sorted(bern.items())]),
                     'negative_counts_by_lambda_index': counts,
                     'negative_coefficients': negative,
                     'lambda_zero_faces': prefix_faces,
                     'prefix_nonnegative': True, 'lambda_zero_strict': True,
                     'half_positive_scale': [a*2**m,b],
                     'half_coefficient_digest': digest([(list(k),v) for k,v in sorted(half.items())]),
                     'half_positive_count': len(half),
                     'half_zero_count': comb(n+4,4)*(m+1)-len(half),
                     'half_interior_zero_faces': half_faces,
                     'half_lower_endpoint_zero_faces': half_zero_faces,
                     'half_upper_endpoint_zero_faces': half_upper_faces,
                     'half_upper_coefficient_digest': primitive_digest(half_terminal),
                     'half_strict': True})
    return {'version': VERSION, 'status': STATUS, 's': s, 'event': event,
            'triangle': 'low', 'ordering': 'both', 'phase': 0 if event == 'zero' else 2,
            'scope': 'hard1000/P10, soft contained in the selected lower support, eight positive integer categories,c/h>0',
            'soft_cells': cells(event), 'normalization': NORMALIZATION.copy(),
            'domain_digest': digest(domain), 'polynomial_digest': polynomial_digest(poly),
            'removed_positive_size_factors': removed,
            'lambda_interval': ['0','1'], 'prefix_lambda_indices': [0,1,2,3,4,5],
            'strict_lower_interval': '[0,1/2]', 'half_lambda_interval': ['0','1/2'],
            'charts': rows, 'total_basis_count': sum(row['basis_count'] for row in rows),
            'negative_count': sum(len(row['negative_coefficients']) for row in rows),
            'half_positive_count': sum(row['half_positive_count'] for row in rows),
            'half_zero_count': sum(row['half_zero_count'] for row in rows)}
