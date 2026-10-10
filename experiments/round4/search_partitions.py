"""Bounded partition enumeration with an eliminated initial LP.

Only continuous emission optimization is heuristic. Partition orbits are
enumerated exactly, under label renaming, block renaming and time permutation;
the latter preserves diagonal products, hence this objective. No numerical
failure to improve is a proof about all kernels.
"""

import argparse
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import platform
import random
import time

try:
    from .normal_form import coefficients, encode, initial_lp, layers_from_partitions, source, to_model
except ImportError:
    from normal_form import coefficients, encode, initial_lp, layers_from_partitions, source, to_model


def partition_orbits(k, cuts):
    partitions = [(0,) + bits for bits in product((0, 1), repeat=k-1) if any(bits)]
    maps = []
    for perm in permutations(range(cuts)):
        for mask in range(2 ** cuts):
            maps.append([sum(((word >> perm[j]) & 1) << j for j in range(cuts)) ^ mask
                         for word in range(2 ** cuts)])
    canonical_cache, classes = {}, {}
    for pattern in product(partitions, repeat=cuts):
        counts = [0] * (2 ** cuts)
        for label in range(k):
            counts[sum(pattern[t][label] << t for t in range(cuts))] += 1
        counts = tuple(counts)
        if counts not in canonical_cache:
            representatives = []
            for mapping in maps:
                transformed = [0] * len(counts)
                for old, new in enumerate(mapping):
                    transformed[new] = counts[old]
                representatives.append(tuple(transformed))
            canonical_cache[counts] = min(representatives)
        key = canonical_cache[counts]
        if key not in classes:
            classes[key] = {"partitions": pattern, "multiplicity": 0}
        classes[key]["multiplicity"] += 1
    assert sum(row["multiplicity"] for row in classes.values()) == len(partitions) ** cuts
    return list(classes.values())


def float_lp(values, n):
    remaining, answer = 1.0, 0.0
    for value in sorted(values, reverse=True):
        if value <= 0:
            continue
        mass = min(remaining, 1 / (n * value))
        answer += mass * value
        remaining -= mass
    return answer


def uniform_or_random(partitions, rng, uniform):
    probabilities = []
    for partition in partitions:
        row = [0.0] * len(partition)
        for block in (0, 1):
            members = [i for i, value in enumerate(partition) if value == block]
            weights = [1.0 if uniform else rng.expovariate(1) for _ in members]
            total = sum(weights)
            for i, value in zip(members, weights):
                row[i] = value / total
        probabilities.append(row)
    return probabilities


def improve(partitions, probabilities, objective, rng, deadline):
    k = len(partitions[0])
    coordinates = [(t, i, j) for t, part in enumerate(partitions)
                   for i, j in combinations(range(k), 2) if part[i] == part[j]]
    best = objective(coefficients(probabilities))
    for _ in range(20):
        if time.monotonic() > deadline:
            break
        previous = best
        rng.shuffle(coordinates)
        for t, i, j in coordinates:
            total = probabilities[t][i] + probabilities[t][j]
            if total < 1e-15:
                continue
            values = list(map(float, coefficients(probabilities)))
            a = b = 1.0
            for other, row in enumerate(probabilities):
                if other != t:
                    a *= row[i]
                    b *= row[j]

            def score(x):
                values[i], values[j] = a*x, b*(total-x)
                return objective(values)

            candidates = [(score(total*r/8), total*r/8) for r in range(9)]
            candidates.append((best, probabilities[t][i]))
            value, x = max(candidates)
            lo, hi = max(0.0, x-total/8), min(total, x+total/8)
            ratio = (5 ** 0.5 - 1) / 2
            u, v = hi-ratio*(hi-lo), lo+ratio*(hi-lo)
            fu, fv = score(u), score(v)
            for _ in range(24):
                if fu >= fv:
                    hi, v, fv = v, u, fu
                    u = hi-ratio*(hi-lo)
                    fu = score(u)
                else:
                    lo, u, fu = u, v, fv
                    v = lo+ratio*(hi-lo)
                    fv = score(v)
            value, x = max((value, x), (fu, u), (fv, v))
            if value >= best:
                probabilities[t][i], probabilities[t][j] = x, total-x
                best = value
        if best <= previous + 1e-12:
            break
    return best


