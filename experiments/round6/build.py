"""Rational informed-initialization models shared by every preparation."""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path


def word_law(encoder_row, kernels):
    active = {((), state): F(p) for state, p in enumerate(encoder_row) if F(p)}
    for layer in kernels:
        following = {}
        for (word, state), mass in active.items():
            for label, dest, probability in layer[state]:
                key = (word+(label,), dest)
                following[key] = following.get(key, F(0))+mass*F(probability)
        active = following
    law = {}
    for (word, state), mass in active.items():
        law[word] = law.get(word, F(0))+mass
    return law


def digest(law):
    entries = [[list(word), str(mass)] for word, mass in sorted(law.items())]
    return sha256(json.dumps(entries, separators=(",", ":")).encode()).hexdigest()


def model(n, m, partitions, emissions):
    horizon = len(partitions)
    assignments = [{label: state for state, block in enumerate(part) for label in block} for part in partitions]
    encoder = [[str(F(state == assignments[0][label])) for state in range(m)] for label in range(n)]
    kernels = []
    for t, part in enumerate(partitions):
        kernels.append([[[label, assignments[t+1][label] if t+1 < horizon else 0,
                          str(emissions[t][label])] for label in block] for block in part])
    laws = [word_law(row, kernels) for row in encoder]
    successes = [law.get((i,)*horizon, F(0)) for i, law in enumerate(laws)]
    return {"labels": n, "states": m, "horizon": horizon, "actions": [0],
            "encoder": encoder, "partitions": partitions, "kernels": kernels,
            "preparations": list(range(n)), "shared_kernels_for_all_preparations": True,
            "external_clock": True, "successes": list(map(str, successes)),
            "preparation_distances": [str(1-p) for p in successes], "robust_distance": str(1-min(successes)),
            "law_support_sizes": [len(law) for law in laws], "law_sha256": [digest(law) for law in laws]}


def cyclic(n, m, horizon):
    q, r = divmod(n, m)
    large = r*(q+1)
    if q < 1 or not 0 < r < m or (horizon*large) % n:
        raise ValueError("nontrivial divisible cyclic instance required")
    d = horizon*large//n
    parts, emissions = [], []
    for t in range(horizon):
        big = [(t*large+j) % n for j in range(large)]
        small = [i for i in range(n) if i not in big]
        blocks = [big[j*(q+1):(j+1)*(q+1)] for j in range(r)]
        blocks += [small[j*q:(j+1)*q] for j in range(m-r)]
        parts.append(blocks)
        probabilities = [F(0)]*n
        for block in blocks:
            for label in block:
                probabilities[label] = F(1, len(block))
        emissions.append(probabilities)
    data = model(n, m, parts, emissions)
    success = F(1, q**(horizon-d)*(q+1)**d)
    if data["successes"] != [str(success)]*n:
        raise ValueError("cyclic success failed")
    data["arithmetic"] = {"q": q, "r": r, "L": large, "D": d}
    data["entropy_bound_success"] = str(success)
    if (n, m, horizon) == (3, 2, 3):
        data["controlled_lift"] = {"actions": [0, 1, 2], "output_rule": "(proposal+action)%labels",
                                   "target_rule": "(preparation+action)%labels",
                                   "action_before_observation": True,
                                   "policy_extrema_scope": "deterministic policies; randomized equality follows from causal path identity",
                                   "minimum_policy_distances": ["3/4"]*3,
                                   "maximum_policy_distances": ["3/4"]*3}
    return data


def crossed():
    parts = [[[0, 1], [2]], [[0], [1, 2]]]
    emissions = [[F(3, 8), F(5, 8), F(1)], [F(1), F(5, 8), F(3, 8)]]
    data = model(3, 2, parts, emissions)
    lo, hi = F(0), F(1)
    for _ in range(80):
        mid = (lo+hi)/2
        if mid*mid-3*mid+1 >= 0:
            lo = mid
        else:
            hi = mid
    data["optimum_success_interval"] = [str(lo), str(hi)]
    data["same_pair_success_upper_bound"] = "1/4"
    data["root_equation"] = "z^2-3z+1=0; 0<z<1/2"
    data["scope"] = "rational witness; algebraic optimum conditional on analytical partition reduction and two-pattern proof"
    return data


def build():
    return {"schema": "robust-informed-preparations-v1",
            "initialization": "encoder E(state|preparation) is informed; only its output state persists",
            "quantifiers": "one encoder and one kernel sequence for every preparation; worst-case TV over preparations",
            "scope": "finite laws and arithmetic certified; universal minimax bound requires a separate analytical proof",
            "cyclic_cases": [cyclic(*parameters) for parameters in ((4, 3, 2), (3, 2, 3), (5, 2, 5))],
            "nondivisible_case": crossed()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    encoded = json.dumps(build(), indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(encoded)
    else:
        print(encoded, end="")
