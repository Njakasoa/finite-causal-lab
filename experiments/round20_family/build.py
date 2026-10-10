"""Deterministic exact witnesses for the forced-covariance family.

The analytic universal claim is in proofs/forced_covariance_family.md.
This builder supplies finite rational and integer checks only.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import argparse
import json
import signal


def encoded_cells(pattern_counts, degrees, low_count):
    columns = []
    patterns = []
    for pattern, count in pattern_counts:
        patterns.extend([pattern] * count)
        columns.extend([[None, None, None] for _ in range(count)])
    for mode in range(3):
        for high in (False, True):
            positions = [i for i, pattern in enumerate(patterns) if pattern[mode] == high]
            labels = [label for label, count in enumerate(degrees[mode])
                      if (label >= low_count) == high for _ in range(count)]
            assert len(labels) == len(positions)
            for position, label in zip(positions, labels):
                columns[position][mode] = label
    counts = Counter(map(tuple, columns))
    return [[list(cell), count] for cell, count in sorted(counts.items())]


def family_case(r):
    assert r >= 2 and r % 2 == 0
    l = r + 1
    m = 2 * r + 1
    p = r // 2
    q = 1 + 3 * p
    divisor = gcd(r + 2, 6)
    period = 3 * r * l // divisor
    f_low, f_high = F(1, 3 * l), F(2, 3 * r)
    u_low, u_high = F(2 * (r + 2), 3 * l), F(r + 2, 3 * r)
    omega = {1: 2 * f_low + f_high, 2: f_low + 2 * f_high}
    norm = 3 - f_low - 2 * f_high
    variance = sum(mass * omega[layer] * (1 - omega[layer])
                   for layer, mass in [(1, r + 2), (2, r - 1)])
    forced = u_low * (1 - omega[1]) + (1 - u_low) * (1 - omega[2])
    kappa = variance / norm * (1 - f_low) - forced
    profile_a = [-f_low] * r + [1 - f_low] + [-f_high] * r
    profile_b = [-f_low] * l + [-f_high] * (r - 1) + [1 - f_high]
    seed_degrees_1 = [
        [l] * r + [l + 1] + [p + 1] * r,
        [l] * l + [p + 1] * (r - 1) + [p + 2],
        [l] * l + [p + 1] * (r - 1) + [p + 2],
    ]
    seed_degrees_2 = [
        [p] * r + [p - 1] + [l] * r,
        [p] * l + [l] * (r - 1) + [l - 1],
        [p] * l + [l] * (r - 1) + [l - 1],
    ]
    high_a = r * (p + 1)
    pair = r * l // 2
    seed = {
        "1": encoded_cells([((True, False, False), high_a),
                            ((False, True, False), high_a + 1),
                            ((False, False, True), high_a + 1)], seed_degrees_1, l),
        "2": encoded_cells([((True, True, False), pair),
                            ((True, False, True), pair),
                            ((False, True, True), pair - 1)], seed_degrees_2, l),
    }
    increment_degrees_1 = [[int(period * u_low)] * l + [int(period * u_high)] * r for _ in range(3)]
    increment_degrees_2 = [[int(period * (1 - u_low))] * l + [int(period * (1 - u_high))] * r for _ in range(3)]
    singletons = period * (r + 2) // 3
    pair_increment = period * (r - 1) // 3
    increment = {
        "1": encoded_cells([((True, False, False), singletons),
                            ((False, True, False), singletons),
                            ((False, False, True), singletons)], increment_degrees_1, l),
        "2": encoded_cells([((True, True, False), pair_increment),
                            ((True, False, True), pair_increment),
                            ((False, True, True), pair_increment)], increment_degrees_2, l),
    }
    face_rows = [
        (2, 2, [0, 2], F(4 * (r - 1), 3 * r)),
        (2, 2, [0, 1], F(2 * (r - 2) * (r - 1), 3 * r)),
        (1, 2, [0, 0], F(r + 2, 3)),
        (2, 1, [1, 1], F(r - 1, 3 * l)),
        (1, 1, [0, 1], F(2 * (r + 2), 3 * l)),
        (2, 0, [1, 1], F(r * (r - 1), 3 * l)),
        (1, 0, [0, 2], F(2 * (r + 2), 3 * r)),
        (1, 0, [0, 1], F(2 * (r + 2) * (r * r - r - 1), 3 * r * l)),
    ]
    return {
        "m": m, "T": 3, "r": r, "q0": q, "period": period,
        "f_low": str(f_low), "f_high": str(f_high),
        "u_low": str(u_low), "u_high": str(u_high),
        "omega": {str(key): str(value) for key, value in omega.items()},
        "N": str(norm), "D": str(variance), "R0": str(forced), "kappa": str(kappa),
        "c": str(F(3 * r * l, 2 * m * m)),
        "profile": [list(map(str, profile)) for profile in [profile_a, profile_b, profile_b]],
        "face_orbits": [{"layer": layer, "a_category": a, "bc_categories": bc, "mass": str(mass)}
                        for layer, a, bc, mass in face_rows],
        "seed": seed, "increment": increment,
    }


def negative_control():
    # A marked low label in every mode: forcing occurs, but its defect is zero.
    cells = []
    for cell in product(range(5), repeat=3):
        layer = sum(label >= 3 for label in cell)
        marked = sum(label == 2 for label in cell)
        if (layer, marked) not in {(1, 0), (1, 1), (2, 0), (2, 1)}:
            continue
        weight = {(1, 0): F(1, 18), (1, 1): F(1, 9),
                  (2, 0): F(1, 36), (2, 1): F(1, 36)}[layer, marked]
        cells.append([list(cell), str(weight)])
    return {"m": 5, "T": 3, "r": 2, "q": 2, "period": 9,
            "profile": [["-1/3", "-1/3", "2/3", "0", "0"] for _ in range(3)],
            "N": "2", "D": "10/9", "kappa": "0", "face_cells": cells}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    document = {
        "schema": "forced_covariance_family_v1",
        "proof": "proofs/forced_covariance_family.md",
        "status": "finite_exact_checks_of_an_analytic_family_no_novelty_claim",
        "contract": {"shared_encoder": True, "shared_transducer": True,
                     "all_preparations": True, "all_adaptive_policies": True,
                     "action_before_observation": True, "external_clock": True,
                     "persistent_external_seed": False},
        "cases": [family_case(r) for r in [2, 4, 6, 8, 10, 12, 14, 20]],
        "negative_control": negative_control(),
        "arithmetic_exclusions": [{"r": r, "l": r + 1,
                                    "reason": "2a cannot be congruent to 1 modulo the even number 3l"}
                                   for r in [1, 3, 5, 7]],
    }
    with args.output.open("x") as output:
        output.write(json.dumps(document, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("590 seconds")))
    signal.alarm(590)
    main()
