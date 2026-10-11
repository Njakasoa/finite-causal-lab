"""Strong singleton-low tangent substitution for a hard1000 support.

Hard other-state sums are y+X,y+z,y,y+z, of range X when 0<z<X.
Soft singleton-low lines have a fixed A marker count n=0 or n=2.
Hence u>=1/2-cX/(3l), and X<=1/2 gives u/X>=(p+q)/(3q).
This module produces polynomials, not an energetic exclusion by itself.
"""
from experiments.round62_pure_cube.universal_polynomial import Poly, variable, moments


def polynomial(index, sign, label='Ga'):
    docs = moments(index, sign)
    b = variable(5)
    from fractions import Fraction as F
    choices = {'Ga': docs['Ga'], 'Ga_half_bGb': docs['Ga'] - F(1, 2) * b * docs['Gb'],
               'Ga_half_Gb': docs['Ga'] - F(1, 2) * docs['Gb'],
               'Ga_plus_half_Gb': docs['Ga'] + F(1, 2) * docs['Gb'],
               'G': docs['G']}
    source = choices[label]
    p, q, t = variable(2), variable(3), variable(5)
    numerator = p + q + (2 * q - p) * t
    degree = max(key[5] for key in source.terms)
    result = Poly(0)
    for key, value in source.terms.items():
        base = Poly({key[:5] + (0,): value})
        result += base * numerator ** key[5] * (3 * q) ** (degree - key[5])
    return result
