#!/usr/bin/env python3
"""Independent exact strict-exposure certificate over a quadratic field."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
from pathlib import Path
import time


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiments/round56_exposure_search/candidate.json"
CP_SOURCE = ROOT / "experiments/round56_cp/candidate.json"
POLYNOMIAL = (5, -168, 303)
LOW, HIGH = F(15779, 500000), F(31559, 1000000)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(a, value):
    return a[0] * value, a[1] * value


def sub(a, b):
    return add(a, scale(b, -1))


def mul(a, b):
    aa, ab = a
    ba, bb = b
    return aa * ba - F(5, 303) * ab * bb, aa * bb + ab * ba + F(168, 303) * ab * bb


def total(values):
    result = F(0), F(0)
    for value in values:
        result = add(result, value)
    return result


def pair_dot(values, coefficients):
    return total(scale(value, F(coefficient)) for value, coefficient in zip(values, coefficients))


def bounds(value):
    a, b = value
    lo, hi = a + b * LOW, a + b * HIGH
    return min(lo, hi), max(lo, hi)


def rank(matrix):
    a = [[F(value) for value in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale_value = a[r][col]
        a[r] = [x / scale_value for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][col]:
                factor = a[i][col]
                a[i] = [x - factor * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def determinant(matrix):
    a = [[F(value) for value in row] for row in matrix]
    result = F(1)
    for col in range(len(a)):
        pivot = next((i for i in range(col, len(a)) if a[i][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            result = -result
        value = a[col][col]
        result *= value
        for i in range(col + 1, len(a)):
            factor = a[i][col] / value
            for j in range(col, len(a)):
                a[i][j] -= factor * a[col][j]
    return result


def solve_pair(matrix, right):
    a = [[F(value) for value in row] for row in matrix]
    b = list(right)
    for col in range(len(a)):
        pivot = next(i for i in range(col, len(a)) if a[i][col])
        a[col], a[pivot] = a[pivot], a[col]
        b[col], b[pivot] = b[pivot], b[col]
        value = a[col][col]
        a[col] = [x / value for x in a[col]]
        b[col] = scale(b[col], 1 / value)
        for i in range(len(a)):
            if i == col:
                continue
            factor = a[i][col]
            a[i] = [x - factor * y for x, y in zip(a[i], a[col])]
            b[i] = sub(b[i], scale(b[col], factor))
    return b


def encode(value):
    return [str(coefficient) for coefficient in value]


def check():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    columns = tuple(map(tuple, source["columns"]))
    direction = tuple(F(value) for value in source["direction"])
    h0, vector = tuple(source["h"]), tuple(source["v"])
    assert direction == (2, -1, 1, -1, -1, -1, 1)
    assert h0 == (3, -6, 5, -8, -1, 0, 1, 7)
    assert vector == (2, -4, 9, 6, 5, 0, 8, -4)
    assert len(columns) == 7 and all(len(c) == 8 for c in columns)
    counts = [c for c in product(range(3), repeat=4) if sum(c) == 2]
    orbits = sorted(a + b for a in counts for b in counts
                    if a[2] + a[3] + b[2] + b[3] == 2)
    assert len(orbits) == 34 and set(columns).issubset(orbits)
    matrix = list(zip(*columns))
    assert rank(matrix) == 6
    for removed in range(7):
        assert rank(list(zip(*[c for i, c in enumerate(columns) if i != removed]))) == 6
    assert all(sum(direction[j] * columns[j][i] for j in range(7)) == 0 for i in range(8))
    moment = [[sum(direction[j] * columns[j][i] * columns[j][k] for j in range(7))
               for k in range(8)] for i in range(8)]
    gauges = ((1, 1, 1, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 1, 1, 1),
              (0, 0, 1, 1, 0, 0, 1, 1))
    assert rank(moment) == 5 and rank(gauges) == 3
    assert all(sum(moment[i][j] * g[j] for j in range(8)) == 0
               for i in range(8) for g in gauges)
    minor_indices = (0, 1, 2, 4, 6)
    moment_minor = determinant([[moment[i][j] for j in minor_indices] for i in minor_indices])
    assert moment_minor == -2

    h = tuple((F(a), F(b)) for a, b in zip(h0, vector))
    evaluations = [pair_dot(h, c) for c in columns]
    raw = [F(0)] * 3
    for value, coefficient in zip(evaluations, direction):
        a, b = value
        for i, contribution in enumerate((a * a, 2 * a * b, b * b)):
            raw[i] += coefficient * contribution
    assert raw == [2 * value for value in POLYNOMIAL]
    discriminant = POLYNOMIAL[1] ** 2 - 4 * POLYNOMIAL[0] * POLYNOMIAL[2]
    assert isqrt(discriminant) ** 2 != discriminant and discriminant > 0
    polynomial = lambda t: F(5) - 168 * t + 303 * t * t
    assert polynomial(LOW) > 0 > polynomial(HIGH)
    assert 606 * HIGH - 168 < 0 and 0 < LOW < HIGH < F(84, 303)

    free_indices = (0, 1, 2, 3, 4, 6)
    square_system = [[c[i] for i in free_indices] for c in columns[:6]]
    column_minor = determinant(square_system)
    assert column_minor == -2
    values = [mul(value, value) for value in evaluations[:6]]
    solution = solve_pair(square_system, values)
    dual = [(F(0), F(0))] * 8
    for index, value in zip(free_indices, solution):
        dual[index] = value
    slacks = []
    for c in orbits:
        value = pair_dot(h, c)
        slack = sub(mul(value, value), pair_dot(dual, c))
        if c in columns:
            assert slack == (0, 0)
        else:
            assert bounds(slack)[0] > 0
        slacks.append((c, slack))
    strict = [(c, value) for c, value in slacks if value != (0, 0)]
    assert len(strict) == 27
    lower_bound = min(bounds(value)[0] for _, value in strict)
    assert lower_bound == F(14041367, 18937500)

    cp = json.loads(CP_SOURCE.read_text(encoding="utf-8"))
    populations = tuple(cp["populations"])
    assert populations == (1, 3, 2, 3, 2, 2, 1, 4)
    assert (cp["m"], cp["r"], cp["T"], cp["q_residue"], cp["q_period"]) == (9, 5, 4, 6, 40)
    weights = tuple(F(value) for value in ("7/4", "63/40", "63/40", "7/8", "7/8", "7/40", "7/40"))
    assert min(weights) > 0 and sum(weights) == 7
    margins = [sum(weights[j] * columns[j][i] for j in range(7)) for i in range(8)]
    expected = [2 * populations[i] * (F(7, 8) if i % 4 < 2 else F(7, 10)) for i in range(8)]
    assert margins == expected == [F(value) for value in cp["margins"]]
    lower_parameter = max(-weight / d for weight, d in zip(weights, direction) if d > 0)
    upper_parameter = min(-weight / d for weight, d in zip(weights, direction) if d < 0)
    assert (lower_parameter, upper_parameter) == (-F(7, 40), F(7, 40))
    primal_value = total(scale(mul(value, value), weight) for value, weight in zip(evaluations, weights))
    dual_value = pair_dot(dual, margins)
    assert primal_value == dual_value
    assert primal_value == (F(198821, 6060), F(43974, 101))
    assert primal_value[1] != 0

    physical = tuple(2 * value for value in populations)
    z = (-5, -5, 4, 4, -5, -5, 4, 4)
    mean_a = scale(pair_dot(h[:4], populations[:4]), F(1, 9))
    mean_b = scale(pair_dot(h[4:], populations[4:]), F(1, 9))
    z_norm = sum(physical[i] * z[i] ** 2 for i in range(8))
    assert z_norm == 720
    type_coefficient = scale(pair_dot(h, [physical[i] * z[i] for i in range(8)]), F(1, z_norm))
    useful_h = tuple(sub(value, add(mean_a if i < 4 else mean_b, scale(type_coefficient, z[i])))
                     for i, value in enumerate(h))
    constant_shift = sub(scale(add(mean_a, mean_b), 2), scale(type_coefficient, 2))
    useful_dual = tuple(add(sub(value, scale(mul(constant_shift, h[i]), 2)), scale(mul(constant_shift, constant_shift), F(1, 4)))
                        for i, value in enumerate(dual))
    assert pair_dot(useful_h[:4], physical[:4]) == pair_dot(useful_h[4:], physical[4:]) == (0, 0)
    assert pair_dot(useful_h, [physical[i] * z[i] for i in range(8)]) == (0, 0)
    assert bounds(sub(useful_h[2], useful_h[3]))[0] > 0
    for c, slack in slacks:
        value = pair_dot(useful_h, c)
        assert sub(mul(value, value), pair_dot(useful_dual, c)) == slack

    return {
        "status": "PASS_INDEPENDENT_EXACT_STRICT_EXPOSURE",
        "scope": "Full34-orbit lower transport dual and positive CP layer2 margins; no energy stationarity or global IG optimum.",
        "polynomial_ascending": list(POLYNOMIAL),
        "discriminant": discriminant,
        "quadratic_irreducible": True,
        "root_interval": [str(LOW), str(HIGH)],
        "column_rank": 6,
        "column_minor_determinant": str(column_minor),
        "moment_rank": 5,
        "moment_minor_indices": list(minor_indices),
        "moment_minor_determinant": str(moment_minor),
        "dual": [encode(value) for value in dual],
        "tight_orbits": 7,
        "strict_orbits": 27,
        "strict_slack_lower_bound": str(lower_bound),
        "slacks": [{"column": list(c), "value": encode(value), "interval": [str(x) for x in bounds(value)]}
                   for c, value in slacks],
        "positive_cp_weights": [str(value) for value in weights],
        "positive_face_parameter_interval": [str(lower_parameter), str(upper_parameter)],
        "primal_dual_transport_value": encode(primal_value),
        "useful_h": [encode(value) for value in useful_h],
        "useful_dual": [encode(value) for value in useful_dual],
        "useful_projection_preserves_all_slacks": True,
        "stationarity_checked": False,
        "global_energy_optimality_claimed": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("strict_verification.json"))
    args = parser.parse_args()
    started = time.perf_counter()
    result = check()
    result["elapsed_seconds"] = time.perf_counter() - started
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "tight": 7, "strict": 27,
                      "moment_rank": 5, "strict_slack_lower_bound": result["strict_slack_lower_bound"],
                      "positive_face_parameter_interval": result["positive_face_parameter_interval"],
                      "useful_projection": True, "elapsed_seconds": result["elapsed_seconds"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
