"""Independent exact interval checker for nonuniform encounter-count optima.

No experiment, src, logarithm, floating arithmetic, or optimizer imports.
Global scope is conditional on proofs/nonuniform_one_missing_state.md.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

TARGETS = ((F(1, 2), F(1, 3), F(1, 6)), (F(4, 5), F(3, 20), F(1, 20)),
           (F(1, 2), F(1, 4), F(1, 4)), (F(2, 5), F(7, 20), F(1, 4)),
           (F(9, 20), F(3, 10), F(1, 4)))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(type(value) is str and len(value) < 5000, "exact bounded rational string required")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("invalid rational") from None
    require(str(result) == value, "noncanonical rational")
    return result


def roots(raw, alpha, target, counts):
    require(type(raw) is list and len(raw) == 2, "two emission root intervals required")
    answer = []
    for entry, weight, count in zip(raw, target[:2], counts):
        require(type(entry) is list and len(entry) == 2, "invalid root bracket")
        lo, hi = map(rational, entry)
        if count == 0:
            require(lo == hi == 1, "zero-count emission must equal one")
        else:
            require(0 < lo < hi < 1 and hi-lo == F(1, 2**80), "wrong emission root precision")
            require(lo+(alpha/weight)*lo**(count+1) <= 1 <= hi+(alpha/weight)*hi**(count+1),
                    "emission polynomial root is outside bracket")
        answer.append((lo, hi))
    return answer


def check_count(row, target, expected_counts):
    counts = row["counts"]
    require(counts == expected_counts and all(type(r) is int for r in counts), "missing or incorrect encounter count")
    alo, ahi = rational(row["alpha_lower"]), rational(row["alpha_upper"])
    require(0 < alo < ahi < target[-1], "invalid alpha bracket")
    at_lo = roots(row["roots_at_alpha_lower"], alo, target, counts)
    at_hi = roots(row["roots_at_alpha_upper"], ahi, target, counts)
    # The left expression is an upper bound on the scalar budget at alpha_lo;
    # the right is a lower bound at alpha_hi, proving the alpha-root enclosure.
    budget_lo_upper = alo+sum(w/lo**r for w, r, (lo, hi) in zip(target[:2], counts, at_lo))
    budget_hi_lower = ahi+sum(w/hi**r for w, r, (lo, hi) in zip(target[:2], counts, at_hi))
    require(budget_lo_upper <= 1 <= budget_hi_lower, "alpha-root budget inequalities failed")
    lower, upper = alo, ahi
    for r, (lo_l, lo_u), (hi_l, hi_u) in zip(counts, at_lo, at_hi):
        lower *= (1-lo_u)**r
        upper *= (1-hi_l)**r
    require(0 < lower <= upper < target[-1], "gain interval outside admissible range")
    require(rational(row["gain_lower"]) == lower and rational(row["gain_upper"]) == upper,
            "gain endpoints do not follow from root enclosures")
    return lower, upper


def verify(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 3000000, "certificate too large")
    data = json.loads(raw)
    require(data["schema"] == "nonuniform-optimal-counts-v1" and len(data["cases"]) == 40,
            "wrong schema or missing instances")
    require(type(data["root_bisection_steps"]) is int and data["root_bisection_steps"] == 80,
            "wrong root precision metadata")
    require(type(data["alpha_grid_denominator"]) is int and data["alpha_grid_denominator"] == 10**10,
            "wrong alpha proposal grid metadata")
    winners = []
    for case, (index, horizon) in zip(data["cases"], ((i, t) for i in range(5) for t in range(3, 11))):
        target = TARGETS[index]
        cuts = horizon-1
        require(type(case["preparation_index"]) is int and case["preparation_index"] == index
                and tuple(map(rational, case["target"])) == target, "wrong preparation")
        require(type(case["horizon"]) is int and case["horizon"] == horizon and type(case["N"]) is int
                and case["N"] == cuts and type(case["m"]) is int and case["m"] == 2, "wrong horizon or state budget")
        require(len(case["count_certificates"]) == cuts+1, "not all encounter allocations covered")
        intervals = [check_count(row, target, [r, cuts-r]) for r, row in enumerate(case["count_certificates"])]
        selected = case["optimal_first_count"]
        require(type(selected) is int and 0 <= selected <= cuts, "invalid selected count")
        require(case["optimal_counts"] == [selected, cuts-selected]
                and all(type(r) is int for r in case["optimal_counts"]), "inconsistent selected counts")
        lower, upper = intervals[selected]
        require(all(lower > candidate_upper for r, (_, candidate_upper) in enumerate(intervals) if r != selected),
                "selected gain interval does not strictly beat every other count")
        require(list(map(rational, case["optimal_gain_interval"])) == [lower, upper], "wrong optimal gain enclosure")
        require(list(map(rational, case["optimal_distance_interval"])) == [target[-1]-upper, target[-1]-lower],
                "wrong optimal TV enclosure")
        require(type(case["static_optimal"]) is bool and case["static_optimal"] == (selected == 0)
                and type(case["strict_dynamic_gain_over_static"]) is bool
                and case["strict_dynamic_gain_over_static"] == (selected != 0), "wrong static comparison")
        winners.append({"preparation_index": index, "horizon": horizon, "optimal_counts": [selected, cuts-selected],
                        "static_optimal": selected == 0})
    return {"verified": True, "certified_global_optima": 40, "optimal_counts": winners,
            "static_optimal_instances": sum(row["static_optimal"] for row in winners),
            "strict_dynamic_gain_instances": sum(not row["static_optimal"] for row in winners),
            "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "global count optima and TV intervals conditional on the analytical scalar characterization; no compiled proof"}


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]/"experiments/round5/optimal_counts.json"
    print(json.dumps(verify(path), indent=2))
