"""Package the root corner polynomials in an exact universal certificate.

This generator reads archived power polynomials, never imports repository
modules, and uses direct binomial power-to-Bernstein coefficients.  The
checker instead reconstructs Cramer numerators and homogenizes them.
"""
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import argparse
import json
import signal


def metadata():
    return {
        "schema": "finite-causal/rare-feasibility/v1",
        "variables": ["l", "r", "u", "v"],
        "normalization": {
            "s": 1, "H": "6*l*r", "D": "RP36 unscaled positive determinant",
            "EY": "9*(l+r)*Ry/2", "signed_polynomial": "sign*24*l*r*H^4*D*EY",
            "signs": {"min": -1, "max": 1},
            "monomial_restoration": "l^factor[0]*r^factor[1]",
        },
        "domain": {
            "sizes": ["l>=5", "r>=4", "2*l-r>=0", "2*r-l>=0"],
            "fractions": ["f>=5/(3*l)", "g>=4/(3*r)", "2*f+g<=1", "f+2*g<=1"],
            "simplex": ["u>=0", "v>=0", "u+v<=1"],
            "triangles": [
                [["5/(3*l)", "4/(3*r)"], ["(1-4/(3*r))/2", "4/(3*r)"], ["1/3", "1/3"]],
                [["5/(3*l)", "4/(3*r)"], ["5/(3*l)", "(1-5/(3*l))/2"], ["1/3", "1/3"]],
            ],
            "regions": {
                "center": {"variables": ["A", "B", "u", "v"], "l": "5+2*A+B", "r": "4+A+2*B", "constraints": ["A>=0", "B>=0"], "basis": "power(A)*power(B)*simplex_Bernstein(4)"},
                "right": {"variables": ["N", "T", "u", "v"], "l": "5+2*N+3*T", "r": "4+N", "constraints": ["N>=0", "0<=T<=1"], "basis": "power(N)*interval_Bernstein(T)*simplex_Bernstein(4)"},
                "left": {"variables": ["N", "T", "u", "v"], "l": "5+N", "r": "4+2*N+6*T", "constraints": ["N>=0", "0<=T<=1"], "basis": "power(N)*interval_Bernstein(T)*simplex_Bernstein(4)"},
            },
        },
        "counts": {"generic_polynomials": 16, "regional_polynomials": 48, "coefficients": 84840},
        "row_identity": "EY=(9*m/2)*(M*p-b)[y] on y=0, no cooccurrence",
        "scope": "continuous universal domain; no grid or scan premise",
    }


@lru_cache(maxsize=None)
def linear_power(constant, n_coefficient, t_coefficient, degree):
    result = {}
    for n in range(degree + 1):
        for t in range(degree + 1 - n):
            value = (factorial(degree) // (factorial(n) * factorial(t) * factorial(degree - n - t))
                     * constant ** (degree - n - t) * n_coefficient ** n * t_coefficient ** t)
            if value:
                result[(n, t)] = value
    return result


def multiply_two(left, right):
    result = {}
    for (n, t), value in left.items():
        for (nn, tt), other in right.items():
            key = n + nn, t + tt
            result[key] = result.get(key, 0) + value * other
    return result


def substitute(power, region):
    affine = {"center": ((5, 2, 1), (4, 1, 2)),
              "right": ((5, 2, 3), (4, 1, 0)),
              "left": ((5, 1, 0), (4, 2, 6))}[region]
    products = {}
    result = {}
    for (pl, pr, u, v), encoded in power:
        coefficient = Fraction(encoded)
        if (pl, pr) not in products:
            products[(pl, pr)] = multiply_two(linear_power(*affine[0], pl), linear_power(*affine[1], pr))
        for (n, t), value in products[(pl, pr)].items():
            key = n, t, u, v
            result[key] = result.get(key, Fraction(0)) + coefficient * value
    return {key: value for key, value in result.items() if value}


@lru_cache(maxsize=None)
def simplex_weights(u, v, degree):
    denominator = comb(degree, u + v) * comb(u + v, u)
    return tuple((a, b, Fraction(comb(a, u) * comb(b, v), denominator))
                 for a in range(u, degree + 1) for b in range(v, degree + 1 - a))


@lru_cache(maxsize=None)
def interval_weights(t, degree, power_only):
    if power_only:
        return ((t, Fraction(1)),)
    return tuple((new_t, Fraction(comb(new_t, t), comb(degree, t)))
                 for new_t in range(t, degree + 1))


def convert(polynomial, region):
    degrees = (max(key[0] for key in polynomial), max(key[1] for key in polynomial),
               max(key[2] + key[3] for key in polynomial))
    dn, dt, ds = degrees
    result = {(n, t, u, v): Fraction(0)
              for n, t, u in product(range(dn + 1), range(dt + 1), range(ds + 1))
              for v in range(ds + 1 - u)}
    for (n, t, u, v), value in polynomial.items():
        for new_t, interval in interval_weights(t, dt, region == "center"):
            for new_u, new_v, simplex in simplex_weights(u, v, ds):
                result[(n, new_t, new_u, new_v)] += value * interval * simplex
    return degrees, result


def build(polynomials, attempt):
    certificate = metadata()
    certificate["source_sha256"] = {
        "polynomials": sha256(polynomials.read_bytes()).hexdigest(),
        "attempt": sha256(attempt.read_bytes()).hexdigest(),
    }
    certificate["generic"] = json.loads(polynomials.read_text())
    certificate["regions"] = []
    summaries = {}
    for row in json.loads(attempt.read_text())["rows"]:
        summaries[(row["triangle"], row["side"], row["i"], row["j"], row["region"])] = row
    for generic in certificate["generic"]:
        for region in ("center", "right", "left"):
            polynomial = substitute(generic["power"], region)
            degrees, coefficients = convert(polynomial, region)
            summary = summaries[(generic["triangle"], generic["side"], generic["i"], generic["j"], region)]
            if (summary["degrees"] != list(degrees) or summary["coefficients"] != len(coefficients)
                    or summary["minimum"] != str(min(coefficients.values())) or summary["negative"] != []
                    or min(coefficients.values()) < 0):
                raise ValueError("root summary disagrees with direct exact conversion")
            certificate["regions"].append({
                "triangle": generic["triangle"], "side": generic["side"], "i": generic["i"], "j": generic["j"],
                "region": region, "degrees": list(degrees),
                "coefficients": [[list(key), str(value)] for key, value in sorted(coefficients.items())],
            })
    return certificate


def main():
    signal.alarm(570)
    parser = argparse.ArgumentParser()
    directory = Path(__file__).resolve().parent
    parser.add_argument("--polynomials", type=Path, default=directory / "source_corner_polynomials.json")
    parser.add_argument("--attempt", type=Path, default=directory / "source_corner_attempt.json")
    parser.add_argument("--output", type=Path, default=directory / "certificate.json")
    args = parser.parse_args()
    result = build(args.polynomials, args.attempt)
    args.output.write_text(json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n")
    print(json.dumps({"status": "BUILT", **result["counts"]}, sort_keys=True))


if __name__ == "__main__":
    main()
