"""Archive the proposed quarter-gap Bernstein certificate, using exact arithmetic.

The verifier reconstructs the non-normalized Cramer system independently.
No repository module, solver, or third-party package is imported here.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import argparse
import json
import signal


ORIGIN = (0, 0, 0, 0)


def constant(value):
    return {ORIGIN: F(value)} if value else {}


def variable(index):
    return {tuple(int(i == index) for i in range(4)): F(1)}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, F(0)) + coefficient
    return {key: value for key, value in result.items() if value}


def scale(polynomial, value):
    return {key: coefficient * value for key, coefficient in polynomial.items()
            if coefficient * value}


def multiply(*polynomials):
    result = constant(1)
    for polynomial in polynomials:
        following = {}
        for exponent, coefficient in result.items():
            for other, value in polynomial.items():
                key = tuple(i + j for i, j in zip(exponent, other))
                following[key] = following.get(key, F(0)) + coefficient * value
        result = {key: value for key, value in following.items() if value}
    return result


def proposed_polynomials(sign, triangle, lower):
    radius = add(constant(3), variable(0))
    ratio = add(constant(1), variable(1))
    memory = add(ratio, constant(1))
    f = add(scale(variable(2), F(1, 2)), scale(variable(3), F(1, 3)))
    g = scale(variable(3), F(1, 3))
    if triangle:
        f, g = g, f
    population = add(multiply(ratio, f), g)
    first = add(scale(memory, 2), scale(population, -3))
    second = add(scale(ratio, 3),
                 scale(multiply(memory, add(f, multiply(ratio, g))), -1))
    determinant = add(scale(multiply(radius, radius, ratio, first, second), 3),
                      scale(multiply(memory, memory, memory), -2))
    difference = add(g, scale(f, -1))
    c1_numerator = scale(multiply(
        radius, ratio, difference,
        add(multiply(memory, population), scale(multiply(ratio, ratio), -1),
            ratio, constant(-1))), 6 * sign)
    c2_scaled_numerator = multiply(
        memory, difference,
        add(scale(multiply(ratio, first,
                           add(constant(1), scale(f, -1), scale(g, -1)),
                           radius, radius), 3), scale(memory, -2)))
    common_low = multiply(determinant,
                          add(constant(6 - 12 * lower), scale(f, -6)))
    common_high = multiply(determinant,
                           add(constant(6 - 12 * lower), scale(g, -6)))
    return (
        add(common_low, scale(c1_numerator, 3), scale(c2_scaled_numerator, -6)),
        add(common_high, scale(c1_numerator, 3),
            scale(multiply(ratio, c2_scaled_numerator), 6)),
        add(common_low, scale(c1_numerator, -6), scale(c2_scaled_numerator, -6)),
        add(common_high, scale(c1_numerator, -6),
            scale(multiply(ratio, c2_scaled_numerator), 6)),
    )


def bernstein_coefficients(polynomial):
    degrees = [max(key[0] for key in polynomial),
               max(key[1] for key in polynomial),
               max(key[2] + key[3] for key in polynomial)]
    result = []
    for n in range(degrees[0] + 1):
        for t in range(degrees[1] + 1):
            for u in range(degrees[2] + 1):
                for v in range(degrees[2] + 1 - u):
                    value = F(0)
                    for (pn, pt, pu, pv), coefficient in polynomial.items():
                        if pn == n and pt <= t and pu <= u and pv <= v:
                            value += coefficient * F(comb(t, pt), comb(degrees[1], pt)) * F(
                                comb(u, pu) * comb(v, pv),
                                comb(degrees[2], pu + pv) * comb(pu + pv, pu))
                    result.append([n, t, u, v, str(value)])
    return degrees, result


def make_certificate():
    directory = Path(__file__).resolve().parent
    blocks = []
    for sign, triangle in product((-1, 1), (0, 1)):
        for gap, polynomial in zip(("x", "z", "u", "w"),
                                   proposed_polynomials(sign, triangle, F(1, 4))):
            degrees, coefficients = bernstein_coefficients(polynomial)
            blocks.append({
                "sign": sign, "triangle": triangle, "gap": gap,
                "degrees": degrees,
                "power": [list(key) + [str(value)]
                          for key, value in sorted(polynomial.items())],
                "bernstein": coefficients,
            })
    return {
        "schema": "quarter-gap-bernstein-v1",
        "scope": "four Woodbury rational expressions on the closed rare/rare domain",
        "lower": "1/4",
        "variables": ["N=r-3", "t=l/r-1", "u", "v"],
        "domain": {"N": ">=0", "t": "[0,1]", "u": ">=0",
                   "v": ">=0", "u+v": "<=1", "sign": [-1, 1]},
        "normalization": "12*(D/r^3)*(gap-lower)",
        "basis": "N powers times interval Bernstein times simplex Bernstein",
        "reference_source_sha256": sha256(
            (directory / "source_gap_bernstein.py.txt").read_bytes()).hexdigest(),
        "blocks": blocks,
    }


def main():
    signal.alarm(550)
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("certificate.json"))
    args = parser.parse_args()
    certificate = make_certificate()
    args.output.write_text(json.dumps(certificate, indent=2, sort_keys=True) + "\n")
    values = [F(row[-1]) for block in certificate["blocks"] for row in block["bernstein"]]
    print(json.dumps({"status": "PASS" if min(values) >= 0 else "FAIL",
                      "blocks": len(certificate["blocks"]), "coefficients": len(values),
                      "minimum": str(min(values)),
                      "negative": sum(value < 0 for value in values)}, sort_keys=True))


if __name__ == "__main__":
    main()
