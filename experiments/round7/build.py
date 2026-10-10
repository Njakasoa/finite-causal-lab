"""Exact integer-matrix census; no floating discovery is used by build()."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import permutations
import json
from math import comb
from pathlib import Path
import time

SETTINGS = {
    7: (Fraction(29, 5), [-16, 33, -11, 1], (5, 6)),
    8: (Fraction(15, 2), [4, -8, 1], (7, 8)),
    9: (Fraction(9), [-9, 1], (9, 9)),
    10: (Fraction(57, 5), [64, -17, 1], (11, 12)),
    11: (Fraction(13791, 1000), [-16, 73, -19, 1], (13, 14)),
    12: (Fraction(16), [-16, 1], (16, 16)),
}
PERMS = tuple(permutations(range(3)))


def compositions(total, slots=9):
    if slots == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for rest in compositions(total - first, slots - 1):
                yield (first,) + rest


def gram(a):
    return [[sum(a[3*k+i]*a[3*k+j] for k in range(3))
             for j in range(3)] for i in range(3)]


def determinant(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def characteristic(g):
    return [-determinant(g),
            sum(g[i][i]*g[j][j]-g[i][j]**2
                for i in range(3) for j in range(i+1, 3)),
            -sum(g[i][i] for i in range(3)), 1]


def first_negative(g, threshold):
    p, d = threshold.numerator, threshold.denominator
    h = [[(p if i == j else 0)-d*g[i][j] for j in range(3)]
         for i in range(3)]
    values = [h[i][i] for i in range(3)]
    values += [h[i][i]*h[j][j]-h[i][j]**2
               for i, j in ((0, 1), (0, 2), (1, 2))]
    values.append(determinant(h))
    return next((str(i) for i, value in enumerate(values) if value < 0), "psd")


def canonical(a):
    return min(tuple(a[3*r[i]+c[j]] if not transpose else a[3*c[j]+r[i]]
                     for i in range(3) for j in range(3))
               for r in PERMS for c in PERMS for transpose in (False, True))


def evaluate(poly, x):
    value = Fraction(0)
    for coefficient in reversed(poly):
        value = value*x + coefficient
    return value


def bracket(poly, endpoints):
    lower, upper = map(Fraction, endpoints)
    if lower != upper:
        for _ in range(80):
            middle = (lower+upper)/2
            if evaluate(poly, middle) < 0:
                lower = middle
            else:
                upper = middle
    return [str(lower), str(upper)]


def census(n, threshold, poly, endpoints, binary=False, deadline=None):
    counts = Counter()
    classes = Counter()
    total = 0
    for a in compositions(n):
        if binary and max(a) > 1:
            continue
        total += 1
        if total % 4096 == 0 and deadline is not None and time.monotonic() > deadline:
            raise TimeoutError("Exact census exceeded its time budget")
        status = first_negative(gram(a), threshold)
        counts[status] += 1
        if status == "psd":
            classes[canonical(a)] += 1
    interval = bracket(poly, endpoints)
    return {
        "n": n, "m": 3, "entry_domain": "binary" if binary else "nonnegative_integer",
        "matrix_count": total, "expected_matrix_count": comb(9, n) if binary else comb(n+8, 8),
        "separation_threshold": str(threshold), "optimal_polynomial_ascending": poly,
        "optimal_norm_squared_interval": interval,
        "optimal_success_interval": [str(1/Fraction(interval[1])), str(1/Fraction(interval[0]))],
        "first_negative_minor_counts": {str(i): counts[str(i)] for i in range(7)} | {"psd": counts["psd"]},
        "minimal_types": [{"matrix": [list(a[i:i+3]) for i in (0, 3, 6)],
                           "multiplicity": multiplicity,
                           "gram_characteristic_ascending": characteristic(gram(a))}
                          for a, multiplicity in sorted(classes.items())],
    }


def build():
    deadline = time.monotonic() + 590
    return {
        "schema": "integer-matrix-spectrum-v1",
        "scope": "Exact finite global minima for every nonnegative integer 3 by 3 matrix of sum n; operational interpretation uses the analytic spectral reduction.",
        "analytic_dependency": "proofs/robust_two_round_spectrum.md",
        "empty_rows_and_columns_included": True,
        "equivalence": "row permutations, column permutations, transpose",
        "cases": [census(n, *SETTINGS[n], deadline=deadline) for n in SETTINGS],
        "binary_n7": census(7, Fraction(6), [1, -6, 1], (5, 6), True, deadline),
    }


def encoded(data):
    return json.dumps(data, indent=2, sort_keys=True) + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    # Exclusive creation: reproduction always uses a fresh temporary directory.
    with args.output.open("x") as stream:
        stream.write(encoded(build()))


if __name__ == "__main__":
    main()
