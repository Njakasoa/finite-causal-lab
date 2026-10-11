#!/usr/bin/env python3
"""Exact, autonomous checks for round70 integer margins and CP families."""
import argparse
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import signal


class Poly(tuple):
    def __new__(cls, value=0):
        if isinstance(value, (int, F)):
            value = (F(value),)
        value = [F(x) for x in value]
        while len(value) > 1 and not value[-1]:
            value.pop()
        return tuple.__new__(cls, value or [F(0)])

    def __add__(self, other):
        other = Poly(other)
        return Poly([(self[i] if i < len(self) else 0)
                     + (other[i] if i < len(other) else 0)
                     for i in range(max(len(self), len(other)))])

    __radd__ = __add__

    def __neg__(self):
        return Poly([-x for x in self])

    def __sub__(self, other):
        return self + -Poly(other)

    def __rsub__(self, other):
        return Poly(other) + -self

    def __mul__(self, other):
        other = Poly(other)
        result = [F(0)] * (len(self) + len(other) - 1)
        for i, x in enumerate(self):
            for j, y in enumerate(other):
                result[i + j] += x * y
        return Poly(result)

    __rmul__ = __mul__

    def __truediv__(self, value):
        value = F(value)
        assert value
        return Poly([x / value for x in self])

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        answer = Poly(1)
        for _ in range(n):
            answer *= self
        return answer

    def at(self, x):
        answer = F(0)
        for coefficient in reversed(self):
            answer = answer * x + coefficient
        return answer


def exact_quotient(numerator, denominator):
    numerator, denominator = Poly(numerator), Poly(denominator)
    assert denominator != Poly(0)
    remainder = list(numerator)
    answer = [F(0)] * max(1, len(numerator) - len(denominator) + 1)
    for power in range(len(numerator) - len(denominator), -1, -1):
        coefficient = remainder[power + len(denominator) - 1] / denominator[-1]
        answer[power] = coefficient
        for j, entry in enumerate(denominator):
            remainder[power + j] -= coefficient * entry
    assert not any(remainder), (numerator, denominator, remainder)
    return Poly(answer)


HARD_COLUMNS = [(1, 0, i, j, 0, k)
                for i, j, k in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1)]]
HARD_COLUMNS += [(0, 1, n, 0, label, 0) for n, label in [(1, 0), (2, 0), (0, 1)]]


def soft_columns(index):
    cubes = {114: [(1, 0, 0), (1, 0, 1), (1, 1, 0)],
             115: [(0, 1, 1), (1, 0, 1), (1, 1, 0)]}[index]
    return [(1, 0, j, k, 0, i) for i, j, k in cubes] + [
        (0, 1, 0, 0, label, n) for n, label in [(0, 1), (1, 0), (1, 1), (2, 0)]]


def mass_from_features(index, d, ar, bl, sr, sl, theta, phi):
    qh = 2*d - 2*bl - 2*ar + 2*sr
    upper = 6*ar + 3*bl - 2*sr + sl - 3*d
    hard = [qh + theta, 2*bl - theta, 2*ar - 2*sr - theta,
            theta, d - bl - sl - upper + theta, upper - theta, bl + sl]
    if index == 114:
        cubes = [2*d - 2*ar - 2*bl - 2*sl, 2*bl + 2*sl, 2*ar]
        offset = 3*d - 4*bl
    else:
        assert index == 115
        cubes = [-2*d + 2*ar + 2*bl + 2*sl, 2*d - 2*ar, 2*d - 2*bl - 2*sl]
        offset = 5*d - 2*ar - 6*bl - 2*sl
    soft = cubes + [offset + phi, d - ar + sr - phi,
                    ar - sr - offset - phi, phi]
    return hard, soft


def check_margins(index, d, ar, bl, sr, sl, hard, soft):
    targets = ([2*d, d, 4*ar, 2*bl, bl + sl, 2*ar - 2*sr],
               [2*d, d, 2*ar, 2*bl + 2*sl, ar - sr, 4*bl])
    for columns, masses, target in zip((HARD_COLUMNS, soft_columns(index)),
                                        (hard, soft), targets):
        for row in range(6):
            assert sum(mass * column[row] for mass, column in zip(masses, columns)) == target[row]


def cp_conditions(l, r, a, b, s, quotient):
    c = 2*l - r
    return (2*c*quotient - (2*r + 3*a - s),
            c*quotient - (r + 3*b + s))


def positive_polynomial(poly):
    assert poly[0] > 0 and all(x >= 0 for x in poly), poly


def describe(polys):
    return [[str(x) for x in poly] for poly in polys]


