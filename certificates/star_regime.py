"""Exact independent checker for conditional long-horizon star selection.

No src, discovery code, floating-point arithmetic or transcript DP is imported.
Analytical lemmas are assumptions of this finite certificate, not proved here.
"""

from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value, lower, upper, name):
    require(type(value) is int and lower <= value <= upper, "invalid "+name)
    return value


def rational(value):
    require(type(value) is str and len(value) <= 10000, "exact rational string required")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("invalid rational") from None
    require(str(result) == value, "noncanonical rational")
    return result


def verify_case(case, expected):
    n = integer(case["n"], 2, 12, "alphabet size")
    m = integer(case["m"], 1, 3, "memory budget")
    cuts = integer(case["N"], 1, 200, "cut count")
    require((n, m) == expected and n > m, "wrong target instance")
    require(integer(case["horizon"], 2, 201, "horizon") == cuts+1, "wrong horizon")
    require(case["actions"] == [0] and type(case["actions"][0]) is int, "wrong action interface")
    require(case["external_clock"] is True and case["persistent_states"] == list(range(m))
            and all(type(s) is int for s in case["persistent_states"]), "wrong memory accounting")
    require(case["preparation"] == "one fixed preparation; fresh local randomness only", "wrong preparation contract")
    left, right = (m+1)**(m+1)*4**cuts, n**(m+1)
    require(left > right and type(case["full_exclusion_left"]) is int and case["full_exclusion_left"] == left
            and type(case["full_exclusion_right"]) is int and case["full_exclusion_right"] == right,
            "m+1 full diagonals are not excluded by the stated criterion")
    js = []
    j = 1
    while 4**j*m**m < n**m:
        js.append(j)
        j += 1
    require(case["admissible_J"] == js and all(type(v) is int for v in case["admissible_J"]),
            "incomplete admissible full/full pair counts")
    require(type(case["excluded_next_J"]) is int and case["excluded_next_J"] == j
            and 4**j*m**m >= n**m, "missing exclusion of larger J")
    require(not js or cuts > max(js), "nonpositive rare/full cut count")
    counts = case["counts"]
    require(len(counts) == m and all(type(v) is int and 0 <= v <= cuts for v in counts)
            and sum(counts) == cuts, "wrong star pairing counts")
    require(counts == [cuts//m+(i < cuts % m) for i in range(m)], "counts are not balanced")
    schedule = case["pair_schedule"]
    require(len(schedule) == cuts and all(type(s) is int and 0 <= s < m for s in schedule)
            and [schedule.count(i) for i in range(m)] == counts, "wrong pair schedule")
    p = list(map(rational, case["full_emission_probabilities"]))
    require(len(p) == m and all(0 < value <= 1 for value in p)
            and all(p[i] < 1 for i in range(m) if counts[i]), "invalid star row probability")
    alpha = list(map(rational, case["initial_symbol_probabilities"]))
    require(len(alpha) == m+1 and all(value > 0 for value in alpha) and sum(alpha) == 1,
            "initial symbol law is not strictly positive and normalized")
    # Full label i+1 is in state i; at each cut its state emits either itself
    # alone or itself/rare with probabilities p_i,1-p_i. Every row sums to one.
    full = [alpha[i+1]*p[i]**counts[i] for i in range(m)]
    require(full == [F(1, n)]*m and case["full_diagonal_probabilities"] == list(map(str, full)),
            "full diagonal masses differ from 1/n")
    rare = alpha[0]
    for i in schedule:
        rare *= 1-p[i]
    require(0 < rare < F(1, n) and rare == rational(case["rare_diagonal_probability"]),
            "wrong rare diagonal mass")
    require(rational(case["overlap"]) == F(m, n)+rare
            and rational(case["distance"]) == 1-F(m, n)-rare, "wrong witness TV")
    require(len(case["comparisons"]) == len(js), "missing root comparison")
    for item, j in zip(case["comparisons"], js):
        degree = cuts-j
        require(type(item["J"]) is int and item["J"] == j and type(item["L"]) is int
                and item["L"] == degree, "wrong J or root degree")
        c = F(4**j*m**m, n**m)
        require(rational(item["c"]) == c and 0 < c < 1, "wrong root radicand")
        lower, upper = rational(item["root_lower"]), rational(item["root_upper"])
        require(type(item["bisection_steps"]) is int and item["bisection_steps"] == 80
                and upper-lower == F(1, 2**80), "wrong root bracket precision")
        require(0 <= lower <= upper <= 1 and lower**degree <= c <= upper**degree,
                "root bracket is not valid")
        require(rare > (1-lower)**degree, "star witness does not strictly beat the bound")
    return {"n": n, "m": m, "N": cuts, "admissible_J": js,
            "rare_diagonal_probability": str(rare), "distance": str(1-F(m, n)-rare),
            "conditional_star_class_selection": True}


def verify(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 2000000, "certificate exceeds size bound")
    data = json.loads(raw)
    require(data["schema"] == "long-horizon-star-regime-v1" and len(data["cases"]) == 4,
            "wrong schema or missing cases")
    cases = [verify_case(case, pair) for case, pair in zip(data["cases"], ((5, 2), (8, 2), (12, 2), (8, 3)))]
    return {"verified": True, "cases": cases, "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "exact witnesses and inequalities; class selection conditional on proofs/long_horizon_star.md",
            "minimal_horizon_proved": False, "algebraic_optimum_formalized": False}


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1] / "experiments/round4/star_regime_certificates.json"
    print(json.dumps(verify(path), indent=2))
