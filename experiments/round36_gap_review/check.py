"""Independent Cramer reconstruction and Bernstein basis expansion.

Only the Python standard library is imported.  In particular this file does
not import or execute the proposed constructor, the root constructor, or any
other repository module.  Polynomial division uses the full, unscaled system.
"""

from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse
import json
import signal


ZERO = (0, 0, 0, 0)


def insist(condition, message):
    if not condition:
        raise ValueError(message)


def reject_floats(value):
    insist(not isinstance(value, float), "floating-point value in an exact certificate")
    if isinstance(value, dict):
        for item in value.values():
            reject_floats(item)
    elif isinstance(value, list):
        for item in value:
            reject_floats(item)


class Polynomial:
    def __init__(self, terms=0):
        if isinstance(terms, dict):
            self.terms = {key: F(value) for key, value in terms.items() if value}
        else:
            self.terms = {ZERO: F(terms)} if terms else {}

    @staticmethod
    def variable(index):
        return Polynomial({tuple(int(i == index) for i in range(4)): F(1)})

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            other = Polynomial(other)
        result = self.terms.copy()
        for key, value in other.terms.items():
            result[key] = result.get(key, F(0)) + value
        return Polynomial(result)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({key: -value for key, value in self.terms.items()})

    def __sub__(self, other):
        return self + -other if isinstance(other, Polynomial) else self + -F(other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            other = Polynomial(other)
        result = {}
        for key, value in self.terms.items():
            for other_key, other_value in other.terms.items():
                exponent = tuple(a + b for a, b in zip(key, other_key))
                result[exponent] = result.get(exponent, F(0)) + value * other_value
        return Polynomial(result)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        insist(type(exponent) is int and exponent >= 0, "nonnegative exponent required")
        result = Polynomial(1)
        for _ in range(exponent):
            result = result * self
        return result

    def divide_by_radius_cube(self):
        """Exact long division by (N+3)^3, separately for each other monomial."""
        grouped = {}
        for (n, t, u, v), coefficient in self.terms.items():
            grouped.setdefault((t, u, v), {})[n] = coefficient
        result = {}
        divisor = (F(27), F(27), F(9), F(1))
        for rest, dividend in grouped.items():
            remainder = dividend.copy()
            while remainder and max(remainder) >= 3:
                degree = max(remainder)
                leading = remainder[degree]
                result[(degree - 3,) + rest] = leading
                for power, coefficient in enumerate(divisor):
                    index = degree - 3 + power
                    remainder[index] = remainder.get(index, F(0)) - leading * coefficient
                    if not remainder[index]:
                        del remainder[index]
            insist(not remainder, "full Cramer numerator is not divisible by r^3")
        return Polynomial(result)


def full_cramer_polynomials(sign, triangle, lower=F(1, 4)):
    n, t, u, v = [Polynomial.variable(i) for i in range(4)]
    radius = n + 3
    low_size = radius * (t + 1)
    memory = low_size + radius
    f, g = u * F(1, 2) + v * F(1, 3), v * F(1, 3)
    if triangle:
        f, g = g, f
    total = low_size * f + radius * g
    # Non-normalized Woodbury equations, before Cramer's rule.
    m11 = 2 * memory - 3 * total
    m12 = 2 * memory * sign
    m21 = memory ** 2 * sign
    m22 = 3 * low_size * radius * (3 * low_size * radius
                                - memory * (radius * f + low_size * g))
    rhs1 = 2 * sign * (g - f)
    rhs2 = 3 * memory * low_size * radius * (g - f) * (1 - f - g)
    determinant = m11 * m22 - m12 * m21
    first_numerator = rhs1 * m22 - m12 * rhs2
    second_numerator = m11 * rhs2 - rhs1 * m21
    # Multiply each gap-minus-lower by 12*D, then divide exactly by r^3.
    common_f = determinant * (6 - 12 * lower - 6 * f)
    common_g = determinant * (6 - 12 * lower - 6 * g)
    full = (
        common_f + 3 * first_numerator - 6 * radius * second_numerator,
        common_g + 3 * first_numerator + 6 * low_size * second_numerator,
        common_f - 6 * first_numerator - 6 * radius * second_numerator,
        common_g - 6 * first_numerator + 6 * low_size * second_numerator,
    )
    return tuple(item.divide_by_radius_cube() for item in full)


def read_rational(value):
    insist(isinstance(value, str), "exact rationals must be strings")
    parsed = F(value)
    insist(str(parsed) == value, "noncanonical rational string")
    return parsed


def read_power(rows):
    result = {}
    insist(isinstance(rows, list), "power rows must be a list")
    for row in rows:
        insist(isinstance(row, list) and len(row) == 5, "power row has wrong shape")
        insist(all(type(value) is int and value >= 0 for value in row[:4]),
                "invalid power exponent")
        key = tuple(row[:4])
        insist(key not in result, "duplicate power exponent")
        coefficient = read_rational(row[-1])
        insist(coefficient != 0, "zero power term is not canonical")
        result[key] = coefficient
    insist(rows == [list(key) + [str(value)] for key, value in sorted(result.items())],
            "power terms are not sorted")
    return Polynomial(result)


def expand_bernstein(rows, degrees):
    insist(degrees == [2, 4, 3], "unexpected degree array")
    expected = {(n, t, u, v) for n in range(3) for t in range(5)
                for u in range(4) for v in range(4 - u)}
    seen = set()
    polynomial = Polynomial()
    minimum = None
    zero_count = 0
    for row in rows:
        insist(isinstance(row, list) and len(row) == 5, "Bernstein row has wrong shape")
        insist(all(type(value) is int for value in row[:4]), "invalid Bernstein index")
        key = tuple(row[:4])
        insist(key in expected and key not in seen, "invalid or repeated Bernstein index")
        seen.add(key)
        n, t, u, v = key
        value = read_rational(row[-1])
        insist(value >= 0, "negative Bernstein coefficient")
        zero_count += value == 0
        minimum = value if minimum is None else min(minimum, value)
        remaining = degrees[2] - u - v
        prefactor = value * comb(degrees[1], t) * F(
            factorial(degrees[2]), factorial(u) * factorial(v) * factorial(remaining))
        # Expand T^t(1-T)^(4-t) and u^u v^v(1-u-v)^remaining.
        terms = {}
        for interval_power in range(degrees[1] - t + 1):
            interval_coefficient = comb(degrees[1] - t, interval_power) * (-1) ** interval_power
            for pu in range(remaining + 1):
                for pv in range(remaining + 1 - pu):
                    simplex_coefficient = F(
                        factorial(remaining),
                        factorial(pu) * factorial(pv) * factorial(remaining - pu - pv))
                    simplex_coefficient *= (-1) ** (pu + pv)
                    exponent = (n, t + interval_power, u + pu, v + pv)
                    terms[exponent] = terms.get(exponent, F(0)) + (
                        prefactor * interval_coefficient * simplex_coefficient)
        polynomial += Polynomial(terms)
    insist(seen == expected, "incomplete Bernstein coefficient table")
    return polynomial, minimum, zero_count


def verify_document(document):
    reject_floats(document)
    insist(isinstance(document, dict), "certificate must be a dictionary")
    insist(document.get("schema") == "quarter-gap-bernstein-v1", "wrong schema")
    insist(document.get("scope") ==
            "four Woodbury rational expressions on the closed rare/rare domain", "wrong scope")
    insist(document.get("lower") == "1/4", "wrong lower bound")
    insist(document.get("variables") == ["N=r-3", "t=l/r-1", "u", "v"], "wrong variables")
    insist(document.get("domain") == {"N": ">=0", "t": "[0,1]", "u": ">=0",
                                      "v": ">=0", "u+v": "<=1", "sign": [-1, 1]},
            "wrong positivity domain")
    insist(document.get("normalization") == "12*(D/r^3)*(gap-lower)", "wrong scaling")
    insist(document.get("basis") ==
            "N powers times interval Bernstein times simplex Bernstein", "wrong basis")
    directory = Path(__file__).resolve().parent
    insist(document.get("reference_source_sha256") == sha256(
        (directory / "source_gap_bernstein.py.txt").read_bytes()).hexdigest(), "source hash mismatch")
    blocks = document.get("blocks")
    insist(isinstance(blocks, list) and len(blocks) == 16, "wrong number of blocks")
    expected = {(sign, triangle, gap) for sign, triangle, gap in
                product((-1, 1), (0, 1), ("x", "z", "u", "w"))}
    reconstructed = {(sign, triangle): full_cramer_polynomials(sign, triangle)
                     for sign, triangle in product((-1, 1), (0, 1))}
    seen = set()
    minima = []
    total = 0
    zeros = 0
    for block in blocks:
        key = (block.get("sign"), block.get("triangle"), block.get("gap"))
        insist(key in expected and key not in seen, "missing or duplicate sign/triangle/gap")
        seen.add(key)
        power = read_power(block.get("power"))
        wanted = reconstructed[key[:2]][("x", "z", "u", "w").index(key[2])]
        insist(power.terms == wanted.terms, "power numerator disagrees with full Cramer system")
        expanded, minimum, zero_count = expand_bernstein(block.get("bernstein"), block.get("degrees"))
        insist(expanded.terms == wanted.terms, "Bernstein expansion disagrees with Cramer numerator")
        total += len(block["bernstein"])
        zeros += zero_count
        minima.append(str(minimum))
    insist(seen == expected and total == 2400, "incomplete universal table")
    return {"status": "PASS", "blocks": len(seen), "coefficients": total,
            "zero_coefficients": zeros, "minimum": str(min(F(value) for value in minima)),
            "block_minima": minima, "power_identities": 16, "basis_identities": 16,
            "normalization": "full Cramer numerator divided exactly by (N+3)^3"}


def homogeneous_coefficients(polynomial):
    """Convert by homogenization, not the constructor's monomial formula."""
    homogeneous = {}
    for (n, t, u, v), coefficient in polynomial.terms.items():
        for extra_t in range(5 - t):
            interval = comb(4 - t, extra_t)
            remainder = 3 - u - v
            for extra_u in range(remainder + 1):
                for extra_v in range(remainder + 1 - extra_u):
                    simplex = F(factorial(remainder), factorial(extra_u) * factorial(extra_v)
                                * factorial(remainder - extra_u - extra_v))
                    key = (n, t + extra_t, u + extra_u, v + extra_v)
                    homogeneous[key] = homogeneous.get(key, F(0)) + coefficient * interval * simplex
    result = {}
    for n in range(3):
        for t in range(5):
            for u in range(4):
                for v in range(4 - u):
                    normalization = comb(4, t) * F(factorial(3),
                        factorial(u) * factorial(v) * factorial(3 - u - v))
                    key = (n, t, u, v)
                    result[key] = homogeneous.get(key, F(0)) / normalization
    return result


def verify_failed_third():
    directory = Path(__file__).resolve().parent
    archived = json.loads((directory / "source_failed_third.json").read_text())
    expected_keys = {(s, triangle, gap) for s, triangle, gap in
                     product((-1, 1), (0, 1), ("x", "z", "u", "w"))}
    by_key = {}
    for row in archived["results"]:
        key = (row["sign"], row["triangle"], row["gap"])
        insist(key in expected_keys and key not in by_key, "invalid failed-third archive")
        by_key[key] = row
    insist(set(by_key) == expected_keys, "incomplete failed-third archive")
    negative = []
    for sign, triangle in product((-1, 1), (0, 1)):
        for gap, polynomial in zip(("x", "z", "u", "w"),
                                   full_cramer_polynomials(sign, triangle, F(1, 3))):
            coefficients = homogeneous_coefficients(polynomial)
            bad = [[list(key), str(value)] for key, value in sorted(coefficients.items()) if value < 0]
            original = by_key[(sign, triangle, gap)]
            insist(original["coefficients"] == len(coefficients) == 150,
                    "wrong failed-third coefficient count")
            insist(original["negative"] == bad, "failed-third negative coefficients disagree")
            for index, value in bad:
                negative.append({"sign": sign, "triangle": triangle, "gap": gap,
                                 "index": index, "coefficient": value})
    insist(len(negative) == 12, "wrong number of failed-third coefficients")
    return {"status": "CERTIFICATE_FAILURE_CONFIRMED", "coefficients": 2400,
            "negative_coefficients": negative,
            "scope": "negative Bernstein coefficients do not refute a one-third gap bound"}


def mutate(document, label):
    copy = deepcopy(document)
    first = copy["blocks"][0]
    if label == "lower": copy["lower"] = "1/3"
    elif label == "scaling": copy["normalization"] = "12*D*(gap-lower)"
    elif label == "source_hash": copy["reference_source_sha256"] = "0" * 64
    elif label == "domain_radius": copy["variables"][0] = "N=r-2"
    elif label == "domain_triangle": copy["domain"]["u+v"] = "<=2"
    elif label == "missing_block": copy["blocks"].pop()
    elif label == "duplicate_block": copy["blocks"][-1] = deepcopy(first)
    elif label == "sign": first["sign"] = 0
    elif label == "triangle": first["triangle"] = 2
    elif label == "gap_swap": first["gap"] = "z"
    elif label == "degree": first["degrees"][1] += 1
    elif label == "power_coefficient": first["power"][0][-1] = str(F(first["power"][0][-1]) + 1)
    elif label == "power_exponent": first["power"][0][0] += 1
    elif label == "power_float": first["power"][0][-1] = 0.25
    elif label == "power_duplicate": first["power"].append(deepcopy(first["power"][0]))
    elif label == "bernstein_coefficient": first["bernstein"][0][-1] = str(F(first["bernstein"][0][-1]) + 1)
    elif label == "bernstein_negative": first["bernstein"][0][-1] = "-1"
    elif label == "bernstein_missing": first["bernstein"].pop()
    elif label == "bernstein_duplicate": first["bernstein"][-1] = deepcopy(first["bernstein"][0])
    elif label == "bernstein_index": first["bernstein"][0][2] = 4
    elif label == "metadata_float": first["sign"] = -1.0
    else: raise ValueError("unknown mutation")
    return copy


MUTATIONS = ("lower", "scaling", "source_hash", "domain_radius", "domain_triangle",
             "missing_block", "duplicate_block", "sign", "triangle", "gap_swap",
             "degree", "power_coefficient", "power_exponent", "power_float",
             "power_duplicate", "bernstein_coefficient", "bernstein_negative",
             "bernstein_missing", "bernstein_duplicate", "bernstein_index", "metadata_float")


def main():
    signal.alarm(550)
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path,
                        default=Path(__file__).with_name("certificate.json"))
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("verification.json"))
    args = parser.parse_args()
    document = json.loads(args.certificate.read_text())
    report = verify_document(document)
    report["failed_third"] = verify_failed_third()
    outcomes = []
    for label in MUTATIONS:
        try:
            verify_document(mutate(document, label))
        except (ValueError, TypeError, KeyError) as error:
            outcomes.append({"mutation": label, "status": "REJECTED", "reason": str(error)})
        else:
            raise ValueError("undetected mutation: " + label)
    report["mutations"] = outcomes
    report["mutations_rejected"] = len(outcomes)
    report["certificate_sha256"] = sha256(args.certificate.read_bytes()).hexdigest()
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: report[key] for key in
                      ("status", "blocks", "coefficients", "minimum", "zero_coefficients",
                       "mutations_rejected", "power_identities", "basis_identities")}, sort_keys=True))


if __name__ == "__main__":
    main()
