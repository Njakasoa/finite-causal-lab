#!/usr/bin/env python3
"""Exact compressed certificates for the commensurate-gap construction.

Independent of src and all checkers.  Only standard-library arithmetic is
used.  This certifies combinatorial witnesses, not an unregularized
asymptotic optimality claim for their direct integer increments.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import signal
import time


CASES = (
    (2, 4, 1), (2, 6, 1), (2, 8, 1), (2, 10, 1),
    (3, 3, 1), (3, 3, 2), (3, 9, 1), (4, 4, 1),
    (4, 4, 2), (4, 8, 1), (5, 5, 1), (5, 5, 2),
    (5, 10, 1), (6, 6, 1), (6, 3, 2), (8, 4, 2),
    (8, 4, 4), (9, 3, 3), (10, 5, 4), (12, 8, 3),
)
TIME_LIMIT_SECONDS = 590
SCOPE = "commensurate_integer_gap_construction"
CLAIM = "finite combinatorial certificates; asymptotic optimality uses CG and IV regularization"


def dump(path, document):
    path.write_text(json.dumps(document, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cells_from_rows(rows):
    counts = Counter(tuple(row) for row in rows)
    return [{"states": list(cell), "multiplicity": count}
            for cell, count in sorted(counts.items())]


def compute_margins(cells, T, m):
    margins = [[0] * m for _ in range(T)]
    for cell in cells:
        for mode, state in enumerate(cell["states"]):
            margins[mode][state] += cell["multiplicity"]
    return margins


def layer_seed(degrees, layer, high_states):
    T, m = len(degrees), len(degrees[0])
    mass = sum(degrees[0])
    if mass <= 0 or any(sum(row) != mass for row in degrees):
        raise AssertionError("layer masses must be positive and uniform by mode")
    if any(value < 0 for row in degrees for value in row):
        raise AssertionError("a requested layer degree is negative")
    high_set = set(high_states)
    high_counts = [sum(row[state] for state in high_states) for row in degrees]
    if sum(high_counts) != layer * mass or any(count > mass for count in high_counts):
        raise AssertionError("high incidence counts are not feasible")
    # Split a single continuous cyclic list into one segment per MODE.
    # A segment length <= mass never repeats a row; every row is visited
    # exactly 'layer' times in the complete list.
    high_modes_by_row = [set() for _ in range(mass)]
    cursor = 0
    for mode, count in enumerate(high_counts):
        for offset in range(count):
            high_modes_by_row[(cursor + offset) % mass].add(mode)
        cursor += count
    if any(len(modes) != layer for modes in high_modes_by_row):
        raise AssertionError("the column windows do not give constant row layers")
    rows = [[-1] * T for _ in range(mass)]
    for mode in range(T):
        high_slots = [i for i, modes in enumerate(high_modes_by_row) if mode in modes]
        low_slots = [i for i, modes in enumerate(high_modes_by_row) if mode not in modes]
        high_assignments = [state for state in range(m) if state in high_set
                            for _ in range(degrees[mode][state])]
        low_assignments = [state for state in range(m) if state not in high_set
                           for _ in range(degrees[mode][state])]
        if len(high_slots) != len(high_assignments) or len(low_slots) != len(low_assignments):
            raise AssertionError("state multiplicities do not fit the available slots")
        for row, state in zip(high_slots, high_assignments):
            rows[row][mode] = state
        for row, state in zip(low_slots, low_assignments):
            rows[row][mode] = state
    cells = cells_from_rows(rows)
    actual = compute_margins(cells, T, m)
    if actual != degrees:
        raise AssertionError("the constructed layer has different vertex degrees")
    if any(sum(state in high_set for state in cell["states"]) != layer for cell in cells):
        raise AssertionError("a seed cell belongs to the wrong high layer")
    return {"mass": mass, "cells": cells, "degrees": actual,
            "high_counts_by_mode": high_counts}


def model(m, T, r):
    if not (m >= 2 and T >= 2 and 0 < r < m and T * r % m == 0):
        raise ValueError("parameters are not in the commensurate regime")
    k = T * r // m
    rho = Fraction(k * (T - k - 1), T)
    D = rho.numerator // rho.denominator
    f = rho - D
    q0 = D + 1
    g = gcd(m, r)
    M, R = m // g, r // g
    d = T // M
    t, t0, j = m * f, M * f, T * f
    if any(value.denominator != 1 for value in (t, t0, j)):
        raise AssertionError("negative-set sizes must be integral")
    t, t0, j = map(int, (t, t0, j))
    if t0 != (-R * (k + 1)) % M or k != d * R:
        raise AssertionError("the reduced arithmetic identity failed")
    if f == 0:
        branch = "exact_f_zero"
    elif M % 2:
        branch = "odd_M"
    elif t0 % 2 == 0:
        branch = "even_M_even_t0"
    else:
        branch = "even_M_odd_t0"
    alternating = M % 2 == 0 and t0 % 2 == 1
    if alternating and d % 2:
        raise AssertionError("the alternating parity case requires even block count")
    offsets = [block % 2 if alternating else 0 for block in range(d)]
    modes = [(block, h) for block in range(d) for h in range(M)]
    high_states = [copy * M + a for copy in range(g) for a in range(R)]
    high_set = set(high_states)
    negative_states = []
    for block, h in modes:
        reduced = {(a + 2 * h + offsets[block]) % M for a in range(t0)}
        negative_states.append(sorted(copy * M + a for copy in range(g) for a in reduced))
    negative_sets = list(map(set, negative_states))
    if any(len(states) != t for states in negative_states):
        raise AssertionError("a negative-state set has the wrong size")
    intersections = [len(high_set & states) for states in negative_sets]
    if sum(intersections) != T * r * f:
        raise AssertionError("the parity construction has the wrong intersection total")

    dominant_rows = [
        [copy * M + (a + h) % M for _block, h in modes]
        for copy in range(g) for a in range(M)
    ]
    dominant_cells = cells_from_rows(dominant_rows)
    dominant_margins = compute_margins(dominant_cells, T, m)
    high_counts = [sum(state in high_set for state in cell["states"])
                   for cell in dominant_cells]
    negative_counts = [
        sum(state in negative_sets[mode] for mode, state in enumerate(cell["states"]))
        for cell in dominant_cells
    ]
    if dominant_margins != [[1] * m for _ in range(T)]:
        raise AssertionError("the dominant tensor has nonuniform margins")
    if high_counts != [k] * len(dominant_cells) or negative_counts != [j] * len(dominant_cells):
        raise AssertionError("the dominant tensor does not meet both layer constraints")

    delta = [[f - int(state in negative_sets[mode]) for state in range(m)]
             for mode in range(T)]
    lower_degrees = [[q0 - D - int(state in negative_sets[mode]) for state in range(m)]
                     for mode in range(T)]
    upper_degrees = [[D + int(state in high_set) + int(state in negative_sets[mode])
                      for state in range(m)] for mode in range(T)]
    lower = layer_seed(lower_degrees, k, high_states)
    upper = layer_seed(upper_degrees, k + 1, high_states)
    expected_lower = m * (q0 - rho)
    expected_upper = r * (T - k)
    if lower["mass"] != expected_lower or upper["mass"] != expected_upper:
        raise AssertionError("the seed layer masses differ from GH")
    if k != T * r * (q0 + 1) // (m * q0 + r):
        raise AssertionError("the compact seed is not in the stabilized regime")
    if any(lower_degrees[mode][state] + upper_degrees[mode][state]
           != q0 + int(state in high_set) for mode in range(T) for state in range(m)):
        raise AssertionError("the seed total margins are incorrect")

    laplacian_delta = [[Fraction(0) for _ in range(m)] for _ in range(T)]
    for cell in dominant_cells:
        edge_sum = sum(delta[mode][state] for mode, state in enumerate(cell["states"]))
        if edge_sum != 0:
            raise AssertionError("a dominant edge has nonzero centered degree sum")
        for mode, state in enumerate(cell["states"]):
            laplacian_delta[mode][state] += cell["multiplicity"] * (
                T * delta[mode][state] - edge_sum
            )
    if laplacian_delta != [[T * value for value in row] for row in delta]:
        raise AssertionError("the Laplacian eigenvector equation failed")
    squared_norm = sum(value * value for row in delta for value in row)
    phi = squared_norm / (2 * m * T**3)
    expected_constant = f * (1 - f) / (2 * T**2)
    if phi != expected_constant or squared_norm != T * m * f * (1 - f):
        raise AssertionError("the quadratic value differs from the predicted constant")
    return {
        "id": f"m{m}_T{T}_r{r}", "m": m, "T": T, "r": r,
        "g": g, "M": M, "R": R, "d": d, "k": k,
        "rho": str(rho), "D": D, "f": str(f), "q0": q0,
        "t": t, "t0": t0, "j": j, "parity_branch": branch,
        "offsets": offsets, "high_states": high_states,
        "negative_states": negative_states,
        "delta": [[str(value) for value in row] for row in delta],
        "dominant_cells": dominant_cells, "dominant_margins": dominant_margins,
        "dominant_high_counts": high_counts, "dominant_negative_counts": negative_counts,
        "intersections": intersections, "intersection_sum": sum(intersections),
        "lower": lower, "upper": upper,
        "laplacian_delta": [[str(value) for value in row] for row in laplacian_delta],
        "delta_squared_norm": str(squared_norm), "phi_value": str(phi),
        "predicted_gap_constant": str(expected_constant),
    }


def build(output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=False)
    started = time.perf_counter()
    models, failures, timings = [], [], []
    for m, T, r in CASES:
        case_started = time.perf_counter()
        interrupted = False
        try:
            witness = model(m, T, r)
        except Exception as error:
            failures.append({"parameters": [m, T, r], "error_type": type(error).__name__,
                             "message": str(error)})
            interrupted = isinstance(error, TimeoutError)
        else:
            models.append(witness)
        timings.append({"parameters": [m, T, r],
                        "seconds": time.perf_counter() - case_started})
        if interrupted:
            break
    certificate = {"schema_version": 1, "scope": SCOPE, "claim": CLAIM, "models": models}
    certificate_path = output_dir / "certificate.json"
    failures_path = output_dir / "failures.json"
    dump(certificate_path, certificate)
    dump(failures_path, failures)
    counts = {
        "requested_models": len(CASES), "built_models": len(models), "failures": len(failures),
        "dominant_cells": sum(len(row["dominant_cells"]) for row in models),
        "lower_cells": sum(len(row["lower"]["cells"]) for row in models),
        "upper_cells": sum(len(row["upper"]["cells"]) for row in models),
        "seed_labels": sum(row["lower"]["mass"] + row["upper"]["mass"] for row in models),
        "vertices": sum(row["m"] * row["T"] for row in models),
        "parity_branches": dict(sorted(Counter(row["parity_branch"] for row in models).items())),
    }
    manifest = {
        "schema_version": 1, "status": "PASS" if not failures and len(models) == len(CASES) else "FAIL",
        "scope": SCOPE, "parameters": [list(case) for case in CASES],
        "time_limit_seconds": TIME_LIMIT_SECONDS, "maximum_simultaneous_calculations": 1,
        "counts": counts,
        "sources": {"experiments/round16_commensurate/build.py": digest(Path(__file__).resolve())},
        "archives": {path.name: {"sha256": digest(path), "bytes": path.stat().st_size}
                     for path in (certificate_path, failures_path)},
        "timings": {"total_seconds": time.perf_counter() - started, "models": timings},
        "analytic_dependencies": [
            "proofs/general_horizon_integer_margins.md",
            "proofs/eventual_integer_structure.md",
            "proofs/integer_gap_variational_construction.md",
            "proofs/commensurate_integer_gap.md",
        ],
        "limitations": [
            CLAIM,
            "The seed and integer dominant increment alone are not claimed to attain the asymptotic constant.",
            "The theorem uses a fixed positive rational regularization before taking q to infinity.",
            "No full Laplacian matrices or probabilistic kernels are stored.",
        ],
        "reproduction": (
            "python3 experiments/round16_commensurate/build.py --output-dir NEW_DIRECTORY; "
            "certificate.json and failures.json must match byte for byte; "
            "manifest.json differs only in timings"
        ),
    }
    dump(output_dir / "manifest.json", manifest)
    return manifest


def deadline(_signum, _frame):
    raise TimeoutError("the single-process 590-second limit was reached")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True,
                        help="new directory; existing paths are never overwritten")
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, deadline)
    signal.alarm(TIME_LIMIT_SECONDS)
    try:
        manifest = build(args.output_dir)
    finally:
        signal.alarm(0)
    print(json.dumps({"status": manifest["status"], **manifest["counts"]}, sort_keys=True))
    return 0 if manifest["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

