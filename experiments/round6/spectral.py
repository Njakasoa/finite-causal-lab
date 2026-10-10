"""Two-round informed encoders from rational bipartite path constructions."""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path

from .build import model


def make_case(edges, states, vector):
    n = len(edges)
    incidence = [[0]*states for _ in range(states)]
    for a, b in edges:
        incidence[a][b] += 1
    gram = [[sum(incidence[a][i]*incidence[a][j] for a in range(states)) for j in range(states)]
            for i in range(states)]
    av = [sum(F(a)*v for a, v in zip(row, vector)) for row in incidence]
    gv = [sum(F(a)*v for a, v in zip(row, vector)) for row in gram]
    parts = [[[i for i, (a, b) in enumerate(edges) if a == state] for state in range(states)],
             [[i for i, (a, b) in enumerate(edges) if b == state] for state in range(states)]]
    emissions = [[F(vector[b], av[a]) for a, b in edges], [F(av[a], gv[b]) for a, b in edges]]
    return {"incidence_matrix": incidence, "gram_matrix": gram, "right_vector": list(map(str, vector)),
            "matrix_times_vector": list(map(str, av)), "gram_times_vector": list(map(str, gv)),
            "model": model(n, states, parts, emissions)}


def build():
    primary = make_case(((0, 0), (1, 0), (1, 1), (2, 1), (3, 2), (3, 3), (4, 3), (4, 4)),
                        5, [F(1), F(1), F(1), F(2), F(1)])
    primary["operator_norm_squared"] = "3"
    primary["optimal_success_for_partition"] = "1/3"
    primary["static_success_benchmark"] = "1/4"
    primary["path_edge_counts"] = [4, 4]
    bonus = make_case(((0, 0), (1, 0), (1, 1), (2, 1), (2, 2)),
                      3, [F(2247000), F(2802009), F(1247000)])
    lo, hi = F(3), F(4)
    for _ in range(80):
        mid = (lo+hi)/2
        if mid**3-5*mid**2+6*mid-1 <= 0:
            lo = mid
        else:
            hi = mid
    bonus["characteristic_polynomial_ascending"] = [-1, 6, -5, 1]
    bonus["largest_eigenvalue_interval"] = [str(lo), str(hi)]
    bonus["optimal_partition_success_interval"] = [str(1/hi), str(1/lo)]
    bonus["rational_witness_minimum_success"] = "1000/3247"
    return {"schema": "robust-two-round-spectrum-v1", "primary": primary, "bonus": bonus,
            "scope": "exact models and matrix arithmetic; global graph optimum uses a separate analytical lemma",
            "theorem_reference": "proofs/robust_two_round_spectrum.md"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    encoded = json.dumps(build(), indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")
