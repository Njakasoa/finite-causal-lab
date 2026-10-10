"""Check finite sparse-memory witnesses independently of their generator."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import sys

from certificates.robust_preparations import check_model, require, rational


PARAMETERS = ((4, 3, 3), (5, 4, 3), (8, 6, 3), (10, 7, 3),
              (12, 10, 5), (6, 5, 4), (8, 7, 6), (100, 93, 10),
              (6, 4, 3), (8, 6, 4), (10, 5, 2), (12, 8, 3))
SCOPE = ("Finite rational simulators and path-root brackets. Universal optimality "
         "and the memory threshold rely on the analytic theorem and its cited "
         "hypergraph result; they are not proved by these finite instances.")


def minor(value, order):
    # Matchings of a path, independent of the generator's determinant recurrence.
    return sum(F((-1)**j*comb(order-j, j))*value**j
               for j in range(order//2+1))


def feedback(kernels, prep, initial, n):
    distribution = {}

    def visit(history, state, weight):
        if len(history) == len(kernels):
            distribution[history] = distribution.get(history, F(0))+weight
            return
        u = len(history) % n
        for index, (_, observation) in enumerate(history, 1):
            u = (u+index*observation) % n
        for proposal, dest, probability in kernels[len(history)][state]:
            visit(history+((u, (proposal+u) % n),), dest, weight*probability)

    for state, weight in enumerate(initial):
        if weight:
            visit((), state, weight)
    require(sum(distribution.values()) == 1, "feedback law not normalized")
    target = []
    for t in range(len(kernels)):
        u = (t+sum((j+1)*y for j, (_, y) in enumerate(target))) % n
        target.append((u, (prep+u) % n))
    target = tuple(target)
    tv = sum(abs(distribution.get(word, F(0))-F(word == target))
             for word in set(distribution) | {target})/2
    payload = [[list(word), str(mass)] for word, mass in sorted(distribution.items())]
    digest = sha256(json.dumps(payload, separators=(",", ":")).encode()).hexdigest()
    return {"preparation": prep, "support": len(distribution), "sha256": digest,
            "tv": str(tv)}


def verify(source):
    document = json.loads(Path(source).read_text()) if isinstance(source, (str, Path)) else source
    require(document["schema"] == "sparse-memory-paths-v1" and document["scope"] == SCOPE,
            "wrong schema or universal scope")
    require(type(document["bits"]) is int and document["bits"] == 80, "wrong precision")
    require(len(document["cases"]) == len(PARAMETERS), "missing witness")
    results, total_laws = [], 0
    for case, params in zip(document["cases"], PARAMETERS):
        n, m, horizon = params
        deficit = horizon*(n-m)
        require(type(case["deficit"]) is int and case["deficit"] == deficit, "wrong deficit")
        model = case["model"]
        encoder, kernels, successes, supports = check_model(model, params)
        components = case["components"]
        require(all(type(i) is int for row in components for i in row)
                and sorted(i for row in components for i in row) == list(range(n)),
                "components do not cover labels")
        require(all(components), "empty component")
        edges = Counter(tuple(sorted(block)) for part in model["partitions"]
                        for block in part if len(block) == 2)
        require(all(len(block) in (1, 2) for part in model["partitions"] for block in part),
                "non-pair block in witness")
        require(all(sum(len(block) == 2 for block in part) == n-m
                    for part in model["partitions"]), "wrong number of pairs per time")
        spectral = case["spectral"]
        lower, upper = map(rational, spectral["success_interval"])
        if deficit < n:
            require(case["kind"] == "paths" and len(components) == n-deficit,
                    "wrong path component count")
            lengths = list(map(len, components))
            length = (n+len(components)-1)//len(components)
            require(max(lengths)-min(lengths) <= 1 and max(lengths) == length,
                    "unbalanced path lengths")
            expected = Counter(tuple(sorted((a, b))) for row in components
                               for a, b in zip(row, row[1:]))
            require(edges == expected, "wrong path incidences")
            require(type(spectral["largest_component"]) is int
                    and spectral["largest_component"] == length, "wrong spectral length")
            lo_minors = [minor(lower, j) for j in range(1, length+2)]
            hi_minors = [minor(upper, j) for j in range(1, length+2)]
            require(F(1, 4) < lower <= upper <= F(1, 2)
                    and upper-lower <= F(1, 2**80), "invalid path root interval")
            require(min(lo_minors[:-1]) > 0 and lo_minors[-1] >= 0,
                    "lower endpoint exceeds first path root")
            require(min(hi_minors) <= 0, "upper endpoint below first path root")
            require(list(map(rational, spectral["lower_minors"])) == lo_minors
                    and list(map(rational, spectral["upper_minors"])) == hi_minors,
                    "false path determinant")
        else:
            require(case["kind"] == "cycles" and deficit == n,
                    "outside certified boundary")
            require(len(components) == n//horizon and all(len(row) == horizon for row in components),
                    "wrong boundary cycles")
            expected = Counter(tuple(sorted((row[j], row[(j+1) % horizon])))
                               for row in components for j in range(horizon))
            require(edges == expected and lower == upper == F(1, 4), "false boundary witness")
        require(min(successes) == lower, "witness misses certified success")
        expected_feedback = [feedback(kernels, i, encoder[i], n) for i in range(n)] if n <= 12 else []
        require(case["feedback_laws"] == expected_feedback, "false feedback transcript law")
        require(all(rational(row["tv"]) == 1-successes[row["preparation"]]
                    for row in expected_feedback), "feedback violates claimed error")
        total_laws += n+len(expected_feedback)
        results.append({"parameters": list(params), "success_lower": str(lower),
                        "success_upper": str(upper), "complete_word_laws": n,
                        "feedback_laws": len(expected_feedback),
                        "largest_word_support": max(supports)})
    return {"verified": True, "models": len(results), "complete_laws": total_laws,
            "finite_exhaustive_optima": 0, "scope": SCOPE, "cases": results}


if __name__ == "__main__":
    print(json.dumps(verify(sys.argv[1]), indent=2, sort_keys=True))
