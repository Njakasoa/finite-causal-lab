"""Bounded heuristic emission search over every three-label pair histogram.

The initial LP is eliminated exactly after rationalization. Continuous search
is heuristic; its failure or class comparisons do not prove optimality.
"""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import platform
import random
import time

PAIRS = ((0, 1), (0, 2), (1, 2))
PREPARATIONS = ((F(1, 2), F(1, 3), F(1, 6)),
                (F(4, 5), F(3, 20), F(1, 20)),
                (F(1, 2), F(1, 4), F(1, 4)),
                (F(2, 5), F(7, 20), F(1, 4)),
                (F(9, 20), F(3, 10), F(1, 4)))


def coefficients(counts, biases):
    values = [1, 1, 1]
    for (a, b), r, p in zip(PAIRS, counts, biases):
        values[a] *= p**r
        values[b] *= (1-p)**r
    return values


def initial_lp(values, target):
    exact = isinstance(target[0], F)
    remaining = F(1) if exact else 1.0
    alpha = [F(0) if exact else 0.0 for _ in values]
    for i in sorted(range(3), key=lambda j: (-values[j], j)):
        if values[i] > 0:
            alpha[i] = min(remaining, target[i]/values[i])
            remaining -= alpha[i]
    alpha[0] += remaining
    overlap = sum(min(target[i], alpha[i]*values[i]) for i in range(3))
    return alpha, overlap


def star_starts(counts, target):
    starts = []
    for rare in range(3):
        if any(counts[j] for j, pair in enumerate(PAIRS) if rare not in pair):
            continue
        full = [i for i in range(3) if i != rare]
        encounters = [sum(counts[j] for j, pair in enumerate(PAIRS) if rare in pair and i in pair) for i in full]

        def bias(r, weight, alpha):
            if not r:
                return 1.0
            lo, hi = 0.0, 1.0
            for _ in range(55):
                mid = (lo+hi)/2
                if mid+(alpha/weight)*mid**(r+1) > 1:
                    hi = mid
                else:
                    lo = mid
            return (lo+hi)/2

        lo, hi = 0.0, target[rare]
        for _ in range(55):
            alpha = (lo+hi)/2
            probs = [bias(r, target[i], alpha) for i, r in zip(full, encounters)]
            if alpha+sum(target[i]*p**(-r) for i, p, r in zip(full, probs, encounters)) > 1:
                hi = alpha
            else:
                lo = alpha
        by_label = {i: bias(r, target[i], (lo+hi)/2) for i, r in zip(full, encounters)}
        candidate = []
        for (a, b), count in zip(PAIRS, counts):
            candidate.append(0.5 if not count else 1-by_label[b] if a == rare else by_label[a])
        starts.append(candidate)
    return starts


def optimize(counts, target, rng, restarts, deadline):
    active = [j for j, count in enumerate(counts) if count]
    best, best_biases = -1.0, None
    candidates = star_starts(counts, target)
    candidates += [[0.5 if restart == 0 else rng.random() for _ in range(3)] for restart in range(restarts)]
    for biases in candidates:

        def evaluate():
            return initial_lp(coefficients(counts, biases), target)[1]

        value = evaluate()
        for _ in range(25):
            if time.monotonic() > deadline:
                raise TimeoutError("bounded nonuniform search exhausted its time allowance")
            previous = value
            rng.shuffle(active)
            for j in active:
                original = biases[j]

                def score(x):
                    biases[j] = x
                    return evaluate()

                candidates = [(value, original)]+[(score(r/16), r/16) for r in range(17)]
                local, x = max(candidates)
                lo, hi = max(0.0, x-1/16), min(1.0, x+1/16)
                ratio = (5**0.5-1)/2
                u, v = hi-ratio*(hi-lo), lo+ratio*(hi-lo)
                fu, fv = score(u), score(v)
                for _ in range(28):
                    if fu >= fv:
                        hi, v, fv = v, u, fu
                        u = hi-ratio*(hi-lo)
                        fu = score(u)
                    else:
                        lo, u, fu = u, v, fv
                        v = lo+ratio*(hi-lo)
                        fv = score(v)
                value, biases[j] = max((local, x), (fu, u), (fv, v))
            if value <= previous+1e-13:
                break
        if value > best:
            best, best_biases = value, biases[:]
    return best, best_biases


