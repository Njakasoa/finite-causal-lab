"""Explicit external common seed: deliberately outside the private-memory class."""

import argparse
from fractions import Fraction as F
import json
from pathlib import Path


def build():
    branches = []
    for seed in range(3):
        kept = [(seed+1) % 3, (seed+2) % 3]
        encoder = [[str(F(state == (kept.index(prep) if prep in kept else 0))) for state in range(2)]
                   for prep in range(3)]
        layer = [[[kept[state], state, "1"]] for state in range(2)]
        branches.append({"seed": seed, "weight": "1/3", "kept_labels": kept,
                         "encoder": encoder, "kernels": [layer for _ in range(3)]})
    return {"schema": "external-shared-seed-v1", "labels": 3, "conditional_states": 2, "horizon": 3,
            "seed_values": 3, "seed_independent_of_preparation": True, "seed_persists_and_is_accessible": True,
            "admissible_in_private_two_state_class": False, "branches": branches,
            "successes": ["2/3"]*3, "robust_distance": "1/3",
            "private_two_state_optimal_success": "1/4",
            "scope": "external-seed counterexample, not a two-state private-memory model"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    encoded = json.dumps(build(), indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")
