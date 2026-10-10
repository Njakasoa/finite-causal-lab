"""Four sparse rational cyclic schedules attaining the entropy capacity bound.

Only witness laws and arithmetic are computed here. The universal lower bound
is the separate analytical theorem in proofs/entropy_capacity.md.
"""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path


def law_digest(law):
    data = [[list(word), str(mass)] for word, mass in sorted(law.items())]
    return sha256(json.dumps(data, separators=(",", ":")).encode()).hexdigest()


def example(k, m, cuts, n):
    q, r = divmod(k, m)
    large = r*(q+1)
    if q < 1 or not 0 < r < m or (cuts*large) % k:
        raise ValueError("nontrivial divisible entropy case required")
    count = cuts*large//k
    capacity = k*q**(cuts-count)*(q+1)**count
    if n != capacity:
        raise ValueError("target alphabet must equal the integer entropy capacity")
    partitions = []
    for t in range(cuts):
        big = [(t*large+j) % k for j in range(large)]
        small = [i for i in range(k) if i not in big]
        blocks = [big[j*(q+1):(j+1)*(q+1)] for j in range(r)]
        blocks += [small[j*q:(j+1)*q] for j in range(m-r)]
        partitions.append(blocks)
    assignments = [{label: b for b, block in enumerate(part) for label in block} for part in partitions]
    initial = [[i, assignments[0][i], str(F(1, k))] for i in range(k)]
    layers = []
    for t, part in enumerate(partitions):
        layer = []
        for block in part:
            layer.append([[i, assignments[t+1][i] if t+1 < cuts else 0, str(F(1, len(block)))]
                          for i in block])
        layers.append(layer)
    active = {((label,), state): F(probability) for label, state, probability in initial}
    for layer in layers:
        following = {}
        for (word, state), mass in active.items():
            for label, next_state, probability in layer[state]:
                key = (word+(label,), next_state)
                following[key] = following.get(key, F(0)) + mass*F(probability)
        active = following
    law = {}
    for (word, _state), mass in active.items():
        law[word] = law.get(word, F(0)) + mass
    diagonal = [law.get((i,)*(cuts+1), F(0)) for i in range(k)]
    distance = 1-sum(min(F(1, n), p) for p in diagonal)
    if sum(law.values()) != 1 or diagonal != [F(1, n)]*k or distance != 1-F(k, n):
        raise ValueError("cyclic sparse witness failed")
    return {"useful_labels": k, "states": m, "cuts": cuts, "horizon": cuts+1, "alphabet_size": n,
            "actions": [0], "initial_state": 0, "preparations": "single fixed preparation",
            "initial_joint": initial, "partitions": partitions, "emission_layers": layers,
            "arithmetic": {"q": q, "r": r, "L": large, "D": count, "A": capacity,
                           "static_cost": (m-r)*q**(cuts+1)+r*(q+1)**(cuts+1)},
            "large_block_counts": [sum(len(part[assignments[t][i]]) == q+1 for t, part in enumerate(partitions))
                                   for i in range(k)],
            "diagonal_probabilities": list(map(str, diagonal)), "ignored_diagonal_count": n-k,
            "law_support_size": len(law), "law_sha256": law_digest(law),
            "overlap": str(F(k, n)), "distance": str(distance)}


def build():
    return {"schema": "cyclic-capacity-examples-v1",
            "target": "uniform distribution on constant words over alphabet_size labels",
            "interface": "one action before each observation; external clock; no extra persistent seed",
            "scope": "exact feasible laws and arithmetic; universal optimality uses the separate analytical theorem",
            "theorem": "proofs/entropy_capacity.md, EC.2 through EC.4",
            "cases": [example(*parameters) for parameters in ((4, 3, 2, 8), (3, 2, 3, 12),
                                                              (6, 4, 3, 24), (5, 2, 5, 540))]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, help="explicit output file; otherwise print JSON")
    args = parser.parse_args()
    text = json.dumps(build(), indent=2, sort_keys=True)+"\n"
    if args.output is None:
        print(text, end="")
    else:
        args.output.write_text(text)