def rationalize(partitions, probabilities):
    exact = []
    for part, row in zip(partitions, probabilities):
        output = [F(0)] * len(part)
        for block in (0, 1):
            members = [i for i, value in enumerate(part) if value == block]
            values = [F(max(0.0, row[i])).limit_denominator(10_000_000) for i in members]
            total = sum(values)
            for i, value in zip(members, values):
                output[i] = value / total
        exact.append(output)
    return exact


def run_case(n, horizon, seconds, restarts, seed):
    from finite_causal import adaptive_distance
    start = time.monotonic()
    deadline = start + seconds
    rng = random.Random(seed)
    outcomes = []
    best, best_data = -1.0, None
    complete = True
    for k in range(2, n+1):
        orbits = partition_orbits(k, horizon-1)
        completed = 0
        for orbit in orbits:
            if time.monotonic() > deadline:
                complete = False
                break
            part = orbit["partitions"]
            local_best, local = -1.0, None
            for restart in range(restarts):
                candidate = uniform_or_random(part, rng, restart == 0)
                value = improve(part, candidate, lambda values: float_lp(values, n), rng, deadline)
                if value > local_best:
                    local_best, local = value, deepcopy(candidate)
            completed += 1
            outcomes.append({"active_labels": k, "partitions": part, "multiplicity": orbit["multiplicity"],
                             "best_overlap": local_best, "restarts": restarts})
            if local_best > best:
                best, best_data = local_best, (part, local)
        if completed != len(orbits):
            complete = False
            break
    part, candidate = best_data
    exact = rationalize(part, candidate)
    alpha, overlap = initial_lp(coefficients(exact), n)
    layers = layers_from_partitions(n, part, exact, alpha)
    verified = adaptive_distance(source(n, horizon), to_model(layers)).distance
    if verified != 1-overlap:
        raise ValueError("exact initial LP disagrees with full transcript propagation")
    return {"n": n, "m": 2, "horizon": horizon, "seed": seed, "seconds_budget": seconds,
            "restarts_per_orbit": restarts, "elapsed_seconds": time.monotonic()-start,
            "all_partition_orbits_examined": complete, "orbits": outcomes,
            "best_float_overlap": best, "best_partitions": part,
            "rational_probabilities": [[str(p) for p in row] for row in exact],
            "initial_symbol_probabilities": list(map(str, alpha)), "exact_error": str(verified),
            "kernels": encode(layers), "scope": "continuous optimization remains heuristic"}


def equal_mass_cost():
    rng = random.Random(20261400)
    answer = []
    for orbit in partition_orbits(3, 2):
        part = orbit["partitions"]
        candidate = uniform_or_random(part, rng, True)
        score = improve(part, candidate,
                        lambda values: -sum(1/v for v in values) if min(values) > 0 else -1e100,
                        rng, time.monotonic()+5)
        exact = rationalize(part, candidate)
        cost = sum(1 / p for p in coefficients(exact))
        answer.append({"partitions": part, "best_float_cost": -score, "exact_cost": str(cost),
                       "probabilities": [[str(p) for p in row] for row in exact],
                       "scope": "feasible cost upper bound; not a numerical lower bound"})
    return answer


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=float, default=90)
    parser.add_argument("--restarts", type=int, default=4)
    args = parser.parse_args()
    if not 0 < args.seconds <= 120 or not 1 <= args.restarts <= 20:
        raise ValueError("bounded parameters required")
    results = [run_case(n, t, args.seconds, args.restarts, 20261400+10*n+t)
               for n, t in ((5, 3), (6, 3), (5, 4))]
    report = {"python": platform.python_version(), "workers": 1,
              "command": f"PYTHONPATH=src python3 -m experiments.round4.search_partitions --seconds {args.seconds:g} --restarts {args.restarts}",
              "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "results": results, "equal_mass_cost": equal_mass_cost()}
    Path(__file__).with_name("partition_search_results.json").write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"results": [{key: row[key] for key in ("n", "horizon", "best_float_overlap", "exact_error",
                                                            "all_partition_orbits_examined", "best_partitions", "elapsed_seconds")}
                                  for row in results], "equal_mass_cost": report["equal_mass_cost"]}, indent=2))
