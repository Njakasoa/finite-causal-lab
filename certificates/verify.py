"""Independent exact checker: never imports src/ or the certificate generator.

Enumerates the full action/observation tree and sums hidden paths afresh at
each leaf. This is deliberately different from the memoized mass-vector DP.
It certifies the finite instances, not the universal analytical theorems.
"""

import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def probability(value):
    require(isinstance(value, str), "probability must be an exact rational string")
    p = F(value)
    require(0 <= p <= 1, "probability outside [0,1]")
    return p


def read_model(data):
    states, actions, observations = (data[key] for key in ("states", "actions", "observations"))
    for labels in (states, actions, observations):
        require(0 < len(labels) <= 8 and len(set(labels)) == len(labels), "invalid labels")
    n, a, b = len(states), len(actions), len(observations)
    rho = tuple(map(probability, data["initial"]))
    require(len(rho) == n and sum(rho) == 1, "invalid preparation")
    kernels = []
    require(len(data["kernels"]) <= 6, "verifier horizon budget exceeded")
    for layer in data["kernels"]:
        require(len(layer) == n, "invalid state dimension")
        parsed_layer = []
        for state in layer:
            require(len(state) == a, "invalid action dimension")
            parsed_state = []
            for row in state:
                require(len(row) == b and all(len(r) == n for r in row), "invalid outcome dimension")
                parsed = tuple(tuple(map(probability, r)) for r in row)
                require(sum(map(sum, parsed)) == 1, "unnormalized kernel")
                parsed_state.append(parsed)
            parsed_layer.append(tuple(parsed_state))
        kernels.append(tuple(parsed_layer))
    return {"actions": actions, "observations": observations, "rho": rho, "K": tuple(kernels)}


def path_probability(model, actions, observations):
    """Literal sum of products over nonzero hidden paths, without state aggregation."""
    def walk(t, state):
        if t == len(actions):
            return F(1)
        row = model["K"][t][state][actions[t]][observations[t]]
        return sum((p * walk(t + 1, nxt) for nxt, p in enumerate(row) if p), F(0))
    return sum((p * walk(0, state) for state, p in enumerate(model["rho"]) if p), F(0))


def check_case(case):
    left, right = read_model(case["left"]), read_model(case["right"])
    require(left["actions"] == right["actions"] and left["observations"] == right["observations"],
            "interface mismatch")
    horizon = len(left["K"])
    require(horizon == len(right["K"]), "horizon mismatch")
    actions, observations = range(len(left["actions"])), range(len(left["observations"]))
    nodes = 0

    def terminal(us, ys):
        return abs(path_probability(left, us, ys) - path_probability(right, us, ys)) / 2

    def enumerate_tree(us=(), ys=()):
        nonlocal nodes
        nodes += 1
        require(nodes <= 100_000, "exact checker tree budget exceeded")
        if len(us) == horizon:
            return terminal(us, ys)
        return max(sum((enumerate_tree(us + (u,), ys + (y,)) for y in observations), F(0))
                   for u in actions)

    adaptive = enumerate_tree()
    open_loop = max(sum((terminal(us, ys) for ys in product(observations, repeat=horizon)), F(0))
                    for us in product(actions, repeat=horizon))
    require(adaptive == F(case["adaptive"]), case["name"] + ": wrong adaptive optimum")
    require(open_loop == F(case["open_loop"]), case["name"] + ": wrong open-loop optimum")
    policy = {tuple(tuple(pair) for pair in row["history"]): row["action"] for row in case["policy"]}
    require(len(policy) == len(case["policy"]), "duplicate policy history")

    def witness(us=(), ys=(), history=()):
        if len(us) == horizon:
            return terminal(us, ys)
        if path_probability(left, us, ys) == path_probability(right, us, ys) == 0:
            return F(0)
        require(history in policy, "witness missing a reachable history")
        label = policy[history]
        require(label in left["actions"], "invalid witness action")
        u = left["actions"].index(label)
        return sum((witness(us + (u,), ys + (y,), history + ((label, left["observations"][y]),))
                    for y in observations), F(0))

    require(witness() == adaptive, "policy does not attain the optimum")
    return {"name": case["name"], "adaptive": str(adaptive), "open_loop": str(open_loop), "nodes": nodes}


