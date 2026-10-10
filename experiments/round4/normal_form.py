"""Layer partitions for two-state diagonal approximation; exact initial LP."""

from fractions import Fraction as F
from itertools import product


def coefficients(probabilities):
    values = []
    for label in range(len(probabilities[0])):
        value = F(1)
        for layer in probabilities:
            value *= layer[label]
        values.append(value)
    return values


def initial_lp(values, alphabet_size):
    """Exact capped fractional knapsack: maximize sum min(1/n,alpha_i*k_i)."""
    if any(not isinstance(value, (int, F)) or value < 0 for value in values):
        raise ValueError("nonnegative exact coefficients required")
    alpha = [F(0)] * len(values)
    remaining, overlap = F(1), F(0)
    order = sorted(range(len(values)), key=lambda i: (-values[i], i))
    for i in order:
        if values[i] == 0:
            continue
        allocation = min(remaining, F(1, alphabet_size) / values[i])
        alpha[i] += allocation
        overlap += allocation * values[i]
        remaining -= allocation
    alpha[order[0]] += remaining
    return alpha, overlap


def layers_from_partitions(alphabet_size, partitions, probabilities, initial):
    k, horizon = len(initial), len(partitions) + 1
    if alphabet_size < k or len(probabilities) != horizon - 1:
        raise ValueError("inconsistent dimensions")
    if sum(initial) != 1 or min(initial) < 0:
        raise ValueError("invalid initial symbol distribution")
    for partition, row in zip(partitions, probabilities):
        if len(partition) != k or set(partition) != {0, 1} or len(row) != k:
            raise ValueError("each partition must have two nonempty blocks")
        for block in (0, 1):
            if sum(p for label, p in enumerate(row) if partition[label] == block) != 1:
                raise ValueError("emission probabilities not normalized within a block")
        if min(row) < 0:
            raise ValueError("negative emission")
    first = [[F(0), F(0)] for _ in range(alphabet_size)]
    for label, p in enumerate(initial):
        first[label][partitions[0][label]] = p
    layers = [[first, first]]
    for t in range(1, horizon):
        layer = []
        for state in (0, 1):
            row = [[F(0), F(0)] for _ in range(alphabet_size)]
            for label in range(k):
                if partitions[t - 1][label] == state:
                    nxt = 0 if t == horizon - 1 else partitions[t][label]
                    row[label][nxt] = probabilities[t - 1][label]
            layer.append(row)
        layers.append(layer)
    return layers


def to_model(layers):
    from finite_causal import Transducer
    n = len(layers[0][0])
    return Transducer((0, 1), (0,), tuple(range(n)), (F(1), F(0)),
                      tuple(tuple((tuple(tuple(outcome) for outcome in row),) for row in layer)
                            for layer in layers))


def source(n, horizon):
    from finite_causal import Transducer
    rows = {(s, 0): {(s, s): F(1)} for s in range(n)}
    return Transducer.from_mapping(states=tuple(range(n)), actions=(0,), observations=tuple(range(n)),
                                   initial={s: F(1, n) for s in range(n)}, kernels=[rows] * horizon)


def encode(layers):
    return [[[[str(p) for p in outcome] for outcome in row] for row in layer] for layer in layers]
