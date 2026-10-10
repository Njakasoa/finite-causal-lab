"""Propose rational entropy dual witnesses; no floating value proves a bound."""

from fractions import Fraction
from itertools import product
import json
import math
from pathlib import Path


def partitions(size, states):
    def canonical(labels):
        mapping = {}
        return tuple(mapping.setdefault(label, len(mapping)) for label in labels)
    return sorted({canonical(labels) for labels in product(range(states), repeat=size)})


def histograms(total, length):
    if length == 1:
        yield (total,)
    else:
        for head in range(total + 1):
            for tail in histograms(total - head, length - 1):
                yield (head,) + tail


def dual_weights(parts, counts, requirements, horizon):
    size = len(requirements)
    weights = [1 / size] * size
    for _ in range(5000):
        logs = [math.log(value) for value in requirements]
        for partition, count in zip(parts, counts):
            if count:
                masses = [sum(weights[i] for i in range(size) if partition[i] == block)
                          for block in range(max(partition) + 1)]
                for i in range(size):
                    logs[i] += count * math.log(masses[partition[i]])
        next_weights = [math.exp(value / horizon) for value in logs]
        total = sum(next_weights)
        next_weights = [value / total for value in next_weights]
        change = max(abs(a - b) for a, b in zip(weights, next_weights))
        weights = next_weights
        if change < 1e-14:
            break
    denominator = 10000
    numerators = [max(1, round(value * denominator)) for value in weights]
    numerators[max(range(size), key=lambda i: numerators[i])] += denominator - sum(numerators)
    return numerators


def build():
    parts = partitions(3, 2)
    partial = Fraction(55319, 200000)
    return {"schema": "finite-causal-diagonal-capacity-v1", "target_symbols": 5,
            "states": 2, "horizon": 3, "full_labels": 2, "partial_requirement": str(partial),
            "strict_error_lower_bound": str(1 - (2 + partial) / 5), "partitions": parts,
            "witnesses": [{"counts": counts,
                           "weight_numerators": dual_weights(parts, counts, [1, 1, float(partial)], 3)}
                          for counts in histograms(2, len(parts))],
            "scope": "exact finite dual exclusions; universal reduction is an analytic theorem",
            "proposal": "deterministic floating iteration followed by denominator-10000 rounding"}


if __name__ == "__main__":
    destination = Path(__file__).with_name("entropy_lower_bound.json")
    destination.write_text(json.dumps(build(), indent=2, sort_keys=True) + "\n")
    print(json.dumps({"certificate": str(destination), "histograms": 10}))