def check_exhaustive(data):
    tables = [(bits[:2], bits[2:]) for bits in product((0, 1), repeat=4)]
    gaps, ratio, first = 0, F(1), None
    for left, right in product(tables, repeat=2):
        differences = [[int(left[s][u] != right[s][u]) for u in (0, 1)] for s in (0, 1)]
        adaptive = F(sum(max(row) for row in differences), 2)
        fixed = F(max(sum(differences[s][u] for s in (0, 1)) for u in (0, 1)), 2)
        if adaptive > fixed:
            gaps += 1
            if first is None:
                first = {"left": [list(r) for r in left], "right": [list(r) for r in right],
                         "adaptive": str(adaptive), "open_loop": str(fixed)}
        if fixed:
            ratio = max(ratio, adaptive / fixed)
    require(data == {"table_count": 16, "ordered_pairs": 256, "gap_count": gaps,
                     "maximum_ratio": str(ratio), "first_gap": first}, "exhaustive summary mismatch")


def check(path):
    started = time.perf_counter()
    encoded = path.read_bytes()
    data = json.loads(encoded)
    require(data["schema"] == 1 and data["arithmetic"] == "fractions.Fraction", "wrong schema")
    run_path = path.with_name("run.json")
    manifest = json.loads(run_path.read_text())
    require(manifest["certificate_sha256"] == sha256(encoded).hexdigest(), "certificate hash mismatch")
    expected_names = {"abc_a", "abc_b", "identity", "rational_refutation_half"}
    expected_names.update(f"memory_frontier_T{t}" for t in range(2, 7))
    expected_names.update(f"challenge_d{d}_T{t}" for d, t in [(1, 2), (2, 2), (2, 3), (2, 5), (3, 3)])
    require(len(data["cases"]) == 14 and {case["name"] for case in data["cases"]} == expected_names,
            "incomplete campaign: expected exactly the 14 declared cases")
    require(len(data["memory_frontier"]) == 5 and
            {row["horizon"] for row in data["memory_frontier"]} == set(range(2, 7)),
            "incomplete memory frontier: expected horizons 2 through 6")
    checked = [check_case(case) for case in data["cases"]]
    by_name = {case["name"]: case for case in data["cases"]}
    require(len(by_name) == len(data["cases"]), "duplicate case names")
    require(F(by_name["abc_a"]["adaptive"]) == F(1, 2), "abc a control")
    require(F(by_name["abc_b"]["adaptive"]) == F(1, 2), "abc b control")
    require(F(by_name["rational_refutation_half"]["adaptive"]) == F(5, 12), "refutation control")
    for row in data["memory_frontier"]:
        t = row["horizon"]
        lo, hi = F(row["alpha_lower"]), F(row["alpha_upper"])
        require(2 <= t <= 6 and 0 <= lo <= hi <= 1, "bad root interval")
        require(lo ** t <= F(1, 2) <= hi ** t, "root not bracketed")
        elo, ehi = F(1, 2) - (1 - lo) ** t, F(1, 2) - (1 - hi) ** t
        require(elo == F(row["error_lower"]) and ehi == F(row["error_upper"]), "bad error interval")
        require(F(row["achieved"]) == ehi == F(by_name[f"memory_frontier_T{t}"]["adaptive"]),
                "achievable upper bound mismatch")
    check_exhaustive(data["exhaustive"])
    return {"verified_cases": checked, "exhaustive_pairs": 256,
            "certificate_sha256": sha256(encoded).hexdigest(),
            "seconds": round(time.perf_counter() - started, 3),
            "scope": "exact finite certificates; universal theorems remain analytical proofs"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("certificate", nargs="?", type=Path,
                        default=Path(__file__).resolve().parents[1] / "experiments/results/certificate.json")
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.certificate), indent=2))
    except (ValueError, KeyError, TypeError, ZeroDivisionError) as error:
        print(f"CERTIFICATE REJECTED: {error}", file=sys.stderr)
        sys.exit(1)
