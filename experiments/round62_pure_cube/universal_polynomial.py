"""Independent symbolic moment formulas for the four pure-cube cards.

Variables: alpha, rho, p=1/l, q=1/r, a=z/X, b=u/X.
The construction uses category moments, not the historical matrix code.
No sign or universal exclusion is asserted by this module alone.
"""
from fractions import Fraction as F

N = 6
ZERO = (0,) * N


class Poly:
    def __init__(self, value=0):
        self.terms = ({k: F(v) for k, v in value.items() if v}
                      if isinstance(value, dict) else ({ZERO: F(value)} if value else {}))

    @staticmethod
    def cast(value):
        return value if isinstance(value, Poly) else Poly(value)

    def __add__(self, other):
        out = dict(self.terms)
        for k, v in self.cast(other).terms.items():
            out[k] = out.get(k, F(0)) + v
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        out = {}
        for k, v in self.terms.items():
            for j, w in self.cast(other).terms.items():
                key = tuple(a + b for a, b in zip(k, j))
                out[key] = out.get(key, F(0)) + v * w
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Poly(1)
        for _ in range(n):
            out *= self
        return out

    def derivative(self, axis):
        out = {}
        for k, v in self.terms.items():
            if k[axis]:
                j = list(k)
                j[axis] -= 1
                out[tuple(j)] = v * k[axis]
        return Poly(out)

    def evaluate(self, point):
        return sum((v * product(x ** n for x, n in zip(point, k))
                    for k, v in self.terms.items()), F(0))

    def substitute(self, replacements):
        powers = [[Poly(1)] for _ in replacements]
        for i, replacement in enumerate(replacements):
            for _ in range(max((k[i] for k in self.terms), default=0)):
                powers[i].append(powers[i][-1] * replacement)
        out = Poly(0)
        for k, v in self.terms.items():
            term = Poly(v)
            for i, n in enumerate(k):
                term *= powers[i][n]
            out += term
        return out


def product(values):
    out = 1
    for value in values:
        out *= value
    return out


def variable(axis):
    key = list(ZERO)
    key[axis] = 1
    return Poly({tuple(key): 1})


def moments(index, sign):
    assert index in (78, 79, 218, 219) and sign in (-1, 1)
    alpha, rho, p, q, a, b = [variable(i) for i in range(N)]
    alpha_s, rho_s = alpha - sign * p, rho + sign * q
    hard_low = index < 100
    y = (0 if hard_low else 2) - a * b
    q00 = 2 - 2 * rho - 2 * alpha_s
    nu = 4 * alpha - q00
    hard = (q00 * (y + 1) ** 2 + 2 * rho * (y + a) ** 2
            + 2 * alpha_s * (y + b) ** 2)
    if hard_low:
        hard += nu + rho_s
    else:
        hard += 5 * nu + 5 * rho_s - 6

    shift = 4 if hard_low else 2
    if index in (78, 218):
        soft = ((shift - 4 * rho) * (y + 1) ** 2
                + (2 - 2 * alpha - 2 * rho_s) * (y + a) ** 2
                + (-shift + 2 * alpha + 4 * rho + 2 * rho_s) * (y + a + 1) ** 2)
    else:
        soft = ((shift + 2 - 2 * alpha - 4 * rho - 2 * rho_s) * (y + 1) ** 2
                + (-2 + 2 * alpha + 2 * rho_s) * (y + 2) ** 2
                + (2 - shift + 4 * rho) * (y + a + 1) ** 2)
    line_base = 2 * (y + a) if hard_low else 2 * y
    soft += (1 - alpha_s) * line_base ** 2 + alpha_s * (line_base + b) ** 2

    diagonal = (2 * q * alpha + 2 * p * (1 - rho) * y ** 2
                + 2 * p * rho * (y + a) ** 2 + q * alpha_s * b ** 2 + p * rho_s)
    u = q * alpha + p * y + p * rho * a - q * alpha_s * b - p * rho_s
    v = -2 * alpha + 2 * y + 2 * rho * a - alpha_s * b + rho_s
    A = (27 * (p + q) * diagonal - 3 * (p + q) * (2 * q - p) * hard
         - 3 * (p + q) * (2 * p - q) * soft - 18 * u ** 2 - 2 * (p + q) ** 2 * v ** 2)
    B = (6 * q * alpha * (1 - alpha) + 2 * sign * p * q * alpha
         - 2 * sign * p * q * y
         + (6 * p * rho * (1 - rho) - 2 * sign * p * q * rho) * a
         + q * alpha_s * (3 * (1 - alpha) + sign * p) * b
         + p * rho_s * (3 * (1 - rho) - sign * q))
    Ga = 2 * B.derivative(4) * A - B * A.derivative(4)
    Gb = 2 * B.derivative(5) * A - B * A.derivative(5)
    G = Ga - b * Gb
    return {"A": A, "B": B, "Ga": Ga, "Gb": Gb, "G": G}
