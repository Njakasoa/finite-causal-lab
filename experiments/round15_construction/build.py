#!/usr/bin/env python3
"""Build compressed, exact certificates for the constructive EC bound.

This module is intentionally independent of the certificate checker and src.
Only the Python standard library is used.  No n-label expansion is performed.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
from itertools import product
import json
from math import comb, prod
from pathlib import Path
import signal
import time


TRIPLETS = (
    (2, 3, 1), (2, 4, 1), (2, 5, 1), (2, 6, 1), (2, 8, 1),
    (3, 2, 1), (4, 2, 2), (3, 3, 1), (3, 3, 2), (3, 4, 1),
    (4, 3, 1), (4, 4, 2), (5, 3, 2),
)
MULTIPLIERS = (1, 10)
ROOT_BITS = 80
TIME_LIMIT_SECONDS = 590
SCOPE = "eventual_layer_integer_construction"
SUCCESS_CLAIM = (
    "weighted models are feasible; the O(q^-3) statement concerns the "
    "optimized tensor norm via EC, not these fixed weights"
)
CONTRACT = {
    "common_encoder_all_preparations": True,
    "common_transducer_all_preparations_policies": True,
    "adaptive_policies_allowed": True,
    "time_external": True,
    "hidden_persistent_memory": False,
    "counted_memory": "m states before and after every emission",
    "action_order": "current action is received before output at every round",
    "action_alphabet": "integers modulo n",
    "output": "(emitted label + current action) modulo n",
    "encoder": "a label is encoded as its first cell coordinate",
    "nextstate": (
        "the next coordinate of the emitted label's cell; "
        "at the final round the current state is preserved"
    ),
    "label_intervals": (
        "cells in lexicographic order partition labels 0,...,n-1 into "
        "intervals starting at first_label with length multiplicity"
    ),
    "probability_per_label": (
        "from the matching current cell coordinate, weight/block_mass; "
        "zero from other states"
    ),
    "success_claim": SUCCESS_CLAIM,
}


def dump_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parameters(m: int, T: int, r: int) -> dict[str, int]:
    l = m - r
    k = T * r // m
    lower_size = comb(T, k) * r**k * l ** (T - k)
    upper_size = comb(T, k + 1) * r ** (k + 1) * l ** (T - k - 1)
    maximum = max(lower_size, upper_size)
    total_size = lower_size + upper_size
    vertices = m * T
    return {
        "M_k": lower_size,
        "M_k1": upper_size,
        "M": maximum,
        "R": total_size,
        "N": vertices,
        "Q": max(2 * m * T, 4 * maximum),
        "C": 64 * maximum * m**2 * vertices**2 * (vertices - 1) * total_size**2,
    }


def gh_polynomial(z: Fraction, *, l: int, r: int, T: int,
                  k: int, a: int, b: int) -> Fraction:
    return l * (k * a + (k + 1) * b * z) - r * z**T * (
        (T - k) * a + (T - k - 1) * b * z
    )


def bracket_root(*, l: int, r: int, T: int, k: int,
                 a: int, b: int) -> tuple[dict[str, object], Fraction]:
    kwargs = dict(l=l, r=r, T=T, k=k, a=a, b=b)
    lower, upper = Fraction(1), Fraction(2)
    expansions = 0
    while gh_polynomial(upper, **kwargs) >= 0:
        upper *= 2
        expansions += 1
    iterations = 0
    target_width = Fraction(1, 2**ROOT_BITS)
    while upper - lower > target_width:
        middle = (lower + upper) / 2
        sign = gh_polynomial(middle, **kwargs)
        if sign > 0:
            lower = middle
        elif sign < 0:
            upper = middle
        else:
            # Preserve strict endpoint signs even for a dyadic exact root.
            lower = (lower + middle) / 2
            upper = (middle + upper) / 2
        iterations += 1
    lower_sign = gh_polynomial(lower, **kwargs)
    upper_sign = gh_polynomial(upper, **kwargs)
    if not (lower >= 1 and lower_sign > 0 and upper_sign < 0):
        raise AssertionError("the GH root bracket does not have strict signs")
    return {
        "lower": str(lower), "upper": str(upper),
        "lower_polynomial": str(lower_sign),
        "upper_polynomial": str(upper_sign),
        "iterations": iterations, "expansions": expansions,
        "bits": ROOT_BITS,
    }, (lower + upper) / 2


def build_model(m: int, T: int, r: int, q: int) -> dict[str, object]:
    constants = parameters(m, T, r)
    l, n = m - r, m * q + r
    k = T * r // m
    a = n - (T * r * (q + 1) - k * n)
    b = n - a
    if q < constants["Q"] or k != T * r * (q + 1) // n:
        raise AssertionError("q is outside the certified stable regime")
    layer_masses = (a, b)
    sizes = (constants["M_k"], constants["M_k1"])
    floors = tuple(mass // size for mass, size in zip(layer_masses, sizes))
    remainders = tuple(mass % size for mass, size in zip(layer_masses, sizes))
    allowed = [states for states in product(range(m), repeat=T)
               if sum(state >= l for state in states) in (k, k + 1)]
    base = {
        states: floors[sum(state >= l for state in states) - k]
        for states in allowed
    }
    base_margins = [[0] * m for _ in range(T)]
    for states, multiplicity in base.items():
        for t, state in enumerate(states):
            base_margins[t][state] += multiplicity
    d_L = q - base_margins[0][0]
    d_R = q + 1 - base_margins[0][l]
    for row in base_margins:
        if any(q - row[s] != d_L for s in range(l)):
            raise AssertionError("the low residual margins are not uniform")
        if any(q + 1 - row[s] != d_R for s in range(l, m)):
            raise AssertionError("the high residual margins are not uniform")
    if min(d_L, d_R) < 0:
        raise AssertionError("a residual margin is negative")

    # The high-mode counter continues across the boundary between layers.
    cursor = 0
    high_counts, low_counts = [0] * T, [0] * T
    residual_rows = []
    residual_cells: dict[tuple[int, ...], int] = {}
    for offset, number in enumerate(remainders):
        layer = k + offset
        for _ in range(number):
            high_modes = {(cursor + j) % T for j in range(layer)}
            cursor += layer
            states = []
            for t in range(T):
                if t in high_modes:
                    state = l + high_counts[t] % r
                    high_counts[t] += 1
                else:
                    state = low_counts[t] % l
                    low_counts[t] += 1
                states.append(state)
            residual_rows.append(states)
            cell = tuple(states)
            residual_cells[cell] = residual_cells.get(cell, 0) + 1
    residual_mass = sum(remainders)
    if cursor != T * r * d_R:
        raise AssertionError("the high-mode counter has the wrong total")
    if high_counts != [r * d_R] * T or low_counts != [l * d_L] * T:
        raise AssertionError("the residual cyclic allocation has wrong margins")

    root, z = bracket_root(l=l, r=r, T=T, k=k, a=a, b=b)
    block_masses = [[Fraction(0) for _ in range(m)] for _ in range(T)]
    margins = [[0] * m for _ in range(T)]
    layer_degrees = [[[0] * m for _ in range(T)] for _ in range(2)]
    cells = []
    next_label = 0
    maximum_defect = Fraction(0)
    for states in allowed:
        layer = sum(state >= l for state in states)
        offset = layer - k
        residual_count = residual_cells.get(states, 0)
        multiplicity = base[states] + residual_count
        reference = Fraction(layer_masses[offset], sizes[offset])
        defect = multiplicity - reference
        maximum_defect = max(maximum_defect, abs(defect))
        if multiplicity == 0:
            continue
        weight = Fraction(1) if offset == 0 else z
        cells.append({
            "states": list(states), "layer": layer,
            "multiplicity": multiplicity,
            "base_multiplicity": base[states],
            "residual_multiplicity": residual_count,
            "reference_mass": str(reference), "defect": str(defect),
            "weight": str(weight), "first_label": next_label,
        })
        next_label += multiplicity
        for t, state in enumerate(states):
            margins[t][state] += multiplicity
            layer_degrees[offset][t][state] += multiplicity
            block_masses[t][state] += multiplicity * weight
    if next_label != n or margins != [[q] * l + [q + 1] * r for _ in range(T)]:
        raise AssertionError("the final tensor has the wrong mass or margins")
    if not maximum_defect <= residual_mass < constants["R"]:
        raise AssertionError("the cell defect exceeds the proved residual bound")

    collatz = [[Fraction(0) for _ in range(m)] for _ in range(T)]
    for cell in cells:
        states = cell["states"]
        weight = Fraction(cell["weight"])
        probabilities = [weight / block_masses[t][state]
                         for t, state in enumerate(states)]
        cell["probability_per_label"] = [str(value) for value in probabilities]
        cell["constant_success"] = str(prod(probabilities))
        for t, state in enumerate(states):
            exponent = cell["layer"] - T * int(state >= l)
            collatz[t][state] += cell["multiplicity"] * z**exponent

    norm_lower = (a * z**k + b * z ** (k + 1)) / (l + r * z**T)
    norm_upper = max(value for row in collatz for value in row)
    minimum_success = min(Fraction(cell["constant_success"]) for cell in cells)
    if not 0 < minimum_success <= 1 or not 0 < norm_lower <= norm_upper:
        raise AssertionError("the rational success or norm bounds are invalid")
    return {
        "id": f"m{m}_T{T}_r{r}_q{q}",
        "m": m, "T": T, "r": r, "q": q, "n": n, "l": l,
        "k": k, "a": a, "b": b, "constants": constants,
        "floors": {"k": floors[0], "k1": floors[1]},
        "residual": {
            "layer_masses": list(remainders), "deficits_low": d_L,
            "deficits_high": d_R, "rows": residual_rows,
        },
        "cells": cells, "margins": margins, "layer_degrees": layer_degrees,
        "root": root,
        "point": {"low": "1", "high": str(z),
                  "normalizer_power": str(l + r * z**T)},
        "block_masses": [[str(value) for value in row] for row in block_masses],
        "minimum_success": str(minimum_success),
        "maximum_abs_cell_defect": str(maximum_defect),
        "residual_mass": residual_mass,
        "norm_lower": str(norm_lower), "norm_upper": str(norm_upper),
        "norm_upper_by_vertex": [[str(value) for value in row] for row in collatz],
        "norm_lower_power": str(norm_lower**T),
        "ec_analytic_gap_bound": str(Fraction(constants["C"], q**3)),
    }


def build(output_dir: Path | str) -> dict[str, object]:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=False)
    started = time.perf_counter()
    models, failures, timings, cases = [], [], [], []
    interrupted = False
    for m, T, r in TRIPLETS:
        if interrupted:
            break
        threshold = parameters(m, T, r)["Q"]
        for multiplier in MULTIPLIERS:
            q = multiplier * threshold
            case = {"m": m, "T": T, "r": r, "q": q, "multiplier": multiplier}
            cases.append(case)
            case_start = time.perf_counter()
            try:
                model = build_model(m, T, r, q)
            except Exception as error:
                failures.append({"parameters": case, "error_type": type(error).__name__,
                                 "message": str(error)})
                interrupted = isinstance(error, TimeoutError)
            else:
                models.append(model)
            timings.append({"parameters": case, "seconds": time.perf_counter() - case_start})
            if interrupted:
                break
    certificate = {
        "schema_version": 1, "scope": SCOPE, "contract": CONTRACT,
        "success_claim": SUCCESS_CLAIM, "models": models,
    }
    certificate_path = output_dir / "certificate.json"
    failure_path = output_dir / "failures.json"
    dump_json(certificate_path, certificate)
    dump_json(failure_path, failures)
    builder = Path(__file__).resolve()
    manifest = {
        "schema_version": 1,
        "status": "PASS" if not failures else "FAIL",
        "scope": SCOPE,
        "parameters": {"triplets": [list(case) for case in TRIPLETS],
                       "q_multipliers": list(MULTIPLIERS), "root_bits": ROOT_BITS,
                       "time_limit_seconds": TIME_LIMIT_SECONDS,
                       "maximum_simultaneous_calculations": 1, "cases": cases},
        "counts": {"requested_models": len(cases), "built_models": len(models),
                   "failures": len(failures),
                   "compressed_cells": sum(len(model["cells"]) for model in models),
                   "represented_labels": sum(model["n"] for model in models),
                   "residual_rows": sum(model["residual_mass"] for model in models)},
        "sources": {"experiments/round15_construction/build.py": sha256(builder)},
        "archives": {path.name: {"sha256": sha256(path), "bytes": path.stat().st_size}
                     for path in (certificate_path, failure_path)},
        "timings": {"total_seconds": time.perf_counter() - started,
                    "models": timings},
        "reproduction": (
            "python3 experiments/round15_construction/build.py --output-dir NEW_DIRECTORY; "
            "certificate.json and failures.json must match byte for byte; "
            "manifest.json differs only in timings"
        ),
        "analytic_dependencies": ["proofs/general_horizon_integer_margins.md",
                                  "proofs/eventual_layer_construction.md"],
        "limitations": [SUCCESS_CLAIM,
                        "analytic proofs are not formalized or compiled by this builder",
                        "no full output words or expanded n-label kernels are enumerated"],
    }
    dump_json(output_dir / "manifest.json", manifest)
    return manifest


def _timeout(_signum: int, _frame: object) -> None:
    raise TimeoutError("the single-process 590-second limit was reached")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True,
                        help="new directory; existing paths are never overwritten")
    args = parser.parse_args()
    signal.signal(signal.SIGALRM, _timeout)
    signal.alarm(TIME_LIMIT_SECONDS)
    try:
        manifest = build(args.output_dir)
    finally:
        signal.alarm(0)
    print(json.dumps({"status": manifest["status"], **manifest["counts"]}, sort_keys=True))
    return 0 if manifest["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
