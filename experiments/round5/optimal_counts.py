"""Exact interval certificates for all encounter counts in forty instances.

Floating point only proposes an alpha bracket. Rational inequalities certify
each scalar root bracket and the strict separation of the winning count.
"""

import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path
import time

TARGETS = ((F(1, 2), F(1, 3), F(1, 6)), (F(4, 5), F(3, 20), F(1, 20)),
           (F(1, 2), F(1, 4), F(1, 4)), (F(2, 5), F(7, 20), F(1, 4)),
           (F(9, 20), F(3, 10), F(1, 4)))


def approximate_alpha(target, counts):
    def bias(alpha, weight, count):
        if not count:
            return 1.0
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo+hi)/2
            if mid+(alpha/weight)*mid**(count+1) <= 1:
                lo = mid
            else:
                hi = mid
        return (lo+hi)/2

    lo, hi = 0.0, float(target[-1])
    for _ in range(60):
        alpha = (lo+hi)/2
        total = alpha+sum(float(w)/bias(alpha, float(w), r)**r for w, r in zip(target[:2], counts))
        if total <= 1:
            lo = alpha
        else:
            hi = alpha
    return (lo+hi)/2


def bias_bracket(alpha, weight, count):
    if not count:
        return F(1), F(1)
    lo, hi = F(0), F(1)
    for _ in range(80):
        mid = (lo+hi)/2
        if mid+(alpha/weight)*mid**(count+1) <= 1:
            lo = mid
        else:
            hi = mid
    return lo, hi


def count_certificate(target, counts):
    proposal = approximate_alpha(target, counts)
    scale = 10**10
    center = math.floor(proposal*scale)
    alo, ahi = F(center-1, scale), F(center+2, scale)
    if not 0 < alo < ahi < target[-1]:
        raise ValueError("proposed bracket is outside the admissible alpha interval")
    roots_at_lo = [bias_bracket(alo, weight, count) for weight, count in zip(target[:2], counts)]
    roots_at_hi = [bias_bracket(ahi, weight, count) for weight, count in zip(target[:2], counts)]
    budget_lo_upper = alo+sum(w/lower**r for w, r, (lower, upper) in zip(target[:2], counts, roots_at_lo))
    budget_hi_lower = ahi+sum(w/upper**r for w, r, (lower, upper) in zip(target[:2], counts, roots_at_hi))
    if not budget_lo_upper <= 1 <= budget_hi_lower:
        raise ValueError("proposed alpha bracket is not certified by exact budget inequalities")
    lower_gain, upper_gain = alo, ahi
    for r, (_, lo_upper), (hi_lower, _) in zip(counts, roots_at_lo, roots_at_hi):
        lower_gain *= (1-lo_upper)**r
        upper_gain *= (1-hi_lower)**r
    return {"counts": list(counts), "alpha_lower": str(alo), "alpha_upper": str(ahi),
            "roots_at_alpha_lower": [[str(lo), str(hi)] for lo, hi in roots_at_lo],
            "roots_at_alpha_upper": [[str(lo), str(hi)] for lo, hi in roots_at_hi],
            "gain_lower": str(lower_gain), "gain_upper": str(upper_gain)}


def build():
    cases = []
    for index, target in enumerate(TARGETS):
        for horizon in range(3, 11):
            cuts = horizon-1
            counts = [count_certificate(target, (r, cuts-r)) for r in range(cuts+1)]
            winner = max(range(cuts+1), key=lambda r: F(counts[r]["gain_lower"]))
            lower, upper = F(counts[winner]["gain_lower"]), F(counts[winner]["gain_upper"])
            if not all(lower > F(row["gain_upper"]) for r, row in enumerate(counts) if r != winner):
                raise ValueError(f"count intervals overlap for {(target, horizon)}")
            cases.append({"preparation_index": index, "target": list(map(str, target)), "m": 2,
                          "horizon": horizon, "N": cuts, "count_certificates": counts,
                          "optimal_first_count": winner, "optimal_counts": [winner, cuts-winner],
                          "optimal_gain_interval": [str(lower), str(upper)],
                          "optimal_distance_interval": [str(target[-1]-upper), str(target[-1]-lower)],
                          "static_optimal": winner == 0,
                          "strict_dynamic_gain_over_static": winner != 0})
    return {"schema": "nonuniform-optimal-counts-v1", "cases": cases, "root_bisection_steps": 80,
            "alpha_grid_denominator": 10**10,
            "scope": "global optimal count and TV interval conditional on the analytical nonuniform one-missing-state theorem",
            "theorem_reference": "proofs/nonuniform_one_missing_state.md",
            "proposal": "floating scalar bisection only proposes endpoints; every inequality is checked exactly"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    data = build()
    encoded = json.dumps(data, indent=2, sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(encoded)
        print(json.dumps({"cases": len(data["cases"]), "elapsed_seconds": time.monotonic()-start,
                          "optimal_counts": [[case["preparation_index"], case["horizon"], case["optimal_counts"]]
                                             for case in data["cases"]]}, indent=2))
    else:
        print(encoded, end="")
