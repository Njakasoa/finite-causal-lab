"""Direct binomial coefficient formula evaluated by exact Pascal additions.

This does not call the constructor's axis_transform or Bernstein converter.
The recurrence evaluates sum_{j<=i} binom(i,j) v_j by forward differences.
Copied explicitly from the frozen P01L49 independent converter.
"""
from math import comb, factorial, lcm


def pascal_axis(poly, axis, parameter_degree, interval_degree):
    groups = {}
    for key, value in poly.items():
        groups.setdefault(key[:axis] + key[axis + 1:], {})[key[axis]] = value
    out = {}
    for other, values in groups.items():
        limit = interval_degree if axis == 4 else parameter_degree - sum(other[:3])
        work = [values.get(i, 0) for i in range(limit + 1)]
        for i in range(limit + 1):
            if work[0]:
                out[other[:axis] + (i,) + other[axis:]] = work[0]
            for j in range(limit - i):
                work[j] += work[j + 1]
    return out


def direct_coefficients(power, parameter_degree, interval_degree):
    interval_scale = lcm(*(comb(interval_degree, j) for j in range(interval_degree + 1)))
    weighted = {}
    for key, value in power.items():
        factor = factorial(parameter_degree - sum(key[:4]))
        for exponent in key[:4]:
            factor *= factorial(exponent)
        factor *= interval_scale // comb(interval_degree, key[4])
        weighted[key] = value * factor
    result = pascal_axis(weighted, 4, parameter_degree, interval_degree)
    for axis in range(4):
        result = pascal_axis(result, axis, parameter_degree, interval_degree)
    return result, factorial(parameter_degree) * interval_scale
