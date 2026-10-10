"""Independent exact exhaustive checker. Imports neither generator nor src.

Coverage uses stars and bars, whereas generation uses recursive compositions.
For a symmetric 3 by 3 matrix, all seven principal minors nonnegative are
equivalent to positive semidefiniteness. Every rejected A therefore satisfies
lambda_max(A.T A) > the rational separator. Empty rows/columns are retained.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
import json
from math import comb
from pathlib import Path
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(isinstance(value, str), "Rational values must be strings")
    result = Fraction(value)
    require(str(result) == value, "Noncanonical rational")
    return result


def integers(values):
    require(isinstance(values, list) and all(type(x) is int for x in values),
            "Expected integer list")
    return values


def matrices(n, binary=False):
    if binary:
        for support in combinations(range(9), n):
            yield tuple(int(i in support) for i in range(9))
    else:
        for bars in combinations(range(n+8), 8):
            positions = (-1,) + bars + (n+8,)
            yield tuple(positions[i+1]-positions[i]-1 for i in range(9))


def gram(a):
    columns = (a[0::3], a[1::3], a[2::3])
    return tuple(tuple(sum(x*y for x, y in zip(c, d)) for d in columns)
                 for c in columns)


def minors(h):
    a, b, c = h[0]
    _, d, e = h[1]
    _, _, f = h[2]
    return (a, d, f, a*d-b*b, a*f-c*c, d*f-e*e,
            a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b)


def status(g, bound):
    p, q = bound.numerator, bound.denominator
    h = tuple(tuple((p if i == j else 0)-q*g[i][j] for j in range(3))
              for i in range(3))
    return next((str(i) for i, value in enumerate(minors(h)) if value < 0), "psd")


def canonical(a):
    rows = tuple(tuple(a[3*i+j] for j in range(3)) for i in range(3))
    transpose = tuple(zip(*rows))
    candidates = []
    for orientation in (rows, transpose):
        for columns in permutations(range(3)):
            ordered = sorted(tuple(row[j] for j in columns) for row in orientation)
            candidates.append(tuple(x for row in ordered for x in row))
    return min(candidates)


def characteristic(g):
    principal = minors(g)
    return [-principal[6], sum(principal[3:6]), -sum(principal[:3]), 1]


def evaluate(poly, point):
    return sum(coefficient*point**i for i, coefficient in enumerate(poly))


def quotient(dividend, divisor):
    work = list(map(Fraction, dividend))
    result = [Fraction(0)]*(len(dividend)-len(divisor)+1)
    for k in reversed(range(len(result))):
        result[k] = work[k+len(divisor)-1]/divisor[-1]
        for j, value in enumerate(divisor):
            work[k+j] -= result[k]*value
    require(all(value == 0 for value in work), "Claimed polynomial does not divide characteristic")
    return result


def check_case(case, expected_n, binary=False, deadline=None):
    require(type(case["n"]) is int and case["n"] == expected_n and case["m"] == 3,
            "Case parameters differ")
    require(case["entry_domain"] == ("binary" if binary else "nonnegative_integer"), "Domain differs")
    n = expected_n
    bound = rational(case["separation_threshold"])
    poly = integers(case["optimal_polynomial_ascending"])
    require(2 <= len(poly) <= 4 and poly[-1] == 1, "Expected monic degree one to three")
    lo, hi = map(rational, case["optimal_norm_squared_interval"])
    require(0 < lo <= hi <= bound, "Incorrect root interval")
    if len(poly) == 2:
        require(lo == hi and evaluate(poly, lo) == 0, "Incorrect exact eigenvalue")
    else:
        require(hi < bound and hi-lo <= Fraction(1, 2**70), "Root bracket too wide")
        require(evaluate(poly, lo) < 0 < evaluate(poly, hi), "Root is not bracketed")
        derivative = [i*poly[i] for i in range(1, len(poly))]
        require(evaluate(derivative, lo) > 0, "Polynomial not increasing")
        if len(poly) == 4:
            require(2*poly[2]+6*lo > 0, "Derivative not increasing above interval")
        # Positive leading coefficient plus these derivative conditions make
        # this the unique root above lo, without floating root calculations.
    require(case["optimal_success_interval"] == [str(1/hi), str(1/lo)], "Success interval differs")
    expected_classes = {}
    for item in case["minimal_types"]:
        matrix = item["matrix"]
        require(isinstance(matrix, list) and len(matrix) == 3, "Matrix needs three rows")
        require(all(len(integers(row)) == 3 for row in matrix), "Matrix needs three columns")
        a = tuple(x for row in matrix for x in row)
        require(min(a) >= 0 and sum(a) == n and (not binary or max(a) <= 1), "Invalid matrix")
        require(canonical(a) == a and a not in expected_classes, "Noncanonical or repeated type")
        multiplicity = item["multiplicity"]
        require(type(multiplicity) is int and multiplicity > 0, "Invalid multiplicity")
        expected_classes[a] = multiplicity
        g = gram(a)
        char = characteristic(g)
        require(integers(item["gram_characteristic_ascending"]) == char, "Characteristic polynomial differs")
        remainder = quotient(char, poly)
        require(status(g, hi) == "psd", "Upper eigenvalue bound fails")
        if lo == hi:
            require(evaluate(char, lo) == 0, "Exact eigenvalue missing")
        else:
            require(status(g, lo) != "psd", "Lower eigenvalue bound fails")
            if len(remainder) == 2:
                require(-remainder[0]/remainder[1] <= lo, "Extra eigenvalue above interval")
        require(status(g, bound) == "psd", "Candidate exceeds separation threshold")
    require(expected_classes, "Missing minimal classes")
    observed = Counter()
    histogram = Counter()
    total = 0
    for a in matrices(n, binary):
        total += 1
        if total % 4096 == 0 and deadline is not None and time.monotonic() > deadline:
            raise TimeoutError("Independent enumeration exceeded its time budget")
        outcome = status(gram(a), bound)
        histogram[outcome] += 1
        if outcome == "psd":
            observed[canonical(a)] += 1
    expected_total = comb(9, n) if binary else comb(n+8, 8)
    require(total == expected_total == case["matrix_count"] == case["expected_matrix_count"], "Coverage count differs")
    require(dict(observed) == expected_classes, "Incomplete or incorrect minimal types")
    require(case["first_negative_minor_counts"] ==
            {str(i): histogram[str(i)] for i in range(7)} | {"psd": histogram["psd"]},
            "Exclusion counters differ")
    return {"n": n, "matrices": total, "types": len(observed),
            "minimizers": sum(observed.values())}


def verify(data):
    if isinstance(data, (str, Path)):
        data = json.loads(Path(data).read_text())
    require(data["schema"] == "integer-matrix-spectrum-v1", "Schema differs")
    require(data["empty_rows_and_columns_included"] is True, "Empty blocks excluded")
    require(data["equivalence"] == "row permutations, column permutations, transpose", "Equivalence differs")
    require(data["analytic_dependency"] == "proofs/robust_two_round_spectrum.md", "Analytic dependency differs")
    require(len(data["cases"]) == 6, "Exactly n7 through n12 are required")
    deadline = time.monotonic()+590
    results = [check_case(case, n, deadline=deadline)
               for n, case in zip(range(7, 13), data["cases"])]
    simple = check_case(data["binary_n7"], 7, True, deadline)
    multi_hi = rational(data["cases"][0]["optimal_norm_squared_interval"][1])
    binary_lo = rational(data["binary_n7"]["optimal_norm_squared_interval"][0])
    require(multi_hi < binary_lo, "Strict advantage over binary matrices not established")
    return {"verified_global_matrix_optima": 6, "verified_binary_restrictions": 1,
            "covered_matrices": sum(case["matrices"] for case in results),
            "cases": results, "binary_n7": simple,
            "scope": "Exact finite matrix optimization; operational meaning is conditional on the cited analytic reduction."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(json.loads(args.certificate.read_text())), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
