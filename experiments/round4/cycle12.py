"""Exact ternary partition cycle inside a twelve-symbol target alphabet."""

from fractions import Fraction as F
import json
from pathlib import Path

from finite_causal import adaptive_distance

try:
    from .normal_form import coefficients, encode, initial_lp, layers_from_partitions, source, to_model
except ImportError:
    from normal_form import coefficients, encode, initial_lp, layers_from_partitions, source, to_model


def build():
    partitions = [(0, 0, 1), (0, 1, 1), (0, 1, 0)]
    emissions = [(F(1, 2), F(1, 2), F(1)), (F(1), F(1, 2), F(1, 2)),
                 (F(1, 2), F(1), F(1, 2))]
    alpha, overlap = initial_lp(coefficients(emissions), 12)
    layers = layers_from_partitions(12, partitions, emissions, alpha)
    result = adaptive_distance(source(12, 4), to_model(layers))
    if result.distance != F(3, 4) or alpha != [F(1, 3)] * 3:
        raise ValueError("cycle witness failed")
    return {"schema": "round4-cycle12-v1", "target": "uniform on the twelve constant words of length four",
            "states": 2, "alphabet_size": 12, "horizon": 4, "actions": [0], "initial_state": ["1", "0"],
            "partitions": partitions, "emission_probabilities": [[str(p) for p in row] for row in emissions],
            "initial_symbol_probabilities": list(map(str, alpha)), "diagonal_coefficients": ["1/4"] * 3,
            "diagonal_probabilities": ["1/12"] * 3 + ["0"] * 9,
            "kernels": encode(layers), "overlap": str(overlap), "distance": str(result.distance),
            "three_full_masses_cost": "12", "fixed_partition_three_full_masses_cost": "17",
            "scope": "exact feasible witness; universal optimality and static lower bounds require a separate proof"}


if __name__ == "__main__":
    data = build()
    Path(__file__).with_name("cycle12_certificate.json").write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"distance": data["distance"], "diagonals": data["diagonal_probabilities"]}, indent=2))
