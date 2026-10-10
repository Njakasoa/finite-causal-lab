"""Exact path/cycle simulators for the sparse robust-memory theorem."""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import platform
import time


CASES = ((4, 3, 3), (5, 4, 3), (8, 6, 3), (10, 7, 3),
         (12, 10, 5), (6, 5, 4), (8, 7, 6), (100, 93, 10),
         (6, 4, 3), (8, 6, 4), (10, 5, 2), (12, 8, 3))
BITS = 80
SCOPE = ("Finite rational simulators and path-root brackets. Universal optimality "
         "and the memory threshold rely on the analytic theorem and its cited "
         "hypergraph result; they are not proved by these finite instances.")


def determinants(value, length):
    values = [F(1), F(1)]
    for _ in range(length):
        values.append(values[-1] - value * values[-2])
    return values[1:]


def bracket(length):
    if length in (2, 4):
        value = F(1, 2 if length == 2 else 3)
        return value, value
    lo, hi = F(1, 4), F(1, 2)
    while hi-lo > F(1, 2**BITS):
        mid = (lo+hi)/2
        if min(determinants(mid, length)) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def digest(law):
    payload = [[list(word), str(mass)] for word, mass in sorted(law.items())]
    return sha256(json.dumps(payload, separators=(",", ":")).encode()).hexdigest()


def action(n, history):
    return (len(history)+sum((j+1)*y for j, (_, y) in enumerate(history))) % n


def law(model, prep, controlled=False):
    state = model["encoder"][prep].index("1")
    distribution = {((), state): F(1)}
    for layer in model["kernels"]:
        updated = {}
        for (history, state), mass in distribution.items():
            u = action(model["labels"], history) if controlled else 0
            for z, dest, probability in layer[state]:
                item = (u, (z+u) % model["labels"]) if controlled else z
                key = (history+(item,), dest)
                updated[key] = updated.get(key, F(0))+mass*F(probability)
        distribution = updated
    result = {}
    for (history, _), mass in distribution.items():
        result[history] = result.get(history, F(0))+mass
    return result


def build_case(n, m, horizon):
    deficit = horizon*(n-m)
    edges = [[] for _ in range(horizon)]
    components = []
    if deficit < n:
        count = n-deficit
        small, extra = divmod(n, count)
        lengths = [small+int(j < extra) for j in range(count)]
        length = max(lengths)
        lower, upper = bracket(length)
        offset = color = 0
        for size in lengths:
            labels = list(range(offset, offset+size))
            components.append(labels)
            probability = lower
            for j in range(size-1):
                edges[color % horizon].append((labels[j], labels[j+1], probability))
                probability = lower/(1-probability)
                color += 1
            offset += size
        spectral = {"largest_component": length,
                    "success_interval": [str(lower), str(upper)],
                    "lower_minors": list(map(str, determinants(lower, length))),
                    "upper_minors": list(map(str, determinants(upper, length)))}
        kind = "paths"
    else:
        assert deficit == n
        lower = upper = F(1, 4)
        for j in range(n//horizon):
            labels = list(range(j*horizon, (j+1)*horizon))
            components.append(labels)
            for t in range(horizon):
                edges[t].append((labels[t], labels[(t+1) % horizon], F(1, 2)))
        spectral = {"success_interval": ["1/4", "1/4"]}
        kind = "cycles"
    parts, laws = [], []
    for pairs in edges:
        assigned = set()
        blocks, probabilities = [], []
        for left, right, p in pairs:
            assert left not in assigned and right not in assigned
            assigned.update((left, right))
            blocks.append([left, right])
            probabilities.append([p, 1-p])
        for label in range(n):
            if label not in assigned:
                blocks.append([label])
                probabilities.append([F(1)])
        assert len(blocks) == m
        parts.append(blocks)
        laws.append(probabilities)
    positions = [{label: state for state, block in enumerate(part) for label in block}
                 for part in parts]
    kernels = []
    for t, part in enumerate(parts):
        kernels.append([[[label, positions[t+1][label] if t+1 < horizon else 0, str(p)]
                         for label, p in zip(block, laws[t][state])]
                        for state, block in enumerate(part)])
    model = {"labels": n, "states": m, "horizon": horizon, "actions": [0],
             "shared_kernels_for_all_preparations": True, "external_clock": True,
             "preparations": list(range(n)), "partitions": parts,
             "encoder": [[str(int(state == positions[0][i])) for state in range(m)]
                         for i in range(n)], "kernels": kernels}
    full = [law(model, i) for i in range(n)]
    successes = [full[i].get((i,)*horizon, F(0)) for i in range(n)]
    assert min(successes) == lower
    model.update(successes=list(map(str, successes)),
                 preparation_distances=[str(1-s) for s in successes],
                 robust_distance=str(1-min(successes)),
                 law_support_sizes=[len(p) for p in full],
                 law_sha256=[digest(p) for p in full])
    feedback = []
    if n <= 12:
        for i in range(n):
            distribution = law(model, i, True)
            target = ()
            for _ in range(horizon):
                u = action(n, target)
                target += ((u, (i+u) % n),)
            tv = sum(abs(mass-int(word == target)) for word, mass in distribution.items())/2
            if target not in distribution:
                tv += F(1, 2)
            assert tv == 1-successes[i]
            feedback.append({"preparation": i, "support": len(distribution),
                             "sha256": digest(distribution), "tv": str(tv)})
    return {"kind": kind, "deficit": deficit, "components": components,
            "spectral": spectral, "model": model, "feedback_laws": feedback}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--timings", type=Path)
    args = parser.parse_args()
    started = time.perf_counter()
    cases = []
    for parameters in CASES:
        cases.append(build_case(*parameters))
        if time.perf_counter()-started > 590:
            raise TimeoutError("bounded experiment expired")
    document = {"schema": "sparse-memory-paths-v1", "scope": SCOPE,
                "bits": BITS, "cases": cases}
    with args.output.open("x") as stream:
        stream.write(json.dumps(document, indent=2, sort_keys=True)+"\n")
    report = {"python": platform.python_version(), "workers": 1, "seed": None,
              "elapsed_seconds": time.perf_counter()-started,
              "certificate_sha256": sha256(args.output.read_bytes()).hexdigest()}
    if args.timings:
        with args.timings.open("x") as stream:
            stream.write(json.dumps(report, indent=2, sort_keys=True)+"\n")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
