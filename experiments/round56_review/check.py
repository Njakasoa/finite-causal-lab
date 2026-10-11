#!/usr/bin/env python3
"""Independent exact checks for the CR55 exposure review, without a search."""

from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import factorial
from pathlib import Path
import time


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiments/round55_rank5/candidate.json"
CP_SOURCE = ROOT / "experiments/round56_cp/candidate.json"
COLUMNS = (
    (0, 0, 1, 1, 0, 2, 0, 0),
    (0, 0, 1, 1, 2, 0, 0, 0),
    (0, 1, 0, 1, 1, 0, 1, 0),
    (0, 2, 0, 0, 0, 0, 0, 2),
    (0, 2, 0, 0, 0, 0, 1, 1),
    (1, 0, 0, 1, 0, 1, 0, 1),
    (1, 1, 0, 0, 0, 0, 2, 0),
)
DIRECTION = (1, -1, 2, 4, -6, -2, 2)


def dot(a, b):
    return sum((F(x) * F(y) for x, y in zip(a, b)), F(0))


def rank(matrix):
    a = [[F(value) for value in row] for row in matrix]
    if not a:
        return 0
    pivot_row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(pivot_row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [value / scale for value in a[pivot_row]]
        for i in range(len(a)):
            if i != pivot_row and a[i][col]:
                factor = a[i][col]
                a[i] = [x - factor * y for x, y in zip(a[i], a[pivot_row])]
        pivot_row += 1
        if pivot_row == len(a):
            break
    return pivot_row


def determinant(matrix):
    a = [[F(value) for value in row] for row in matrix]
    result = F(1)
    for col in range(len(a)):
        pivot = next((i for i in range(col, len(a)) if a[i][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            a[pivot], a[col] = a[col], a[pivot]
            result = -result
        scale = a[col][col]
        result *= scale
        for i in range(col + 1, len(a)):
            factor = a[i][col] / scale
            for j in range(col, len(a)):
                a[i][j] -= factor * a[col][j]
    return result


def transpose(matrix):
    return list(zip(*matrix))


def two_group_orbits(layer=2):
    counts = [c for c in product(range(3), repeat=4) if sum(c) == 2]
    return sorted(a + b for a in counts for b in counts
                  if a[2] + a[3] + b[2] + b[3] == layer)


def solve(matrix, right):
    a = [[F(value) for value in row] + [F(value)] for row, value in zip(matrix, right)]
    for col in range(len(a)):
        pivot = next(i for i in range(col, len(a)) if a[i][col])
        a[col], a[pivot] = a[pivot], a[col]
        scale_value = a[col][col]
        a[col] = [value / scale_value for value in a[col]]
        for i in range(len(a)):
            if i != col:
                factor = a[i][col]
                a[i] = [x - factor * y for x, y in zip(a[i], a[col])]
    return [row[-1] for row in a]


def verify_energy_improvement(weights, populations, charges):
    physical = [2 * value for value in populations]
    upper = two_group_orbits(3)
    assert len(upper) == 24
    upper_weights = []
    for c in upper:
        cell_count = F(4)
        for count, population in zip(c, populations):
            cell_count *= F(population ** count, factorial(count))
        assert cell_count.denominator == 1
        upper_weights.append(cell_count / 1000)
    assert sum(upper_weights) == 2
    for i in range(8):
        margin = sum(weight * c[i] for weight, c in zip(upper_weights, upper))
        assert margin == physical[i] * (F(1, 8) if i % 4 < 2 else F(3, 10))
    atoms = list(zip(COLUMNS, weights)) + list(zip(upper, upper_weights))
    matrix = [[F(4 * physical[i] if i == j else 0)
               - sum(weight * c[i] * c[j] for c, weight in atoms)
               for j in range(8)] for i in range(8)]
    right = [physical[i] * charges[i] for i in range(8)]

    def potential_and_energy(operator):
        gauged = [list(row) for row in operator]
        target = list(right)
        for index, indices in ((0, range(4)), (4, range(4, 8))):
            gauged[index] = [F(physical[j] if j in indices else 0) for j in range(8)]
            target[index] = F(0)
        potential = solve(gauged, target)
        assert all(dot(row, potential) == value for row, value in zip(operator, right))
        return potential, dot(right, potential)

    old_h, old_energy = potential_and_energy(matrix)
    difference = tuple(x - y for x, y in zip(COLUMNS[0], COLUMNS[1]))
    assert dot(difference, old_h) != 0
    epsilon = F(133, 240)
    assert weights[0] > epsilon and weights[1] > epsilon
    new_matrix = [[matrix[i][j] + epsilon * difference[i] * difference[j] / 2
                   for j in range(8)] for i in range(8)]
    _, new_energy = potential_and_energy(new_matrix)
    assert old_energy == F(3098171831808858, 811139811716027)
    assert new_energy == F(3638694639935754, 1014294927367571)
    assert new_energy < old_energy
    return {"original_energy": str(old_energy), "improved_energy": str(new_energy),
            "epsilon_removed_from_each_endpoint": str(epsilon),
            "weight_added_to_midpoint": str(2 * epsilon),
            "upper_layer_orbits": len(upper), "strict_improvement": True,
            "scope": "One feasible CR55 coupling is improved; not an exclusion of every CR55 coupling."}


def outer(a, b):
    return [[F(x) * F(y) for y in b] for x in a]


def verify_midpoint(mid, left, right):
    assert tuple(2 * x for x in mid) == tuple(x + y for x, y in zip(left, right))
    delta = tuple(x - y for x, y in zip(left, right))
    mm, ll, rr, dd = outer(mid, mid), outer(left, left), outer(right, right), outer(delta, delta)
    for i in range(8):
        for j in range(8):
            assert mm[i][j] == (ll[i][j] + rr[i][j]) / 2 - dd[i][j] / 4


def evaluate_minorant(orbits, h, lam):
    slacks = [dot(c, h) ** 2 - dot(c, lam) for c in orbits]
    assert min(slacks) >= 0
    for c in COLUMNS:
        assert dot(c, h) ** 2 == dot(c, lam)
    return slacks


def verify_cp():
    cp = json.loads(CP_SOURCE.read_text(encoding="utf-8"))
    assert (cp["m"], cp["l"], cp["r"], cp["T"], cp["k"], cp["h"]) == (9, 4, 5, 4, 2, 2)
    assert (cp["q_residue"], cp["q_period"]) == (6, 40)
    f_low = F(7 * 6 - 5, 8) % 1
    f_high = F(7 * 6 - 5, 10) % 1
    assert (f_low, f_high) == (F(5, 8), F(7, 10))
    assert (F(7 * 40, 8).denominator, F(7 * 40, 10).denominator) == (1, 1)
    populations = tuple(cp["populations"])
    assert populations == (1, 3, 2, 3, 2, 2, 1, 4)
    assert all(value > 0 for value in populations)
    assert 4 * f_low + 5 * f_high == cp["K"] == 6
    assert 4 * 5 * f_high == cp["J"] == 14
    charges = (-f_low, 1 - f_low, -f_high, 1 - f_high) * 2
    assert dot(populations[:4], charges[:4]) == dot(populations[4:], charges[4:]) == 0
    assert populations[3] == 3 and populations[7] == 4
    weights = [F(value) for value in cp["solution"]["weights"]]
    assert all(value > 0 for value in weights)
    margins = [sum((weights[j] * COLUMNS[j][i] for j in range(7)), F(0)) for i in range(8)]
    expected = [2 * populations[i] * (F(7, 8) if i % 4 < 2 else F(7, 10)) for i in range(8)]
    assert margins == expected == [F(value) for value in cp["margins"]]
    assert sum(weights) == 7
    return {"positive_weights": len(weights), "verified_layer_margins": len(margins),
            "canonical_profile": [9, 4, 5, 6, 40],
            "energy_improvement": verify_energy_improvement(weights, populations, charges),
            "scope": "CP canonical populations, margins and one feasible coupling energy comparison; no global energy optimum."}


def check():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    assert source["groups"] == [2, 2] and source["layer"] == 2
    assert source["category_order"] == ["L0", "L1", "H0", "H1"]
    assert tuple(map(tuple, source["columns"])) == COLUMNS
    assert tuple(source["direction"]) == DIRECTION
    orbits = two_group_orbits()
    assert len(orbits) == source["orbit_count"] == 34
    assert set(COLUMNS).issubset(orbits)
    assert rank(transpose(COLUMNS)) == 6
    for removed in range(7):
        assert rank(transpose([c for i, c in enumerate(COLUMNS) if i != removed])) == 6
    assert all(sum(DIRECTION[j] * COLUMNS[j][i] for j in range(7)) == 0 for i in range(8))
    moment = [[sum(DIRECTION[j] * COLUMNS[j][i] * COLUMNS[j][k] for j in range(7))
               for k in range(8)] for i in range(8)]
    assert moment == source["moment_matrix"]
    assert rank(moment) == source["moment_rank"] == 5

    majorant_pairs = (
        (0, (0, 0, 2, 0, 0, 2, 0, 0), (0, 0, 0, 2, 0, 2, 0, 0)),
        (4, (0, 2, 0, 0, 0, 0, 2, 0), (0, 2, 0, 0, 0, 0, 0, 2)),
        (6, (2, 0, 0, 0, 0, 0, 2, 0), (0, 2, 0, 0, 0, 0, 2, 0)),
        (2, (0, 2, 0, 0, 0, 0, 2, 0), (0, 0, 0, 2, 2, 0, 0, 0)),
        (5, (2, 0, 0, 0, 0, 0, 0, 2), (0, 0, 0, 2, 0, 2, 0, 0)),
    )
    rows = []
    for index, left, right in majorant_pairs:
        assert left in orbits and right in orbits
        verify_midpoint(COLUMNS[index], left, right)
        rows.append(tuple(x - y for x, y in zip(left, right)))
    gauges = (
        (1, 1, 1, 1, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, 1, 1, 1),
        (0, 0, 1, 1, 0, 0, 1, 1),
    )
    assert rank(rows) == 5 and rank(gauges) == 3
    assert all(dot(row, gauge) == 0 for row in rows for gauge in gauges)

    h = (0, 0, 1, 0, 0, 0, 0, 0)
    slacks = evaluate_minorant(orbits, h, h)
    useful_h = tuple(F(value, 8) for value in (-1, -1, 5, -3, 1, 1, -1, -1))
    useful_lambda = (F(1, 16),) * 8
    assert all(dot(useful_h, gauge) == 0 for gauge in gauges)
    assert dot(useful_h, useful_h) > 0
    assert evaluate_minorant(orbits, useful_h, useful_lambda) == slacks
    assert slacks.count(F(0)) == 31
    assert sorted(value for value in slacks if value) == [F(2)] * 3
    cp_h = tuple(F(value, 45) for value in (-5, -5, 31, -14, 5, 5, -4, -4))
    cp_lambda = tuple(F(value, 25) for value in (1, 1, 6, 1, 1, 1, 1, 1))
    populations = (1, 3, 2, 3, 2, 2, 1, 4)
    physical_weights = tuple(2 * value for value in populations)
    type_direction = (-5, -5, 4, 4, -5, -5, 4, 4)
    assert all(dot(tuple(physical_weights[i] * cp_h[i] for i in range(8)), gauge) == 0
               for gauge in gauges[:2])
    assert dot(tuple(physical_weights[i] * cp_h[i] for i in range(8)), type_direction) == 0
    assert cp_h[2] - cp_h[3] == 1
    assert evaluate_minorant(orbits, cp_h, cp_lambda) == slacks

    forced = tuple((x + y) // 2 for x, y in zip(COLUMNS[0], COLUMNS[1]))
    assert forced == (0, 0, 1, 1, 1, 1, 0, 0)
    assert forced in orbits and forced not in COLUMNS
    verify_midpoint(forced, COLUMNS[0], COLUMNS[1])
    difference = tuple(x - y for x, y in zip(COLUMNS[0], COLUMNS[1]))
    assert difference == (0, 0, 0, 0, -2, 2, 0, 0)
    pairs = []
    for i, j in combinations(range(7), 2):
        total = tuple(x + y for x, y in zip(COLUMNS[i], COLUMNS[j]))
        if all(value % 2 == 0 for value in total):
            mid = tuple(value // 2 for value in total)
            assert mid in orbits
            pairs.append({"pair": [i, j], "midpoint": list(mid), "outside_seven": mid not in COLUMNS})
    assert pairs == [{"pair": [0, 1], "midpoint": list(forced), "outside_seven": True}]

    selected = (1, 2, 3, 7)
    compressed = [[moment[i][j] for j in selected] for i in selected]
    assert compressed == [[-4, 0, 2, 4], [0, 0, 0, 0], [2, 0, 0, -2], [4, 0, -2, 8]]
    minor = [[moment[i][j] for j in (1, 3, 7)] for i in (1, 3, 7)]
    assert determinant(minor) == -48 and rank(compressed) == 3
    assert rank([[moment[i][j] for j in selected] for i in range(8)]) == 4
    v = (F(1), F(0), F(-1, 2), F(-1))
    decomposition = outer(v, v)
    for i in range(4):
        for j in range(4):
            expected = -4 * decomposition[i][j]
            if i == j == 2:
                expected += 1
            if i == j == 3:
                expected += 12
            assert compressed[i][j] == expected

    return {
        "status": "PASS",
        "scope": "Exact finite exposure identities and counterexample; no universal degree or energy theorem.",
        "orbits": len(orbits),
        "circuit_columns": len(COLUMNS),
        "column_rank": 6,
        "full_moment_rank": 5,
        "majorant": {"midpoints": 5, "constraint_rank": 5, "gauge_kernel_dimension": 3,
                      "scope": "All seven tight under a global majorant implies pure gauge."},
        "cs_minorant_counterexample": {
            "h": list(h), "lambda": list(h),
            "useful_h_equal_populations": [str(value) for value in useful_h],
            "useful_lambda": [str(value) for value in useful_lambda],
            "useful_h_cp_populations": [str(value) for value in cp_h],
            "useful_lambda_cp_populations": [str(value) for value in cp_lambda],
            "tight_orbits": 31,
            "strict_orbits": [{"column": list(c), "slack": str(s)} for c, s in zip(orbits, slacks) if s],
            "all_seven_tight": True,
            "useful_nonzero": True,
        },
        "forced_eighth_orbit": list(forced),
        "integer_midpoints_of_original_pairs": pairs,
        "compressed_moment": {"indices": list(selected), "matrix": compressed, "rank": 3,
                              "minor_indices": [1, 3, 7], "minor_determinant": -48,
                              "full_image_rank_on_same_domain": 4,
                              "scope": "Compression after BL0=BL1 and gauge quotient only."},
        "cp_certificate": verify_cp(),
        "excluded_claims": [
            "The CS minorant is a majorant.",
            "All seven tight implies zero useful potential for a CS minorant.",
            "The exact tight set can consist of these seven columns alone.",
            "Compression rank3 is the rank of the unrestricted moment operator."
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("verification.json"))
    args = parser.parse_args()
    started = time.perf_counter()
    result = check()
    result["elapsed_seconds"] = time.perf_counter() - started
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "orbits": result["orbits"],
                      "tight_counterexample": 31, "forced_extra_orbit": result["forced_eighth_orbit"],
                      "compression_rank": 3, "full_image_rank": 4,
                      "elapsed_seconds": result["elapsed_seconds"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
