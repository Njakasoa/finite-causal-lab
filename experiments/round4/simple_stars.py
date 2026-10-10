"""Small-denominator upper bounds extracted from the partition search."""

from fractions import Fraction as F
import json
from pathlib import Path

from finite_causal import adaptive_distance
from .normal_form import coefficients, encode, initial_lp, layers_from_partitions, source, to_model


def build():
    specifications = [
        ([(0, 0, 1), (0, 1, 0)],
         [[F(53, 120), F(67, 120), F(1)], [F(53, 120), F(1), F(67, 120)]],
         F(525509, 964800)),
        ([(0, 0, 1), (0, 0, 1), (0, 1, 0)],
         [[F(1, 3), F(2, 3), F(1)], [F(1, 3), F(2, 3), F(1)],
          [F(2, 5), F(1), F(3, 5)]], F(797, 1350)),
    ]
    cases = []
    for partitions, emissions, expected in specifications:
        alpha, overlap = initial_lp(coefficients(emissions), 5)
        layers = layers_from_partitions(5, partitions, emissions, alpha)
        distance = adaptive_distance(source(5, len(partitions)+1), to_model(layers)).distance
        if distance != expected or distance != 1-overlap:
            raise ValueError("small rational witness disagrees with exact DP")
        cases.append({"n": 5, "m": 2, "horizon": len(partitions)+1, "actions": [0],
                      "initial_state": ["1", "0"], "partitions": partitions,
                      "emissions": [[str(p) for p in row] for row in emissions],
                      "alpha": list(map(str, alpha)), "kernels": encode(layers),
                      "error": str(distance), "overlap": str(overlap)})
    return {"schema": "round4-simple-stars-v1", "cases": cases,
            "scope": "exact feasible upper bounds, no universal optimality claim"}


if __name__ == "__main__":
    data = build()
    Path(__file__).with_name("simple_stars_certificate.json").write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(json.dumps([{"horizon": row["horizon"], "error": row["error"]} for row in data["cases"]]))
