"""Rational common-encoder models for the integer spectral extrema.

Integer power iteration proposes a positive vector. All emitted probabilities
and full transcript laws are rational; optimality is checked separately.
"""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path

from experiments.round6.spectral import make_case


MATRICES = (
    ("seven_multiple", [[0, 0, 2], [0, 1, 1], [2, 1, 0]]),
    ("eight_simple", [[0, 1, 1], [1, 1, 1], [1, 1, 1]]),
    ("eight_multiple", [[0, 1, 1], [1, 0, 2], [1, 2, 0]]),
)


def build():
    cases = []
    for name, matrix in MATRICES:
        gram = [[sum(matrix[k][i]*matrix[k][j] for k in range(3))
                 for j in range(3)] for i in range(3)]
        vector = [1, 1, 1]
        for _ in range(80):
            vector = [sum(a*v for a, v in zip(row, vector)) for row in gram]
        vector = [F(10**9*v//max(vector)) for v in vector]
        edges = [(a, b) for a in range(3) for b in range(3)
                 for _ in range(matrix[a][b])]
        case = make_case(edges, 3, vector)
        gv = [F(value) for value in case["gram_times_vector"]]
        case.update(name=name, labels=len(edges),
                    witness_minimum_success=str(min(v/g for v, g in zip(vector, gv))),
                    static_success="1/9")
        cases.append(case)
    return {"schema": "integer-matrix-operational-v1", "cases": cases,
            "scope": "rational witnesses with one common encoder and common kernels; no persistent external seed",
            "spectral_certificate": "experiments/round7/certificate.json"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    encoded = json.dumps(build(), indent=2, sort_keys=True)+"\n"
    if args.output:
        with args.output.open("x") as stream:
            stream.write(encoded)
    else:
        print(encoded, end="")
