"""Exact one-use TV certificate for the uniform four-atom switched path."""

from fractions import Fraction
from itertools import product, zip_longest
import json


# Polynomials in t, with integer coefficients in ascending degree.
def normalized(coefficients):
    terms = list(coefficients)
    while terms and terms[-1] == 0:
        terms.pop()
    return tuple(terms)


def add(*polynomials):
    return normalized(sum(column) for column in zip_longest(*polynomials, fillvalue=0))


def multiply(*polynomials):
    result = (1,)
    for polynomial in polynomials:
        if not result or not polynomial:
            return ()
        coefficients = [0] * (len(result) + len(polynomial) - 1)
        for i, a in enumerate(result):
            for j, b in enumerate(polynomial):
                coefficients[i + j] += a * b
        result = normalized(coefficients)
    return result


def derivative(polynomial):
    return normalized(i * a for i, a in enumerate(polynomial) if i)


def evaluate(polynomial, t):
    value = 0
    for coefficient in reversed(polynomial):
        value = t * value + coefficient
    return value


ONE_MINUS_T = (1, -1)
THREE_T2_MINUS_ONE = (-1, 0, 3)
GAIN_NUMERATOR = multiply(ONE_MINUS_T, ONE_MINUS_T, THREE_T2_MINUS_ONE)
GAIN_DENOMINATOR = (6, 0, 6)
STATIONARY = (-1, -4, 6, 0, 3)
ATOMS = ((0, 0, 0), (1, 1, 0), (2, 2, 1), (2, 3, 2))


def isolate_maximum():
    # The analytic one-mode bound adds gain(t) to 2/3 on 3*t^2 >= 1.
    # The numerator of its derivative certifies the maximum on that interval.
    numerator = add(multiply(derivative(GAIN_NUMERATOR), GAIN_DENOMINATOR),
                    multiply((-1,), GAIN_NUMERATOR, derivative(GAIN_DENOMINATOR)))
    assert numerator == multiply((-12,), ONE_MINUS_T, STATIONARY)
    # P' = -4 + 12t + 12t^3 > 0 throughout [1/2,1].
    assert derivative(STATIONARY) == (-4, 12, 0, 12)
    assert -4 + 12 * Fraction(1, 2) > 0
    low, high = Fraction(7, 10), Fraction(3, 4)
    assert 1 < 3 * low**2 and high < 1
    assert evaluate(STATIONARY, low) < 0 < evaluate(STATIONARY, high)
    for _ in range(80):
        middle = (low + high) / 2
        if evaluate(STATIONARY, middle) <= 0:
            low = middle
        else:
            high = middle
    assert evaluate(STATIONARY, low) <= 0 < evaluate(STATIONARY, high)
    return low, high


def protocol_law():
    # Every atom contains one isolated register. Its row has denominator
    # d=3(1+t^2), and both active rows have denominator 1.
    isolated_denominator = (3, 0, 3)

    def rows(primary):
        fixed, active, isolated = [[(), (), ()] for _ in range(3)]
        fixed[primary] = (1,)
        active[primary], active[2] = (0, 1), ONE_MINUS_T
        isolated[primary], isolated[2] = (4,), THREE_T2_MINUS_ONE
        assert add(*fixed) == add(*active) == (1,)
        assert add(*isolated) == isolated_denominator
        return fixed, active, isolated

    left_fixed, left_active, left_isolated = rows(0)
    right_fixed, right_active, right_isolated = rows(1)
    kernels = ((left_fixed, left_active, right_isolated),
               (left_fixed, left_active, right_fixed, right_active),
               (left_isolated, right_fixed, right_active))
    denominator = multiply((len(ATOMS),), isolated_denominator)
    law = {}
    for output in product(range(3), repeat=3):
        masses = []
        for atom in ATOMS:
            factors = [kernel[state][label] for kernel, state, label
                       in zip(kernels, atom, output)]
            masses.append(multiply(*factors))
        law[output] = add(*masses)
    assert add(*law.values()) == denominator
    assert multiply((3,), law[0, 0, 0]) == multiply((3,), law[1, 1, 1]) == denominator
    assert multiply(law[2, 2, 2], GAIN_DENOMINATOR) == multiply(denominator, GAIN_NUMERATOR)
    off_diagonal = add(*(mass for (a, b, c), mass in law.items() if not a == b == c))
    assert add(law[2, 2, 2], off_diagonal) == law[0, 0, 0]
    return law, denominator


