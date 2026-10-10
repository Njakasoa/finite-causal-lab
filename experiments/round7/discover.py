"""Bounded floating discovery; not part of the exact certification chain."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import time

from .build import compositions, gram, determinant, characteristic, canonical


def largest_eigenvalue(g):
    if g[0][1] == g[0][2] == g[1][2] == 0:
        return max(g[i][i] for i in range(3))
    mean = sum(g[i][i] for i in range(3))/3
    scale = math.sqrt((sum((g[i][i]-mean)**2 for i in range(3))
                       + 2*(g[0][1]**2+g[0][2]**2+g[1][2]**2))/6)
    b = [[(g[i][j]-(mean if i == j else 0))/scale for j in range(3)]
         for i in range(3)]
    angle = math.acos(max(-1, min(1, determinant(b)/2)))/3
    return mean+2*scale*math.cos(angle)


def run(numbers):
    start = time.monotonic()
    cases = []
    for n in numbers:
        best, next_value = math.inf, math.inf
        classes = Counter()
        total = 0
        for a in compositions(n):
            total += 1
            if total % 4096 == 0 and time.monotonic()-start > 590:
                raise TimeoutError("Floating discovery exceeded 590 seconds")
            value = largest_eigenvalue(gram(a))
            if value < best-1e-8:
                next_value, best, classes = best, value, Counter({canonical(a): 1})
            elif abs(value-best) <= 1e-8:
                classes[canonical(a)] += 1
            elif value < next_value:
                next_value = value
        cases.append({"n": n, "matrices": total, "expected": math.comb(n+8, 8),
                      "minimum_approx": best, "next_approx": next_value,
                      "raw_minimizers": sum(classes.values()),
                      "types": [{"matrix": [list(a[i:i+3]) for i in (0, 3, 6)],
                                 "gram_characteristic_ascending": characteristic(gram(a)),
                                 "multiplicity": count}
                                for a, count in sorted(classes.items())]})
    return {"cases": cases, "elapsed_seconds": time.monotonic()-start,
            "workers": 1, "random_seed": None, "scope": "floating discovery only"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, nargs="+", default=[13, 14])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.output.open("x") as stream:
        stream.write(json.dumps(run(args.n), indent=2, sort_keys=True)+"\n")
