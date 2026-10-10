"""Independent rational checker of nonuniform witnesses and entropy duals.

Only standard library. No imports from src or the experiment/generator code.
Universal class exclusion uses the separately proved entropy-dual and initial
LP lemmas. Float search values are neither trusted nor read by this checker.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import sys

PAIRS = ((0, 1), (0, 2), (1, 2))
TARGETS = ((F(1, 2), F(1, 3), F(1, 6)), (F(4, 5), F(3, 20), F(1, 20)),
           (F(1, 2), F(1, 4), F(1, 4)), (F(2, 5), F(7, 20), F(1, 4)),
           (F(9, 20), F(3, 10), F(1, 4)))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(type(value) is str and len(value) < 10000, "exact rational string required")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("invalid rational") from None
    require(str(result) == value, "noncanonical rational")
    return result


def lp_vertices(coefficients, target):
    positive = [i for i, c in enumerate(coefficients) if c > 0]
    best = F(0)
    for size in range(len(positive)+1):
        for saturated in combinations(positive, size):
            spent = sum((target[i]/coefficients[i] for i in saturated), F(0))
            if spent <= 1:
                base = sum((target[i] for i in saturated), F(0))
                best = max(best, base)
                for partial in set(positive)-set(saturated):
                    best = max(best, base+min(target[partial], (1-spent)*coefficients[partial]))
    return best


def check_witness(data, expected_target, horizon):
    target = list(map(rational, data["target"]))
    require(tuple(target) == expected_target and min(target) > 0 and sum(target) == 1, "wrong source preparation")
    require(type(data["m"]) is int and data["m"] == 2 and type(data["N"]) is int
            and data["N"] == horizon-1 and type(data["horizon"]) is int and data["horizon"] == horizon,
            "wrong memory or horizon")
    require(data["actions"] == [0] and type(data["actions"][0]) is int and data["external_clock"] is True
            and type(data["initial_state"]) is int and data["initial_state"] == 0, "wrong operational interface")
    require(data["pair_order"] == [list(pair) for pair in PAIRS]
            and all(type(i) is int for pair in data["pair_order"] for i in pair), "wrong pair definitions")
    counts = data["pair_counts"]
    require(len(counts) == 3 and all(type(v) is int and v >= 0 for v in counts)
            and sum(counts) == horizon-1, "wrong partition histogram")
    biases = list(map(rational, data["pair_first_label_probabilities"]))
    require(len(biases) == 3 and all(0 <= p <= 1 for p in biases), "invalid emission probability")
    alpha = list(map(rational, data["first_label_probabilities"]))
    require(len(alpha) == 3 and min(alpha) >= 0 and sum(alpha) == 1, "unnormalized initial law")
    # Each cut has a two-label block with row (p,1-p), and one singleton
    # emitting with probability one. Its next state is determined by the next
    # partition and its output; there are exactly two persistent states.
    coefficients = [F(1)]*3
    for (a, b), count, p in zip(PAIRS, counts, biases):
        coefficients[a] *= p**count
        coefficients[b] *= (1-p)**count
    diagonal = [a*c for a, c in zip(alpha, coefficients)]
    require(list(map(rational, data["diagonal_coefficients"])) == coefficients
            and list(map(rational, data["diagonal_probabilities"])) == diagonal, "wrong diagonal products")
    overlap = sum(min(p, q) for p, q in zip(target, diagonal))
    require(overlap == rational(data["overlap"]) == lp_vertices(coefficients, target), "wrong initial LP optimum")
    require(1-overlap == rational(data["distance"]), "wrong total variation")
    saturated = [i for i in range(3) if diagonal[i] >= target[i]]
    require(data["saturated_labels"] == saturated and all(type(i) is int for i in data["saturated_labels"]),
            "wrong saturated labels")
    balanced = any(counts[j] == 0 and abs(counts[(j+1)%3]-counts[(j+2)%3]) <= 1 for j in range(3))
    require(type(data["balanced_star"]) is bool and data["balanced_star"] == balanced, "wrong balanced classification")
    return overlap


def check_exclusion(data):
    target = tuple(map(rational, data["target"]))
    require(target == TARGETS[2] and type(data["horizon"]) is int and data["horizon"] == 3, "wrong exclusion target")
    threshold = rational(data["overlap_threshold"])
    require(threshold == check_witness(data["witness"], target, 3) == F(1207, 1600), "wrong witness threshold")
    require(threshold > sum(sorted(target, reverse=True)[:2]), "at most one full diagonal was not excluded")
    expected = {(counts, partial) for counts in ((0, 1, 1), (1, 0, 1), (1, 1, 0)) for partial in range(3)}
    seen = set()
    for item in data["dual_witnesses"]:
        counts = tuple(item["counts"])
        partial = item["partial_label"]
        require(all(type(c) is int for c in counts) and type(partial) is int, "invalid dual indices")
        key = (counts, partial)
        require(key in expected and key not in seen, "unexpected or duplicate dual case")
        seen.add(key)
        requirements = list(target)
        requirements[partial] = threshold-sum(target[i] for i in range(3) if i != partial)
        require(list(map(rational, item["requirements"])) == requirements and min(requirements) > 0,
                "wrong coverage requirements")
        weights = item["weight_numerators"]
        require(len(weights) == 3 and all(type(w) is int and 1 <= w <= 20000 for w in weights), "invalid dual weights")
        total = sum(weights)
        numerator, denominator = total**total, 1
        for d, w in zip(requirements, weights):
            numerator *= d.numerator**w
            denominator *= d.denominator**w * w**(3*w)
        for (a, b), count in zip(PAIRS, counts):
            for block_mass in (weights[a]+weights[b], weights[3-a-b]):
                numerator *= block_mass**(count*block_mass)
        require(numerator > denominator, "dual does not prove capacity strictly above one")
    require(seen == expected, "missing balanced histogram or partial-label dual")
    return {"strict_balanced_distance_lower_bound": "393/1600", "witness_distance": "393/1600",
            "complete_histograms": 3, "complete_partial_label_choices": 3, "dual_witnesses": len(seen),
            "scope": "balanced partition class globally suboptimal, conditional on analytical entropy and LP lemmas"}


def verify(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 3000000, "certificate too large")
    data = json.loads(raw)
    require(data["schema"] == "nonuniform-witnesses-v1" and len(data["cases"]) == 40, "wrong schema or missing cases")
    for row, (index, horizon) in zip(data["cases"], ((i, t) for i in range(5) for t in range(3, 11))):
        require(type(row["preparation_index"]) is int and row["preparation_index"] == index
                and type(row["horizon"]) is int and row["horizon"] == horizon, "wrong case ordering")
        best = check_witness(row["best"], TARGETS[index], horizon)
        balanced = check_witness(row["balanced_comparison"], TARGETS[index], horizon)
        require(row["balanced_comparison"]["balanced_star"], "comparison is not balanced")
        require(rational(row["exact_gain_over_comparison_witness"]) == best-balanced, "wrong finite witness gain")
    return {"verified": True, "nonuniform_instances": 40, "verified_witnesses": 81,
            "balanced_exclusion": check_exclusion(data["balanced_exclusion"]),
            "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "witnesses and one strict balanced-class exclusion; no overall continuous optimum inferred"}


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1]/"experiments/round5/certificate.json"
    print(json.dumps(verify(path), indent=2))