def check_family(index):
    j = Poly((0, 1))
    if index == 114:
        n = 10*j + 5
        l, r, a, b = 8*n + 1, 10*n, 2*n, 7*n
        theta = 4*n*(8*n + 1)
        phi = 2*n*(n - 3)
        q1 = (26*n - 1)*(144*n/5 + 4)
        q2 = (31*n + 1)*(1 - 3*n)/2
        quotient = q1 + (24*n + 3)*((q2 - q1)/3)*(1 - 8*n)
    else:
        l = 2*j + 11
        r, a, b = l + 1, Poly(2), l - 2
        theta = l + 6
        phi = (2*l*l - 21*l + 9)/2
        quotient = 4 + 3*(l + 1)*(l - 5)/2
    d, ar, bl = l*r, a*r, b*l
    hard, soft = mass_from_features(index, d, ar, bl, r, l, theta, phi)
    check_margins(index, d, ar, bl, r, l, hard, soft)
    populations = [l-a, a, r-b, b, l-a+1, a-1, r-b-1, b+1]
    for poly in populations + hard + soft + [l-r/2, 2*l-r, quotient]:
        positive_polynomial(poly)
    assert all(x.denominator == 1 for poly in [l, r, a, b, quotient] for x in poly)
    differences = cp_conditions(l, r, a, b, 1, quotient)
    quotients = [exact_quotient(differences[0], 3*l), exact_quotient(differences[1], 3*r)]
    assert all(x.denominator == 1 for poly in quotients for x in poly)
    deficit = d-ar-bl
    if index == 114:
        positive_polynomial(deficit-l)
    else:
        positive_polynomial(2*deficit-l)
        positive_polynomial(l-deficit)
    return {"index": index, "parameter": "j >= 0 integer", "profiles": describe([l, r, a, b]),
            "populations": describe(populations), "hard_mass_numerators": describe(hard),
            "soft_mass_numerators": describe(soft), "denominator": describe([d])[0],
            "quotient": describe([quotient])[0], "cp_divisibility_quotients": describe(quotients),
            "seed_profile": [int(poly.at(0)) for poly in [l, r, a, b]] + [1],
            "seed_quotient": int(quotient.at(0))}


def intervals(l, r, k):
    p, q = F(1, l), F(1, r)
    return ((max(0, 4*p-2*k*q, 8*p-(4*k+2)*q),
             min(2-2*k*q, 4*p, 8*p-(3*k+1)*q)),
            (max(0, 1-4*k*q), min(1-2*p, 1+2*p-4*k*q)))


def check_integer_examples():
    rows = []
    for l, r, k, quotient in [(5, 6, 1, 32), (3, 5, 2, 43),
                              (7, 10, 3, 45), (7, 13, 4, 78)]:
        a, b, s = 1, r-k, -1
        bounds = intervals(l, r, k)
        assert all(low < high for low, high in bounds)
        theta, phi = [(low+high)/2 for low, high in bounds]
        hard, soft = mass_from_features(114, F(l*r), F(a*r), F(b*l),
                                        F(-r), F(-l), theta*l*r, phi*l*r)
        assert all(x > 0 for x in hard+soft)
        check_margins(114, F(l*r), F(a*r), F(b*l), F(-r), F(-l), hard, soft)
        differences = cp_conditions(l, r, a, b, s, quotient)
        assert differences[0] % (3*l) == differences[1] % (3*r) == 0
        g = gcd(l, r)
        assert 4 % g == (3*k+1) % g == 0
        assert (k+1) % gcd(l//gcd(2, l), r) == 0
        assert r % 2 or k % 2
        rows.append({"k": k, "profile": [l, r, a, b, s], "quotient": quotient,
                     "theta_interval": [str(x) for x in bounds[0]],
                     "phi_interval": [str(x) for x in bounds[1]],
                     "theta": str(theta), "phi": str(phi),
                     "hard_masses": [str(x/(l*r)) for x in hard],
                     "soft_masses": [str(x/(l*r)) for x in soft]})
    return rows


def interval_regression():
    # Implementation regression only; the universal argument is in integer_reduction.md.
    compared = feasible = 0
    for l in range(3, 36):
        for r in range(3, 2*l):
            if 2*r <= l:
                continue
            for k in range(1, r-1):
                original = all(low <= high for low, high in intervals(l, r, k))
                reduced = (8*r >= (3*k+1)*l and 2*r <= (2*k+1)*l
                           and (l+2)*r >= 4*k*l)
                assert original == reduced, (l, r, k, original, reduced)
                compared += 1
                if original:
                    assert k <= 4
                    feasible += 1
    return {"scope": "3<=l<=35; l/2<r<2l; 1<=k<=r-2", "compared": compared,
            "marginally_feasible": feasible, "universal_proof": False}


def main():
    signal.alarm(540)
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("verification.json"))
    args = parser.parse_args()
    basis = [Poly([0]*i + [1]) for i in range(7)]
    for index in (114, 115):
        hard, soft = mass_from_features(index, *basis)
        check_margins(index, *basis[:5], hard, soft)
    report = {"status": "PASS", "arithmetic": "stdlib Fraction, exact polynomial identities",
              "linear_margin_coefficient_checks": 168,
              "families": [check_family(114), check_family(115)],
              "four_integer_branches": check_integer_examples(),
              "interval_regression": interval_regression(),
              "scope": "CP and margins only; no exposure, CO, stationarity or optimum certificate"}
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"status": report["status"], "families": 2,
                      "integer_branches": 4, "interval_regression": report["interval_regression"]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
