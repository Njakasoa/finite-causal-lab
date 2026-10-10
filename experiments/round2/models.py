"""Exact actionless ternary diagonal versus two-state switching models."""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path


def switching_family(x=F(3, 4), z=None):
    """Joint output/transition rows; initial state 0, public three-step clock.

    Diagonal probabilities are 1/3, (1-1/(3x)-1/(3z))(1-x)(1-z), 1/3.
    No random tape persists outside the two states. Each row sums to one.
    """
    if z is None:
        z = x
    if not isinstance(x, F) or not isinstance(z, F):
        raise TypeError("exact Fraction parameters required")
    if not 0 < x <= 1 or not 0 < z <= 1:
        raise ValueError("inadmissible switching parameters")
    a, c = 1 / (3 * x), 1 / (3 * z)
    b = 1 - a - c
    if b < 0:
        raise ValueError("inadmissible switching parameters")
    first = [[a, F(0)], [b, F(0)], [F(0), c]]
    middle_zero = [[x, F(0)], [F(0), 1 - x], [F(0), F(0)]]
    middle_one = [[F(0), F(0)], [F(0), F(0)], [F(0), F(1)]]
    last_zero = [[F(1), F(0)], [F(0), F(0)], [F(0), F(0)]]
    last_one = [[F(0), F(0)], [1 - z, F(0)], [z, F(0)]]
    return [[first, first], [middle_zero, middle_one], [last_zero, last_one]]


def to_transducer(layers):
    from finite_causal import Transducer
    return Transducer((0, 1), (0,), (0, 1, 2), (F(1), F(0)),
                      tuple(tuple((tuple(tuple(outcome) for outcome in row),)
                                  for row in layer) for layer in layers))


def diagonal_source(horizon):
    from finite_causal import Transducer
    row = {(s, 0): {(s, s): F(1)} for s in range(3)}
    return Transducer.from_mapping(states=(0, 1, 2), actions=(0,), observations=(0, 1, 2),
                                   initial={s: F(1, 3) for s in range(3)}, kernels=[row] * horizon)


def cyclic_source(horizon=3):
    """Reveal X at t=0, then emit (X+u)%3, with X fixed and initially uniform."""
    from finite_causal import Transducer
    first = {(s, u): {(s, s): F(1)} for s in range(3) for u in range(3)}
    later = {(s, u): {((s + u) % 3, s): F(1)} for s in range(3) for u in range(3)}
    return Transducer.from_mapping(states=(0, 1, 2), actions=(0, 1, 2), observations=(0, 1, 2),
                                   initial={s: F(1, 3) for s in range(3)},
                                   kernels=[first] + [later] * (horizon - 1))


def cyclic_lift(layers):
    """Shift each proposed output by the current action, except at the first step."""
    from finite_causal import Transducer
    kernels = []
    for t, layer in enumerate(layers):
        kernels.append(tuple(tuple(tuple(tuple(layer[s][y if t == 0 else (y - u) % 3][nxt]
                                               for nxt in range(2)) for y in range(3))
                                   for u in range(3)) for s in range(2)))
    return Transducer((0, 1), (0, 1, 2), (0, 1, 2), (F(1), F(0)), tuple(kernels))


def serialize(layers):
    return [[[[str(p) for p in outcome] for outcome in row] for row in layer]
            for layer in layers]


def archive_witness(path=None):
    from finite_causal import adaptive_distance
    layers = switching_family()
    result = adaptive_distance(diagonal_source(3), to_transducer(layers))
    assert result.distance == F(47, 144)
    data = {"schema": "round2-switching-witness-v1", "horizon": 3,
            "actions": [0], "observations": [0, 1, 2], "states": [0, 1],
            "initial": ["1", "0"], "kernels": serialize(layers),
            "target": {"000": "1/3", "111": "1/3", "222": "1/3"},
            "distance": "47/144", "overlap": "97/144",
            "diagonal_probabilities": ["1/3", "1/144", "1/3"],
            "comparison": {"class": "mixture of at most two independent product laws",
                           "analytical_optimum": "(2/3)*(1/2-(1-2^(-1/3))^3)",
                           "alpha_strict_lower": "79/100",
                           "class_error_strict_lower": "490739/1500000",
                           "qualification": "class optimum requires separate analytical partition proof"}}
    destination = path or Path(__file__).with_name("switching_witness.json")
    destination.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    return data


if __name__ == "__main__":
    archive_witness()
