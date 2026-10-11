"""Exact inverse basis conversion by finite differences.

Independent of the forward factorial/homogenization code from round62.
If beta_j are simplicial Bernstein coefficients of degree n, the coefficient
of x^r is multinomial(n;r,n-|r|) times Delta^r beta_0.
The two interval axes contribute binomial(degree,r) times their differences.
"""
from math import comb, factorial


def inverse(coefficients, degree, contrast_degrees):
    result = dict(coefficients)
    for axis in range(6):
        groups = {}
        for key, value in result.items():
            groups.setdefault(key[:axis] + key[axis + 1:], {})[key[axis]] = value
        updated = {}
        for other, values in groups.items():
            limit = degree - sum(other[:3]) if axis < 4 else contrast_degrees[axis - 4]
            for power in range(limit + 1):
                value = sum((-1) ** (power - j) * comb(power, j) * coefficient
                            for j, coefficient in values.items() if j <= power)
                if value:
                    updated[other[:axis] + (power,) + other[axis:]] = value
        result = updated
    for key in result:
        factor = factorial(degree) // factorial(degree - sum(key[:4]))
        for power in key[:4]:
            factor //= factorial(power)
        for axis, bound in enumerate(contrast_degrees, 4):
            factor *= comb(bound, key[axis])
        result[key] *= factor
    return result


def verify(transformed, coefficients, degree, contrast_degrees, extra_scale):
    reconstructed = inverse(coefficients, degree, contrast_degrees)
    assert reconstructed == {key: value * extra_scale for key, value in transformed.items()}, \
        'Bernstein inverse does not reconstruct the complete affine polynomial'
    return len(reconstructed)
