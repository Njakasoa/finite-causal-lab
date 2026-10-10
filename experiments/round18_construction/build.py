"""Exact ternary/four-round witnesses; standard library only, one process."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import lcm
from pathlib import Path
import signal
import sys


CELLS = tuple(product(range(3), repeat=4))
LOWER_DEGREES = ((F(3, 4), F(3, 4), F(1, 2)),) * 4
UPPER_DEGREES = ((F(1, 4), F(1, 4), F(1, 2)),) * 4
EIGENVALUE = F(15, 4)
C = F(4, 15)
PERIOD = 4


def degrees(tensor, layer=None):
    return tuple(tuple(sum(weight for cell, weight in tensor.items()
                           if cell[mode] == state
                           and (layer is None or cell.count(2) == layer))
                       for state in range(3)) for mode in range(4))


def layer_masses(tensor):
    return tuple(sum(weight for cell, weight in tensor.items()
                     if cell.count(2) == layer) for layer in (1, 2))


def profile(residue):
    if residue == 1:
        return ((F(0),) * 3,) * 4
    if residue == 3:
        return ((F(1, 2), F(-1, 2), F(0)),) * 4
    even = ((F(-1, 4), F(-1, 4), F(1, 2)),) * 2 + (
        (F(3, 4), F(-1, 4), F(-1, 2)),) * 2
    return even if residue == 0 else tuple(tuple(-x for x in row) for row in even)


def check_calendar(tensor, q, expected_profile):
    assert all(type(weight) is int and weight > 0 for weight in tensor.values())
    assert all(cell in CELLS and cell.count(2) in (1, 2) for cell in tensor)
    assert layer_masses(tensor) == (2 * q - 2, q + 3)
    assert degrees(tensor) == ((q, q, q + 1),) * 4
    lower = degrees(tensor, 1)
    gh = (F(3 * (q - 1), 4), F(3 * (q - 1), 4), F(q - 1, 2))
    assert tuple(tuple(lower[t][i] - gh[i] for i in range(3))
                 for t in range(4)) == expected_profile


def assign_low_states(high_sets, zero_degrees):
    """Columns with prescribed highs; low-state assignments are modewise."""
    columns = [[2 if mode in high else 1 for mode in range(4)] for high in high_sets]
    for mode, target in enumerate(zero_degrees):
        slots = [index for index, cell in enumerate(columns) if cell[mode] != 2]
        assert 0 <= target <= len(slots)
        for index in slots[:target]:
            columns[index][mode] = 0
    return Counter(map(tuple, columns))


def seed(q):
    high_sets = {
        1: ((), ((0, 1), (1, 2), (2, 3), (0, 3))),
        2: (((2,), (3,)), ((0, 1), (0, 1), (0, 2), (1, 3), (2, 3))),
        3: (((0,), (1,), (2,), (3,)),
            ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))),
        4: (((0,), (0,), (1,), (1,), (2,), (3,)),
            ((0, 2), (0, 2), (0, 3), (1, 2), (1, 3), (1, 3), (2, 3))),
    }[q]
    expected = profile(q % 4)
    gh_zero = F(3 * (q - 1), 4)
    lower_zero = tuple(gh_zero + expected[t][0] for t in range(4))
    assert all(x.denominator == 1 for x in lower_zero)
    lower = assign_low_states(high_sets[0], tuple(map(int, lower_zero)))
    upper = assign_low_states(high_sets[1], tuple(q - int(x) for x in lower_zero))
    result = lower + upper
    check_calendar(result, q, expected)
    return result, high_sets


def increment():
    lower_highs = tuple((mode,) for mode in range(4) for _ in range(2))
    upper_highs = ((0, 1), (1, 2), (2, 3), (0, 3))
    result = assign_low_states(lower_highs, (3,) * 4) + assign_low_states(upper_highs, (1,) * 4)
    assert degrees(result) == ((4, 4, 4),) * 4
    assert degrees(result, 1) == ((3, 3, 2),) * 4
    assert degrees(result, 2) == ((1, 1, 2),) * 4
    assert layer_masses(result) == (8, 4)
    return result


def symmetric_limit():
    return {cell: F(1, 16) if cell.count(2) == 1 else F(1, 24)
            for cell in CELLS if cell.count(2) in (1, 2)}


def optimal_limit(residue):
    delta = profile(residue)
    if residue == 3:
        result = {}
        for layer, mass, absolute_sum in ((1, F(2), F(1, 2)), (2, F(1), F(0))):
            cells = [cell for cell in CELLS if cell.count(2) == layer
                     and abs(sum(delta[t][cell[t]] for t in range(4))) == absolute_sum]
            result.update({cell: mass / len(cells) for cell in cells})
        return result
    assert residue in (0, 2)
    masses = {1: {(0, 1): F(1), (1, 0): F(1, 2), (1, 1): F(1, 2)},
              2: {(1, 0): F(1, 2), (1, 1): F(1, 2)}}
    result = {}
    for layer, orbits in masses.items():
        for orbit, mass in orbits.items():
            cells = [cell for cell in CELLS if cell.count(2) == layer
                     and (cell[:2].count(2), cell[2:].count(0)) == orbit]
            result.update({cell: mass / len(cells) for cell in cells})
    return result


def laplacian_action(tensor, vector):
    return tuple(tuple(sum(weight * (4 * vector[t][i]
                                      - sum(vector[s][cell[s]] for s in range(4)))
                           for cell, weight in tensor.items() if cell[t] == i)
                       for i in range(3)) for t in range(4))


def components(tensor):
    remaining = set(range(12))
    result = []
    while remaining:
        component = {min(remaining)}
        while True:
            extended = component | {3 * t + cell[t] for cell in tensor
                                    if any(3 * s + cell[s] in component for s in range(4))
                                    for t in range(4)}
            if extended == component:
                break
            component = extended
        result.append(sorted(component))
        remaining -= component
    return result


def encode(tensor):
    return [{"cell": list(cell), "weight": str(weight)} for cell, weight in sorted(tensor.items())]


def encode_matrix(matrix):
    return [[str(x) for x in row] for row in matrix]


def run():
    base = symmetric_limit()
    step = increment()
    assert degrees(base, 1) == LOWER_DEGREES
    assert degrees(base, 2) == UPPER_DEGREES
    seeds = []
    for q in (1, 2, 3, 4):
        tensor, high_sets = seed(q)
        for j in (0, 1, 2, 10, 1000):
            grown = Counter(tensor)
            for cell, weight in step.items():
                grown[cell] += j * weight
            grown = {cell: weight for cell, weight in grown.items() if weight}
            check_calendar(grown, q + 4 * j, profile(q % 4))
        seeds.append({"residue": q % 4, "q": q, "profile": encode_matrix(profile(q % 4)),
                      "lower_high_columns": [list(x) for x in high_sets[0]],
                      "upper_high_columns": [list(x) for x in high_sets[1]],
                      "cells": encode(tensor), "lower_degrees": encode_matrix(degrees(tensor, 1)),
                      "upper_degrees": encode_matrix(degrees(tensor, 2))})
    limits = []
    regularized = []
    recovery_checks = 0
    for residue in (0, 2, 3):
        tensor = optimal_limit(residue)
        delta = profile(residue)
        assert degrees(tensor, 1) == LOWER_DEGREES
        assert degrees(tensor, 2) == UPPER_DEGREES
        action = laplacian_action(tensor, delta)
        assert action == tuple(tuple(EIGENVALUE * x for x in row) for row in delta)
        norm_squared = sum(x * x for row in delta for x in row)
        phi = C * C * norm_squared / (6 * EIGENVALUE)
        laws = []
        for layer in (1, 2):
            law = Counter()
            for cell, weight in tensor.items():
                if cell.count(2) == layer:
                    law[sum(delta[t][cell[t]] for t in range(4))] += weight
            laws.append({str(x): str(weight) for x, weight in sorted(law.items())})
        limits.append({"residue": residue, "cells": encode(tensor), "profile": encode_matrix(delta),
                       "norm_squared": str(norm_squared), "eigenvalue": str(EIGENVALUE),
                       "laplacian_profile": encode_matrix(action), "phi": str(phi),
                       "layer_sum_laws": laws, "graph_components": components(tensor)})
        for epsilon in (F(1, 2), F(1, 5), F(1, 17)):
            mixed = {cell: (1 - epsilon) * tensor.get(cell, F(0)) + epsilon * weight
                     for cell, weight in base.items()}
            denominator = lcm(4, *(weight.denominator for weight in mixed.values()))
            block = {cell: int(denominator * weight) for cell, weight in mixed.items()}
            assert all(weight > 0 for weight in block.values())
            assert degrees(block, 1) == tuple(tuple(denominator * x for x in row) for row in LOWER_DEGREES)
            assert degrees(block, 2) == tuple(tuple(denominator * x for x in row) for row in UPPER_DEGREES)
            q0 = residue if residue else 4
            original, _ = seed(q0)
            for t in range(denominator // 4):
                for j in (0, 1, 3):
                    grown = Counter(original)
                    for cell, weight in step.items():
                        grown[cell] += t * weight
                    for cell, weight in block.items():
                        grown[cell] += j * weight
                    check_calendar({cell: weight for cell, weight in grown.items() if weight},
                                   q0 + 4 * t + denominator * j, delta)
                    recovery_checks += 1
            regularized.append({"residue": residue, "epsilon": str(epsilon),
                                "denominator": denominator, "cells": encode(mixed),
                                "tested_remainders": denominator // 4, "tested_blocks": [0, 1, 3]})
    return {"schema": 1, "parameters": {"m": 3, "T": 4, "r": 1, "period": 4},
            "scope": "exact finite witnesses; asymptotic recovery uses the analytic proof",
            "processes": 1, "time_limit_seconds": 590, "c": str(C),
            "seeds": seeds, "increment": encode(step), "symmetric_limit": encode(base),
            "limits": limits, "regularized": regularized,
            "recovery_calendar_checks": recovery_checks,
            "finite_q_optimality_claimed": False, "compiled_formalization": False}


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("590 seconds")))
    signal.alarm(590)
    result = run()
    with Path(sys.argv[1]).open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"seeds": len(result["seeds"]), "limit_witnesses": len(result["limits"]),
                      "regularized_witnesses": len(result["regularized"]),
                      "recovery_calendar_checks": result["recovery_calendar_checks"],
                      "constants": {str(row["residue"]): row["phi"] for row in result["limits"]}},
                     indent=2, sort_keys=True))