def is_balanced_star(counts):
    for rare in range(3):
        incident = [counts[j] for j, pair in enumerate(PAIRS) if rare in pair]
        outside = [counts[j] for j, pair in enumerate(PAIRS) if rare not in pair]
        if outside == [0] and abs(incident[0]-incident[1]) <= 1:
            return True
    return False


def witness(target, counts, biases):
    biases = [F(p).limit_denominator(10**7) if r else F(1, 2) for p, r in zip(biases, counts)]
    values = coefficients(counts, biases)
    alpha, overlap = initial_lp(values, target)
    diagonal = [a*c for a, c in zip(alpha, values)]
    return {"target": list(map(str, target)), "m": 2, "N": sum(counts), "horizon": sum(counts)+1,
            "actions": [0], "initial_state": 0, "external_clock": True,
            "pair_counts": list(counts), "pair_order": [list(pair) for pair in PAIRS],
            "first_label_probabilities": list(map(str, alpha)),
            "pair_first_label_probabilities": list(map(str, biases)),
            "diagonal_coefficients": list(map(str, values)), "diagonal_probabilities": list(map(str, diagonal)),
            "overlap": str(overlap), "distance": str(1-overlap),
            "saturated_labels": [i for i in range(3) if diagonal[i] >= target[i]],
            "balanced_star": is_balanced_star(counts)}


def run(seconds=120, restarts=8):
    started = time.monotonic()
    deadline = started+seconds
    seed = 20261501
    rng = random.Random(seed)
    results = []
    for prep_index, target in enumerate(PREPARATIONS):
        for horizon in range(3, 11):
            case_start = time.monotonic()
            cuts = horizon-1
            best = balanced = (-1.0, None, None)
            trials = []
            for first in range(cuts+1):
                for second in range(cuts-first+1):
                    counts = (first, second, cuts-first-second)
                    value, biases = optimize(counts, list(map(float, target)), rng, restarts, deadline)
                    if value > best[0]:
                        best = (value, counts, biases)
                    if is_balanced_star(counts) and value > balanced[0]:
                        balanced = (value, counts, biases)
                    trials.append({"counts": list(counts), "overlap": value, "biases": biases,
                                   "balanced_star": is_balanced_star(counts)})
            exact_best = witness(target, best[1], best[2])
            exact_balanced = witness(target, balanced[1], balanced[2])
            row = {"preparation_index": prep_index, "horizon": horizon, "best": exact_best,
                   "balanced_comparison": exact_balanced,
                   "exact_gain_over_comparison_witness": str(F(exact_best["overlap"])-F(exact_balanced["overlap"])),
                   "histogram_count": len(trials), "trials": trials,
                   "elapsed_seconds": time.monotonic()-case_start}
            results.append(row)
            print(json.dumps({"preparation": prep_index, "T": horizon, "counts": best[1],
                              "overlap": best[0], "balanced_overlap": balanced[0],
                              "gain": best[0]-balanced[0], "saturated": exact_best["saturated_labels"]}), flush=True)
    return {"schema": "nonuniform-partition-search-v1", "seed": seed, "workers": 1,
            "python": platform.python_version(), "seconds_budget": seconds, "restarts": restarts,
            "elapsed_seconds": time.monotonic()-started, "results": results,
            "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "scope": "all pair histograms examined; continuous optimization heuristic; exact witness comparison only"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=float, default=120)
    parser.add_argument("--restarts", type=int, default=8)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.seconds <= 500 or not 1 <= args.restarts <= 32:
        raise ValueError("bounded parameters required")
    args.output.write_text(json.dumps(run(args.seconds, args.restarts), indent=2, sort_keys=True)+"\n")
