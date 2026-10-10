"""Generate exact finite certificates. Run: PYTHONPATH=src python3 -m experiments.run."""

import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import time

from finite_causal import adaptive_distance, open_loop_distance
from finite_causal.examples import (abc_control, fair_predictor, repeated_bit,
                                   independent_guesses, challenge_pair, revealed_table)

ROOT = Path(__file__).resolve().parents[1]


def encode_model(model):
    def encode(value):
        if isinstance(value, F):
            return str(value)
        if isinstance(value, tuple):
            return [encode(v) for v in value]
        return value
    return {"states": list(model.states), "actions": list(model.actions),
            "observations": list(model.observations), "initial": encode(model.initial),
            "kernels": encode(model.kernels)}


def encode_policy(policy):
    return [{"history": [list(pair) for pair in history], "action": action}
            for history, action in sorted(policy.items(), key=lambda item: repr(item[0]))]


def certify(name, left, right):
    adaptive = adaptive_distance(left, right, max_nodes=100_000)
    fixed = open_loop_distance(left, right)
    return {"name": name, "left": encode_model(left), "right": encode_model(right),
            "adaptive": str(adaptive.distance), "open_loop": str(fixed.distance),
            "policy": encode_policy(adaptive.policy), "nodes": adaptive.nodes_evaluated}


def root_interval(horizon, iterations=24):
    low, high = F(1, 2), F(1)
    for _ in range(iterations):
        mid = (low + high) / 2
        if mid ** horizon < F(1, 2):
            low = mid
        else:
            high = mid
    return low, high


def run(output):
    started = time.perf_counter()
    cases = []
    for preparation in ("a", "b"):
        cases.append(certify("abc_" + preparation, abc_control(preparation), fair_predictor()))
    cases.append(certify("identity", repeated_bit(3), repeated_bit(3)))
    cases.append(certify("rational_refutation_half", repeated_bit(2),
                         independent_guesses([F(2, 3), F(3, 4)])))
    frontier = []
    for horizon in range(2, 7):
        low, high = root_interval(horizon)
        p, q = repeated_bit(horizon), independent_guesses([high] * horizon)
        case = certify(f"memory_frontier_T{horizon}", p, q)
        cases.append(case)
        frontier.append({"horizon": horizon, "alpha_lower": str(low), "alpha_upper": str(high),
                         "error_lower": str(F(1, 2) - (1 - low) ** horizon),
                         "error_upper": str(F(1, 2) - (1 - high) ** horizon),
                         "achieved": case["adaptive"]})
    for d, horizon in [(1, 2), (2, 2), (2, 3), (2, 5), (3, 3)]:
        cases.append(certify(f"challenge_d{d}_T{horizon}", *challenge_pair(d, horizon)))

    # Entire stated space: 16 binary terminal tables, all 256 ordered pairs.
    tables = [(bits[:2], bits[2:]) for bits in product((0, 1), repeat=4)]
    gap_count, maximum_ratio, first_gap = 0, F(1), None
    for left_table, right_table in product(tables, repeat=2):
        p, q = revealed_table(left_table), revealed_table(right_table)
        a, o = adaptive_distance(p, q).distance, open_loop_distance(p, q).distance
        if a > o:
            gap_count += 1
            if first_gap is None:
                first_gap = {"left": left_table, "right": right_table,
                             "adaptive": str(a), "open_loop": str(o)}
        if o:
            maximum_ratio = max(maximum_ratio, a / o)
        else:
            assert a == 0
    data = {"schema": 1, "arithmetic": "fractions.Fraction", "seed": None,
            "scope": "Explicit finite examples, plus 256 pairs of binary revealed tables only",
            "cases": cases, "memory_frontier": frontier,
            "exhaustive": {"table_count": 16, "ordered_pairs": 256, "gap_count": gap_count,
                           "maximum_ratio": str(maximum_ratio), "first_gap": first_gap}}
    output.mkdir(parents=True, exist_ok=True)
    encoded = (json.dumps(data, indent=2, sort_keys=True) + "\n").encode()
    (output / "certificate.json").write_bytes(encoded)
    inputs = sorted(list((ROOT / "src").rglob("*.py")) + [Path(__file__).resolve()])
    record = {"python": platform.python_version(), "platform": platform.platform(),
              "command": "PYTHONPATH=src python3 -m experiments.run", "workers": 1,
              "elapsed_seconds": time.perf_counter() - started,
              "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "certificate_sha256": sha256(encoded).hexdigest(),
              "source_sha256": {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                                for path in inputs}}
    (output / "run.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"cases": len(cases), "exhaustive": data["exhaustive"],
                      "seconds": round(record["elapsed_seconds"], 3),
                      "sha256": record["certificate_sha256"]}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "experiments/results")
    run(parser.parse_args().output)
