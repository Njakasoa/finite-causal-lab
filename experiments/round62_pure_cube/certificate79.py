"""Uniform Bernstein certificate for card79, s=+1.

The coefficient order is (ratio_parameter, size_parameter, z/X, u/X).
No profile grid, numeric root or historical experiment is imported.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

from .universal_polynomial import Poly, moments, variable

FAMILIES = ('d2_a2', 'd3_a2', 'd3_a3')


def family_polynomial(name):
    assert name in FAMILIES
    t, size, _, _, a, b = [variable(i) for i in range(6)]
    if name == 'd2_a2':
        q = size * F(1, 4)
        p = (4 + t) * q * F(1, 8)
        alpha, rho = 2 * p, 1 - 2 * q
        mapping = 'q=size/4; p=(4+t)q/8; alpha=2p; rho=1-2q'
    else:
        q = size * F(1, 6)
        p = q if name == 'd3_a2' else q * F(2, 3)
        alpha, rho = 2 * q, 1 - 3 * q
        mapping = ('q=size/6; p=q; alpha=2q; rho=1-3q' if name == 'd3_a2'
                   else 'q=size/6; p=2q/3; alpha=2q; rho=1-3q')
    polynomial = moments(79, 1)['Ga'].substitute([alpha, rho, p, q, a, b])
    assert min(k[1] for k in polynomial.terms) == 4
    assert all(k[2] == k[3] == 0 for k in polynomial.terms)
    quotient = {(k[0], k[1] - 4, k[4], k[5]): value
                for k, value in polynomial.terms.items()}
    degrees = tuple(max(k[i] for k in quotient) for i in range(4))
    return quotient, degrees, mapping


def power_to_bernstein(polynomial, degrees):
    out = dict(polynomial)
    for axis, degree in enumerate(degrees):
        groups = {}
        for key, value in out.items():
            groups.setdefault(key[:axis] + key[axis + 1:], {})[key[axis]] = value
        out = {}
        for other, values in groups.items():
            for i in range(degree + 1):
                value = sum((v * F(comb(i, j), comb(degree, j))
                             for j, v in values.items() if j <= i), F(0))
                if value:
                    out[other[:axis] + (i,) + other[axis:]] = value
    return {key: out.get(key, F(0)) for key in product(*(range(n + 1) for n in degrees))}


def certificate(name):
    polynomial, degrees, mapping = family_polynomial(name)
    coefficients = power_to_bernstein(polynomial, degrees)
    assert all(value >= 0 for value in coefficients.values())
    # For every profile Bernstein index, the a=0,b=0 coefficient is positive.
    # Its contrast basis (1-a)*(1-b)^3 is strictly positive on (0,1)^2.
    selected = [value for key, value in coefficients.items() if key[2:] == (0, 0)]
    assert len(selected) == (degrees[0] + 1) * (degrees[1] + 1)
    assert min(selected) > 0
    return {'family': name, 'mapping': mapping, 'degrees': list(degrees),
            'divided_factor': 'size^4 > 0', 'power_terms': len(polynomial),
            'coefficients': [{'index': list(key), 'value': str(value)}
                             for key, value in coefficients.items()],
            'positive': sum(value > 0 for value in coefficients.values()),
            'zero': sum(value == 0 for value in coefficients.values()),
            'minimum_positive': str(min(value for value in coefficients.values() if value > 0)),
            'selected_minimum': str(min(selected)),
            'strict_lower_bound': 'selected_minimum*(1-a)*(1-b)^3'}
