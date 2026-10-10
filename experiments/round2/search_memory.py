"""Bounded stdlib discovery search; no claim of global optimality from this run.

All models are time-dependent HMMs with two states and three outputs. The
initial state is 0, and each kernel jointly emits a symbol and updates the
state. There is a singleton action alphabet, hence no feedback distinction.
The objective is overlap with the uniform ternary diagonal, sum min(1/3,q_iii).
Full-row updates solve a concave piecewise-linear subproblem by fractional
knapsack. Alternating them is NONCONVEX optimization and can stop suboptimally.
"""

import argparse
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
import math
from pathlib import Path
import platform
import random
import time

try:
    from .models import diagonal_source, serialize, switching_family, to_transducer
except ImportError:  # Direct script invocation.
    from models import diagonal_source, serialize, switching_family, to_transducer


def diagonal_probabilities(layers):
    answers = []
    for y in range(3):
        masses = [1, 0]
        for layer in layers:
            masses = [sum(masses[s] * layer[s][y][nxt] for s in range(2)) for nxt in range(2)]
        answers.append(sum(masses))
    return answers


def overlap(layers):
    return sum(min(1 / 3, p) for p in diagonal_probabilities(layers))


def random_model(horizon, rng):
    layers = []
    for _ in range(horizon):
        layer = []
        for _ in range(2):
            weights = [rng.expovariate(1) for _ in range(6)]
            total = sum(weights)
            weights = [weight / total for weight in weights]
            layer.append([weights[i:i + 2] for i in (0, 2, 4)])
        layers.append(layer)
    return layers


def improve_row(layers, t, s, rng):
    row = layers[t][s]
    gains, residuals = [], []
    for y in range(3):
        masses = [1.0, 0.0]
        for layer in layers[:t]:
            masses = [sum(masses[h] * layer[h][y][nxt] for h in range(2)) for nxt in range(2)]
        suffix = [1.0, 1.0]
        for layer in reversed(layers[t + 1:]):
            suffix = [sum(layer[h][y][nxt] * suffix[nxt] for nxt in range(2)) for h in range(2)]
        current = sum(masses[h] * layers[t][h][y][nxt] * suffix[nxt]
                      for h in range(2) for nxt in range(2))
        excluding_row = current - masses[s] * sum(row[y][nxt] * suffix[nxt] for nxt in range(2))
        destination = max(range(2), key=lambda nxt: (suffix[nxt], rng.random()))
        gains.append((masses[s] * suffix[destination], y, destination))
        residuals.append(max(0.0, 1 / 3 - excluding_row))
    gains.sort(key=lambda value: (value[0], rng.random()), reverse=True)
    if gains[0][0] < 1e-15:
        return
    replacement = [[0.0, 0.0] for _ in range(3)]
    remaining = 1.0
    for coefficient, y, nxt in gains:
        if coefficient <= 1e-15:
            continue
        mass = min(remaining, residuals[y] / coefficient)
        replacement[y][nxt] += mass
        remaining -= mass
    replacement[gains[0][1]][gains[0][2]] += remaining
    layers[t][s] = replacement


def optimize_rows(layers, rng, deadline, passes=40):
    best = overlap(layers)
    for _ in range(passes):
        if time.monotonic() >= deadline:
            break
        rows = [(t, s) for t in range(len(layers)) for s in range(2)]
        rng.shuffle(rows)
        old = best
        for t, s in rows:
            saved = layers[t][s]
            improve_row(layers, t, s, rng)
            updated = overlap(layers)
            if updated + 1e-13 < best:
                layers[t][s] = saved
            else:
                best = updated
        if best <= old + 1e-12:
            break
    return best


def rationalize(layers, denominator=100_000_000):
    """Round each row to exact denominator counts, preserving normalization."""
    answer = []
    for layer in layers:
        exact_layer = []
        for row in layer:
            flat = [max(0.0, p) for outcome in row for p in outcome]
            total = sum(flat)
            scaled = [p / total * denominator for p in flat]
            counts = [int(p) for p in scaled]
            remainders = sorted(range(6), key=lambda i: scaled[i] - counts[i], reverse=True)
            for i in remainders[:denominator - sum(counts)]:
                counts[i] += 1
            assert sum(counts) == denominator
            exact_layer.append([[F(counts[2*y + nxt], denominator) for nxt in range(2)] for y in range(3)])
        answer.append(exact_layer)
    return answer


def seeded_model(horizon):
    if horizon == 3:
        return [[[[float(p) for p in outcome] for outcome in row] for row in layer]
                for layer in switching_family(F(33, 43))]
    p = 2 ** -0.5
    first = [[2 / 3 * p, 0.0], [2 / 3 * (1 - p), 0.0], [0.0, 1 / 3]]
    last0 = [[p, 0.0], [1 - p, 0.0], [0.0, 0.0]]
    last1 = [[0.0, 0.0], [0.0, 0.0], [1.0, 0.0]]
    return [[deepcopy(first), deepcopy(first)], [last0, last1]]


def run(horizon, seconds, restarts, seed):
    from finite_causal import adaptive_distance
    rng = random.Random(seed)
    start = time.monotonic()
    deadline = start + seconds
    best_model = seeded_model(horizon)
    best = overlap(best_model)
    history = [{"restart": -1, "overlap": best, "kind": "analytical_seed"}]
    completed = 0
    for restart in range(restarts):
        if time.monotonic() >= deadline:
            break
        candidate = random_model(horizon, rng)
        if restart % 2:
            scale = 10 ** rng.uniform(-4, 0)
            candidate = [[[[scale * p + (1 - scale) * best_model[t][s][y][nxt]
                            for nxt, p in enumerate(outcome)] for y, outcome in enumerate(row)]
                          for s, row in enumerate(layer)] for t, layer in enumerate(candidate)]
        value = optimize_rows(candidate, rng, deadline)
        completed += 1
        if value > best + 1e-12:
            best, best_model = value, deepcopy(candidate)
            history.append({"restart": restart, "overlap": best, "kind": "coordinate_search"})
    exact = rationalize(best_model)
    verification = adaptive_distance(diagonal_source(horizon), to_transducer(exact))
    return {"horizon": horizon, "seed": seed, "seconds_budget": seconds,
            "restart_budget": restarts, "completed_restarts": completed,
            "elapsed_seconds": time.monotonic() - start,
            "best_discovery_overlap": best, "exact_error": str(verification.distance),
            "exact_diagonals": list(map(str, diagonal_probabilities(exact))),
            "rational_kernels": serialize(exact), "improvements": history,
            "static_class_error_formula": "(2/3)*(1/2-(1-2^(-1/T))^T)",
            "scope": "finite heuristic search; no optimum or impossibility follows"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=float, default=20)
    parser.add_argument("--restarts", type=int, default=1000)
    args = parser.parse_args()
    assert 0 < args.seconds < 240 and 0 < args.restarts <= 100_000
    results = [run(t, args.seconds, args.restarts, 20261010 + t) for t in (2, 3)]
    output = {"python": platform.python_version(), "workers": 1, "numpy": False, "scipy": False,
              "command": f"PYTHONPATH=src python3 experiments/round2/search_memory.py --seconds {args.seconds:g} --restarts {args.restarts}",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(), "results": results}
    Path(__file__).with_name("search_results.json").write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    print(json.dumps([{key: value for key, value in result.items() if key not in ("rational_kernels", "improvements")}
                      for result in results], indent=2))