def deterministic_baseline():
    """Enumerate the 3, 4 and 3 local register entries at A, B and C."""
    best = 12
    minimizers = 0
    for choices in product(range(3), repeat=10):
        a, b, c = choices[:3], choices[3:7], choices[7:]
        counts = [0, 0, 0]
        for i, j, k in ATOMS:
            if a[i] == b[j] == c[k]:
                counts[a[i]] += 1
        # The source masses are quarters and the target masses are thirds.
        error_twelfths = 12 - sum(min(4, 3 * n) for n in counts)
        if error_twelfths < best:
            best, minimizers = error_twelfths, 0
        if error_twelfths == best:
            minimizers += 1
    assert (best, minimizers) == (4, 6)
    return {"protocols": 3**10, "minimizers": minimizers,
            "minimum_total_variation": str(Fraction(best, 12))}


def decimal_interval(low, high, digits=17):
    """Round both rational endpoints outwards. All returned values are in [0,1)."""
    assert 0 <= low <= high < 1
    scale = 10**digits
    left = (low * scale).__floor__()
    right = (high * scale).__ceil__()
    return [f"0.{left:0{digits}d}", f"0.{right:0{digits}d}"]


def verify():
    low, high = isolate_maximum()
    law, denominator = protocol_law()
    # Rational cross-check directly against the target, using all 27 outcomes.
    t = Fraction(2, 3)
    probabilities = {output: evaluate(mass, t) / evaluate(denominator, t)
                     for output, mass in law.items()}
    assert min(probabilities.values()) >= 0 and sum(probabilities.values()) == 1
    tv_rational = sum(abs(mass - (Fraction(1, 3) if a == b == c else 0))
                      for (a, b, c), mass in probabilities.items()) / 2
    assert tv_rational == Fraction(77, 234)

    # Bound each positive factor of the exact gain over the isolating interval.
    gain_low = (1-high)**2 * (3*low**2-1) / (6*(1+high**2))
    gain_high = (1-low)**2 * (3*high**2-1) / (6*(1+low**2))
    assert 0 < gain_low <= gain_high < Fraction(1, 3)
    assert gain_high - gain_low < Fraction(1, 10**23)
    p_low, p_high = 4 / (3*(1+high**2)), 4 / (3*(1+low**2))
    assert 0 < p_low <= p_high < 1
    tv_low, tv_high = Fraction(1, 3) - gain_high, Fraction(1, 3) - gain_low
    return {
        "status": "PASS",
        "deterministic_baseline": deterministic_baseline(),
        "stationary_polynomial_coefficients_ascending": STATIONARY,
        "root_interval": decimal_interval(low, high),
        "isolated_primary_probability_interval": decimal_interval(p_low, p_high),
        "gain_over_deterministic_interval": decimal_interval(gain_low, gain_high),
        "optimal_total_variation_interval": decimal_interval(tv_low, tv_high),
        "diagonal_probabilities": ["1/3", "1/3", "(1-t)^2*(3*t^2-1)/(6*(1+t^2))"],
        "joint_law": {
            "denominator_coefficients_ascending": denominator,
            "nonzero_numerators_coefficients_ascending":
                {"".join(map(str, output)): mass for output, mass in law.items() if mass},
        },
        "rational_check": {"t": "2/3", "total_variation": str(tv_rational)},
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so every certificate check is enabled.")
    print(json.dumps(verify(), indent=2, sort_keys=True))
