"""Bounded generic HMM search versus explicit balanced-star feasible models.

Stdlib, fixed seeds, one process. These numerical searches cannot establish
global optimality; exact outputs certify feasible-model errors and comparisons.
"""

import argparse
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import platform
import random
import time


def diagonals(layers):
    m, n = len(layers[0]), len(layers[0][0])
    results = []
    for y in range(n):
        masses = [1] + [0] * (m - 1)
        for layer in layers:
            masses = [sum(masses[s] * layer[s][y][nxt] for s in range(m)) for nxt in range(m)]
        results.append(sum(masses))
    return results


def overlap(layers):
    return sum(min(1 / len(layers[0][0]), p) for p in diagonals(layers))


def balanced_parameters(m, horizon):
    counts = [(horizon - 1) // m + int(j < (horizon - 1) % m) for j in range(m)]

    def biases(rare):
        values = []
        for r in counts:
            lo, hi = 0.0, 1.0
            for _ in range(55):
                mid = (lo + hi) / 2
                if (m + 1) * rare * mid ** (r + 1) + mid - 1 < 0:
                    lo = mid
                else:
                    hi = mid
            values.append((lo + hi) / 2)
        return values

    lo, hi = 0.0, 1 / (m + 1)
    for _ in range(65):
        rare = (lo + hi) / 2
        ps = biases(rare)
        remaining = 1 - sum(1 / ((m + 1) * p ** r) for p, r in zip(ps, counts))
        if remaining > rare:
            lo = rare
        else:
            hi = rare
    ps = [F(round(p * 100_000_000), 100_000_000) for p in biases((lo + hi) / 2)]
    return counts, ps


def star_model(m, horizon, counts=None, ps=None):
    if counts is None:
        counts, ps = balanced_parameters(m, horizon)
    n = m + 1
    schedule = [j + 1 for j, count in enumerate(counts) for _ in range(count)]
    masses = [1 / (n * p ** r) for p, r in zip(ps, counts)]
    masses = [1 - sum(masses)] + masses
    if min(masses) < 0:
        raise ValueError("negative star initialization")

    def block(symbol, pair):
        if symbol in (0, pair):
            return 0
        return 1 + [label for label in range(1, n) if label != pair].index(symbol)

    first = [[F(0) for _ in range(m)] for _ in range(n)]
    for y, mass in enumerate(masses):
        first[y][block(y, schedule[0])] = mass
    layers = [[deepcopy(first) for _ in range(m)]]
    for t in range(1, horizon):
        previous_pair = schedule[t - 1]
        layer = []
        for state in range(m):
            row = [[F(0) for _ in range(m)] for _ in range(n)]
            if state == 0:
                emissions = {0: 1 - ps[previous_pair - 1], previous_pair: ps[previous_pair - 1]}
            else:
                symbol = [label for label in range(1, n) if label != previous_pair][state - 1]
                emissions = {symbol: F(1)}
            for y, probability in emissions.items():
                nxt = 0 if t == horizon - 1 else block(y, schedule[t])
                row[y][nxt] = probability
            layer.append(row)
        layers.append(layer)
    return layers, counts, ps, schedule


def random_model(m, horizon, rng):
    n = m + 1
    layers = []
    for _ in range(horizon):
        layer = []
        for _ in range(m):
            weights = [rng.expovariate(1) for _ in range(n * m)]
            total = sum(weights)
            layer.append([[weights[y*m + s] / total for s in range(m)] for y in range(n)])
        layers.append(layer)
    return layers


def improve(layers, rng, deadline, passes=30):
    m, n = len(layers[0]), len(layers[0][0])
    best = overlap(layers)
    for _ in range(passes):
        if time.monotonic() > deadline:
            break
        before = best
        coordinates = [(t, state) for t in range(len(layers)) for state in range(m)]
        rng.shuffle(coordinates)
        for t, state in coordinates:
            saved = layers[t][state]
            choices = []
            for y in range(n):
                prefix = [1.0] + [0.0] * (m - 1)
                for layer in layers[:t]:
                    prefix = [sum(prefix[s] * layer[s][y][nxt] for s in range(m)) for nxt in range(m)]
                suffix = [1.0] * m
                for layer in reversed(layers[t + 1:]):
                    suffix = [sum(layer[s][y][nxt] * suffix[nxt] for nxt in range(m)) for s in range(m)]
                outside = sum(prefix[s] * layers[t][s][y][nxt] * suffix[nxt]
                              for s in range(m) if s != state for nxt in range(m))
                nxt = max(range(m), key=lambda s: (suffix[s], rng.random()))
                choices.append((prefix[state] * suffix[nxt], max(0.0, 1 / n - outside), y, nxt))
            choices.sort(key=lambda choice: (choice[0], rng.random()), reverse=True)
            if choices[0][0] <= 1e-16:
                continue
            replacement = [[0.0] * m for _ in range(n)]
            remaining = 1.0
            for coefficient, cap, y, nxt in choices:
                if coefficient <= 1e-16:
                    continue
                mass = min(remaining, cap / coefficient)
                replacement[y][nxt] += mass
                remaining -= mass
            replacement[choices[0][2]][choices[0][3]] += remaining
            layers[t][state] = replacement
            value = overlap(layers)
            if value + 1e-14 < best:
                layers[t][state] = saved
            else:
                best = value
        if best <= before + 1e-14:
            break
    return best


def encode(layers):
    return [[[[str(p) for p in outcome] for outcome in row] for row in layer] for layer in layers]


def source_and_model(layers):
    from finite_causal import Transducer
    m, n, horizon = len(layers[0]), len(layers[0][0]), len(layers)
    row = {(s, 0): {(s, s): F(1)} for s in range(n)}
    source = Transducer.from_mapping(states=tuple(range(n)), actions=(0,), observations=tuple(range(n)),
                                     initial={s: F(1, n) for s in range(n)}, kernels=[row] * horizon)
    model = Transducer(tuple(range(m)), (0,), tuple(range(n)), (F(1),) + (F(0),) * (m - 1),
                       tuple(tuple((tuple(tuple(outcome) for outcome in row),) for row in layer)
                             for layer in layers))
    return source, model


def build_certificate():
    from finite_causal import adaptive_distance
    cases = []
    for m in (2, 3):
        for horizon in (4, 5, 7):
            layers, counts, ps, schedule = star_model(m, horizon)
            error = adaptive_distance(*source_and_model(layers)).distance
            lo, hi = F(1, 2), F(1)
            for _ in range(80):
                mid = (lo + hi) / 2
                if mid ** horizon < F(1, 2):
                    lo = mid
                else:
                    hi = mid
            static_lo = F(1, m + 1) - F(2, m + 1) * (1 - lo) ** horizon
            static_hi = F(1, m + 1) - F(2, m + 1) * (1 - hi) ** horizon
            if not error < static_lo:
                raise ValueError("star model failed the proposed strict static comparison")
            cases.append({"m": m, "n": m + 1, "horizon": horizon, "counts": counts,
                          "biases": list(map(str, ps)), "pair_schedule": schedule,
                          "kernels": encode(layers), "diagonals": list(map(str, diagonals(layers))),
                          "error": str(error), "static_alpha_lower": str(lo), "static_alpha_upper": str(hi),
                          "static_error_lower": str(static_lo), "static_error_upper": str(static_hi)})
    return {"schema": "round2-star-feasible-v1", "cases": cases,
            "scope": "exact feasible models; global optimality is not established by these computations"}


def run(m, horizon, seconds, restarts):
    rng = random.Random(20261010 + 100 * m + horizon)
    exact, counts, ps, _ = star_model(m, horizon)
    best_model = [[[[float(p) for p in outcome] for outcome in row] for row in layer] for layer in exact]
    initial, best = overlap(best_model), overlap(best_model)
    start, completed = time.monotonic(), 0
    deadline = start + seconds
    improvements = []
    best_unseeded = 0.0
    best_perturbed = 0.0
    for restart in range(restarts):
        if time.monotonic() > deadline:
            break
        candidate = random_model(m, horizon, rng)
        if restart % 2:
            scale = 10 ** rng.uniform(-5, 0)
            candidate = [[[[scale * p + (1 - scale) * best_model[t][s][y][nxt]
                            for nxt, p in enumerate(outcome)] for y, outcome in enumerate(row)]
                          for s, row in enumerate(layer)] for t, layer in enumerate(candidate)]
        value = improve(candidate, rng, deadline)
        completed += 1
        if restart % 2:
            best_perturbed = max(best_perturbed, value)
        else:
            best_unseeded = max(best_unseeded, value)
        if value > best + 1e-13:
            best, best_model = value, deepcopy(candidate)
            improvements.append({"restart": restart, "overlap": best})
    return {"m": m, "n": m + 1, "horizon": horizon, "counts": counts, "seed": 20261010 + 100*m + horizon,
            "star_overlap": initial, "best_search_overlap": best, "completed_restarts": completed,
            "restart_budget": restarts, "seconds_budget": seconds, "elapsed_seconds": time.monotonic() - start,
            "best_unseeded_restart_overlap": best_unseeded,
            "best_perturbed_restart_overlap": best_perturbed,
            "improvements": improvements, "best_float_kernels": best_model,
            "scope": "no global conclusion follows from a bounded nonconvex search"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=float, default=15)
    parser.add_argument("--restarts", type=int, default=300)
    args = parser.parse_args()
    if not 0 < args.seconds < 80 or not 0 < args.restarts <= 100_000:
        raise ValueError("finite runtime and restart budgets required")
    data = build_certificate()
    Path(__file__).with_name("star_certificates.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    results = [run(m, t, args.seconds, args.restarts) for m in (2, 3) for t in (4, 5, 7)]
    record = {"python": platform.python_version(), "workers": 1,
              "command": f"PYTHONPATH=src python3 -m experiments.round2.search_star --seconds {args.seconds:g} --restarts {args.restarts}",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(), "results": results}
    Path(__file__).with_name("star_search_results.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    print(json.dumps([{k: v for k, v in result.items() if k != "best_float_kernels"} for result in results], indent=2))
