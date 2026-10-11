"""Independent exact verification of the rare/rare corner certificate.

No repository module is imported.  Projection numerators are reconstructed
from a non-normalized two-by-two Cramer system, then inserted into EY.
The regional positivity conversion uses homogenization and is checked by
expanding the resulting Bernstein polynomials back into ordinary powers.
"""

from copy import deepcopy
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse
import json
import signal


ZERO = (0, 0, 0, 0)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def no_float(value):
    require(not isinstance(value, float), "floating-point certificate value")
    if isinstance(value, dict):
        for item in value.values():
            no_float(item)
    elif isinstance(value, (list, tuple)):
        for item in value:
            no_float(item)


class Poly:
    def __init__(self, value=0):
        if isinstance(value, dict):
            self.data = {key: F(coefficient) for key, coefficient in value.items() if coefficient}
        else:
            self.data = {ZERO: F(value)} if value else {}

    @staticmethod
    def variable(index):
        return Poly({tuple(int(i == index) for i in range(4)): F(1)})

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        data = self.data.copy()
        for key, coefficient in other.data.items():
            data[key] = data.get(key, F(0)) + coefficient
        return Poly(data)

    __radd__ = __add__

    def __neg__(self):
        return Poly({key: -value for key, value in self.data.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, Poly) else -F(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        data = {}
        for left, coefficient in self.data.items():
            for right, other_coefficient in other.data.items():
                key = tuple(a + b for a, b in zip(left, right))
                data[key] = data.get(key, F(0)) + coefficient * other_coefficient
        return Poly(data)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        require(type(exponent) is int and exponent >= 0, "invalid polynomial exponent")
        result = Poly(1)
        for _ in range(exponent):
            result = result * self
        return result

    def divide_monomial(self, exponents, coefficient=1):
        result = {}
        for key, value in self.data.items():
            new = tuple(a - b for a, b in zip(key, exponents))
            require(min(new) >= 0, "monomial does not divide the polynomial")
            result[new] = value / coefficient
        return Poly(result)


def read_power(rows):
    require(isinstance(rows, list), "power table must be a list")
    data = {}
    for row in rows:
        require(isinstance(row, list) and len(row) == 2, "invalid power row")
        key, value = row
        require(isinstance(key, list) and len(key) == 4
                and all(type(x) is int and x >= 0 for x in key), "invalid power exponent")
        require(isinstance(value, str), "rational coefficient must be a string")
        coefficient = F(value)
        require(str(coefficient) == value and coefficient != 0, "noncanonical coefficient")
        require(tuple(key) not in data, "duplicate power exponent")
        data[tuple(key)] = coefficient
    require(rows == [[list(key), str(value)] for key, value in sorted(data.items())],
            "unsorted power table")
    return Poly(data)


@lru_cache(maxsize=1)
def reference_polynomials():
    """Form the full EY numerator using only Cramer and population definitions."""
    l, r, u, v = [Poly.variable(i) for i in range(4)]
    memory, lr = l + r, l * r
    common = 6 * lr
    results = {}
    for triangle in (0, 1):
        # Barycentric interpolation of the three shifted-domain vertices.
        first_f, first_g = 10 * r, 8 * l
        third_f = third_g = 2 * lr
        if triangle == 0:
            second_f, second_g = l * (3 * r - 4), first_g
        else:
            second_f, second_g = first_f, r * (3 * l - 5)
        fn = (1 - u - v) * first_f + u * second_f + v * third_f
        gn = (1 - u - v) * first_g + u * second_g + v * third_g
        total = l * fn + r * gn
        # Original Woodbury equations with enough denominator clearing to
        # make every coefficient polynomial.  s=+1 throughout this chart.
        m11 = 2 * memory * common - 3 * total
        m12 = 2 * memory * common
        m21 = memory ** 2 * common ** 2
        m22 = 3 * lr * (3 * lr * common - memory * (r * fn + l * gn)) * common
        rhs1 = 2 * (gn - fn)
        rhs2 = 3 * memory * lr * (gn - fn) * (common - fn - gn)
        determinant = m11 * m22 - m12 * m21
        c1_numerator = rhs1 * m22 - m12 * rhs2
        c2_numerator = m11 * rhs2 - rhs1 * m21
        # Gap numerator with denominator 4*determinant.  The intermediate
        # common denominator 4*H*determinant has a known exact H=6lr factor.
        first = 2 * (common - fn) * determinant
        second = 2 * (common - gn) * determinant
        gaps = (
            first + common * c1_numerator - 2 * r * common * c2_numerator,
            second + common * c1_numerator + 2 * l * common * c2_numerator,
            first - 2 * common * c1_numerator - 2 * r * common * c2_numerator,
            second - 2 * common * c1_numerator + 2 * l * common * c2_numerator,
        )
        x, z, singleton_low, singleton_high = (
            item.divide_monomial((1, 1, 0, 0), 6) for item in gaps)
        gap_denominator = 4 * determinant
        # Common denominator 3lrH for alpha,rho,alpha_S,rho_S.
        population_denominator = 3 * lr * common
        alpha = r * (3 * l * fn + common)
        rho = l * (3 * r * gn - common)
        alpha_s = r * (3 * l * fn - 2 * common)
        rho_s = l * (3 * r * gn + 2 * common)
        upper_one = (4 * alpha, 2 * population_denominator - 2 * rho - 2 * alpha_s)
        lower_one = (Poly(), 4 * alpha + rho_s - population_denominator)
        upper_two = (4 * rho, 2 * population_denominator - 2 * alpha - 2 * rho_s)
        lower_two = (Poly(), 4 * rho + alpha_s - population_denominator)
        omega = 9 * lr - memory ** 2
        c, h = 2 * l - r, 2 * r - l
        y_term = -alpha * x + rho * z + alpha_s * singleton_low - rho_s * singleton_high
        for side, first_bounds, second_bounds in (
            ("min", upper_one, lower_two), ("max", lower_one, upper_two)):
            for i, j in product((0, 1), repeat=2):
                # Exactly 2*(3lrH)*(4det)*EY, with the desired sign.
                numerator = (2 * omega * y_term
                    - 3 * memory * c * x * (first_bounds[i] - 2 * alpha)
                    + 3 * memory * h * z * (second_bounds[j] - 2 * rho)
                    + 6 * memory * population_denominator * gap_denominator)
                results[(triangle, side, i, j)] = -numerator if side == "min" else numerator
    return results


def verify_generic(rows):
    no_float(rows)
    require(isinstance(rows, list) and len(rows) == 16, "wrong generic block count")
    expected = reference_polynomials()
    seen = set()
    result = {}
    for row in rows:
        key = (row.get("triangle"), row.get("side"), row.get("i"), row.get("j"))
        require(key in expected and key not in seen, "invalid or repeated generic block")
        require(type(key[0]) is int and type(key[2]) is int and type(key[3]) is int,
                "noninteger block index")
        seen.add(key)
        factor = row.get("monomial_factor")
        require(isinstance(factor, list) and len(factor) == 4
                and all(type(x) is int and x >= 0 for x in factor), "invalid monomial factor")
        require(factor[2:] == [0, 0], "triangle-coordinate factor is forbidden")
        polynomial = read_power(row.get("power"))
        restored = polynomial * Poly({tuple(factor): F(1)})
        require(restored.data == expected[key].data,
                "generic polynomial disagrees with independent Cramer/EY reconstruction")
        actual_factor = [min(exponent[i] for exponent in expected[key].data) for i in range(4)]
        require(factor == actual_factor, "noncanonical common monomial factor")
        result[key] = polynomial
    require(seen == set(expected), "missing generic block")
    return result


def regional_substitution(polynomial, region):
    n, t = Poly.variable(0), Poly.variable(1)
    if region == "center":
        l, r = 5 + 2 * n + t, 4 + n + 2 * t
    elif region == "right":
        l, r = 5 + 2 * n + 3 * t, 4 + n
    elif region == "left":
        l, r = 5 + n, 4 + 2 * n + 6 * t
    else:
        raise ValueError("unknown size region")
    powers_l = [Poly(1)]
    powers_r = [Poly(1)]
    for _ in range(max(key[0] for key in polynomial.data)):
        powers_l.append(powers_l[-1] * l)
    for _ in range(max(key[1] for key in polynomial.data)):
        powers_r.append(powers_r[-1] * r)
    products = {}
    data = {}
    for (pl, pr, u, v), coefficient in polynomial.data.items():
        if (pl, pr) not in products:
            products[(pl, pr)] = powers_l[pl] * powers_r[pr]
        for (n_power, t_power, _, _), value in products[(pl, pr)].data.items():
            key = (n_power, t_power, u, v)
            data[key] = data.get(key, F(0)) + coefficient * value
    return Poly(data)


@lru_cache(maxsize=None)
def simplex_lift(u, v, degree):
    remainder = degree - u - v
    return tuple((u + a, v + b,
                  F(factorial(remainder), factorial(a) * factorial(b)
                    * factorial(remainder - a - b)))
                 for a in range(remainder + 1) for b in range(remainder + 1 - a))


def homogeneous_conversion(polynomial, region):
    degrees = (max(key[0] for key in polynomial.data),
               max(key[1] for key in polynomial.data),
               max(key[2] + key[3] for key in polynomial.data))
    dn, dt, duv = degrees
    homogeneous = {}
    for (n, t, u, v), coefficient in polynomial.data.items():
        interval = ((t, 1),) if region == "center" else tuple(
            (t + extra, comb(dt - t, extra)) for extra in range(dt - t + 1))
        for new_t, interval_value in interval:
            for new_u, new_v, simplex_value in simplex_lift(u, v, duv):
                key = (n, new_t, new_u, new_v)
                homogeneous[key] = homogeneous.get(key, F(0)) + (
                    coefficient * interval_value * simplex_value)
    coefficients = {}
    for n, t, u in product(range(dn + 1), range(dt + 1), range(duv + 1)):
        for v in range(duv + 1 - u):
            normalization = F(factorial(duv),
                              factorial(u) * factorial(v) * factorial(duv - u - v))
            if region != "center":
                normalization *= comb(dt, t)
            key = (n, t, u, v)
            coefficients[key] = homogeneous.get(key, F(0)) / normalization
    return degrees, coefficients


@lru_cache(maxsize=None)
def simplex_basis(u, v, degree):
    remainder = degree - u - v
    prefactor = F(factorial(degree), factorial(u) * factorial(v) * factorial(remainder))
    return tuple((u + a, v + b,
                  prefactor * F(factorial(remainder), factorial(a) * factorial(b)
                    * factorial(remainder - a - b)) * (-1) ** (a + b))
                 for a in range(remainder + 1) for b in range(remainder + 1 - a))


@lru_cache(maxsize=None)
def interval_basis(t, degree, power_only):
    if power_only:
        return ((t, 1),)
    return tuple((t + extra, comb(degree, t) * comb(degree - t, extra) * (-1) ** extra)
                 for extra in range(degree - t + 1))


def expand_basis(coefficients, degrees, region):
    data = {}
    _, dt, duv = degrees
    for (n, t, u, v), coefficient in coefficients.items():
        if not coefficient:
            continue
        for new_t, interval_value in interval_basis(t, dt, region == "center"):
            for new_u, new_v, simplex_value in simplex_basis(u, v, duv):
                key = (n, new_t, new_u, new_v)
                data[key] = data.get(key, F(0)) + coefficient * interval_value * simplex_value
    return Poly(data)


def verify_regions(generic, attempt):
    no_float(attempt)
    expected_keys = {key + (region,) for key in generic for region in ("center", "right", "left")}
    summaries = {}
    for row in attempt["rows"]:
        key = (row["triangle"], row["side"], row["i"], row["j"], row["region"])
        require(key in expected_keys and key not in summaries, "invalid regional summary key")
        summaries[key] = row
    require(set(summaries) == expected_keys, "incomplete regional summary")
    reports = []
    for key, polynomial in generic.items():
        for region in ("center", "right", "left"):
            substituted = regional_substitution(polynomial, region)
            degrees, coefficients = homogeneous_conversion(substituted, region)
            require(all(value >= 0 for value in coefficients.values()), "negative universal coefficient")
            require(expand_basis(coefficients, degrees, region).data == substituted.data,
                    "Bernstein/power basis expansion failed")
            summary = summaries[key + (region,)]
            minimum = min(coefficients.values())
            require(summary["degrees"] == list(degrees), "regional degrees disagree")
            require(summary["coefficients"] == len(coefficients), "regional coefficient count disagrees")
            require(summary["negative"] == [] and summary["minimum"] == str(minimum),
                    "regional sign/minimum summary disagrees")
            encoded = [[list(index), str(value)] for index, value in sorted(coefficients.items())]
            reports.append({"triangle": key[0], "side": key[1], "i": key[2], "j": key[3],
                            "region": region, "degrees": list(degrees),
                            "coefficients": len(coefficients), "minimum": str(minimum),
                            "zero_coefficients": sum(value == 0 for value in coefficients.values()),
                            "coefficients_sha256": sha256(json.dumps(encoded, separators=(",", ":")).encode()).hexdigest(),
                            "power_terms": len(substituted.data), "identity": "PASS"})
    require(sum(row["coefficients"] for row in reports) == 84840, "wrong universal coefficient total")
    return reports


def mutation_data(original, label):
    rows = deepcopy(original)
    first = rows[0]
    if label == "missing_block": rows.pop()
    elif label == "duplicate_block": rows[-1] = deepcopy(first)
    elif label == "side": first["side"] = "max"
    elif label == "triangle": first["triangle"] = 1
    elif label == "index": first["i"] = 2
    elif label == "factor": first["monomial_factor"][0] += 1
    elif label == "factor_triangle": first["monomial_factor"][2] = 1
    elif label == "coefficient": first["power"][0][1] = str(F(first["power"][0][1]) + 1)
    elif label == "sign": first["power"] = [[key, str(-F(value))] for key, value in first["power"]]
    elif label == "exponent": first["power"][0][0][3] += 1
    elif label == "term_missing": first["power"].pop()
    elif label == "term_duplicate": first["power"].append(deepcopy(first["power"][0]))
    elif label == "float": first["power"][0][1] = 0.5
    elif label == "noncanonical_rational": first["power"][0][1] = "2/2"
    elif label == "metadata_float": first["i"] = 0.0
    else: raise ValueError("unknown mutation")
    return rows


MUTATIONS = ("missing_block", "duplicate_block", "side", "triangle", "index", "factor",
             "factor_triangle", "coefficient", "sign", "exponent", "term_missing",
             "term_duplicate", "float", "noncanonical_rational", "metadata_float")


def main():
    signal.alarm(570)
    parser = argparse.ArgumentParser()
    directory = Path(__file__).resolve().parent
    parser.add_argument("--polynomials", type=Path, default=directory / "source_corner_polynomials.json")
    parser.add_argument("--attempt", type=Path, default=directory / "source_corner_attempt.json")
    parser.add_argument("--output", type=Path, default=directory / "verification.json")
    args = parser.parse_args()
    rows = json.loads(args.polynomials.read_text())
    generic = verify_generic(rows)
    regions = verify_regions(generic, json.loads(args.attempt.read_text()))
    mutations = []
    for label in MUTATIONS:
        try:
            verify_generic(mutation_data(rows, label))
        except (ValueError, TypeError, KeyError, IndexError) as error:
            mutations.append({"mutation": label, "status": "REJECTED", "reason": str(error)})
        else:
            raise ValueError("undetected mutation: " + label)
    # The conversion itself is checked against an altered coefficient table.
    small = regional_substitution(generic[(0, "min", 0, 0)], "right")
    degrees, coefficients = homogeneous_conversion(small, "right")
    first_key = min(coefficients)
    coefficients[first_key] += 1
    require(expand_basis(coefficients, degrees, "right").data != small.data,
            "undetected Bernstein coefficient mutation")
    mutations.append({"mutation": "bernstein_coefficient", "status": "REJECTED",
                      "reason": "back expansion disagrees with reconstructed polynomial"})
    report = {"status": "PASS", "generic_polynomials": 16, "regional_polynomials": 48,
              "coefficients": 84840, "negative_coefficients": 0,
              "zero_coefficients": sum(row["zero_coefficients"] for row in regions),
              "normalization": "P_signed=24*l*r*(6*l*r)^4*D*EY_signed",
              "regions": regions, "mutations": mutations, "mutations_rejected": len(mutations),
              "source_polynomials_sha256": sha256(args.polynomials.read_bytes()).hexdigest(),
              "source_attempt_sha256": sha256(args.attempt.read_bytes()).hexdigest(),
              "scope": "universal algebraic corner signs; no scan of IG classes"}
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: report[key] for key in
                      ("status", "generic_polynomials", "regional_polynomials", "coefficients",
                       "negative_coefficients", "zero_coefficients", "mutations_rejected")}, sort_keys=True))


if __name__ == "__main__":
    main()
