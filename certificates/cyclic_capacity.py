"""Independent sparse law checker, using only the Python standard library.

This checks finite witnesses plus the arithmetic premises/conclusions of the
entropy capacity theorem. It does not mechanically prove its universal bound.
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


def probability(value):
    require(type(value) is str, "probability requires an exact rational string")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("invalid rational probability") from None
    require(str(result) == value and 0 < result <= 1, "sparse probabilities must be canonical and positive")
    return result


def verify_case(case, expected):
    k = integer(case["useful_labels"], 1, 6, "useful label count")
    m = integer(case["states"], 1, 4, "state count")
    cuts = integer(case["cuts"], 1, 5, "cut count")
    n = integer(case["alphabet_size"], k, 540, "alphabet size")
    require((k, m, cuts, n) == expected, "unexpected capacity case")
    require(integer(case["horizon"], 2, 6, "horizon") == cuts+1, "wrong horizon")
    require(case["actions"] == [0] and type(case["actions"][0]) is int, "wrong action interface")
    require(type(case["initial_state"]) is int and case["initial_state"] == 0, "wrong initial state")
    require(case["preparations"] == "single fixed preparation", "wrong preparation contract")
    q, r = divmod(k, m)
    large = r*(q+1)
    require(q >= 1 and 0 < r < m and (cuts*large) % k == 0, "arithmetic equality condition fails")
    d = cuts*large//k
    a = k*q**(cuts-d)*(q+1)**d
    static_cost = (m-r)*q**(cuts+1)+r*(q+1)**(cuts+1)
    expected_arithmetic = {"q": q, "r": r, "L": large, "D": d, "A": a, "static_cost": static_cost}
    require(case["arithmetic"] == expected_arithmetic
            and all(type(v) is int for v in case["arithmetic"].values()), "wrong arithmetic claims")
    require(n == a < static_cost, "wrong alphabet threshold or static cost comparison")
    partitions = case["partitions"]
    require(len(partitions) == cuts, "wrong partition count")
    assignments = []
    counts = [0]*k
    for part in partitions:
        require(len(part) == m, "partition exceeds state budget")
        flat = [label for block in part for label in block]
        require(all(type(label) is int for label in flat) and sorted(flat) == list(range(k)),
                "partition does not cover each useful label exactly once")
        sizes = sorted(map(len, part))
        require(sizes == [q]*(m-r)+[q+1]*r, "partition block sizes are not balanced")
        assignment = {}
        for state, block in enumerate(part):
            for label in block:
                assignment[label] = state
                counts[label] += len(block) == q+1
        assignments.append(assignment)
    require(counts == [d]*k and case["large_block_counts"] == counts
            and all(type(v) is int for v in case["large_block_counts"]), "unbalanced label ambiguity counts")

    def parse_outcome(entry):
        require(type(entry) is list and len(entry) == 3, "outcome must have three fields")
        label = integer(entry[0], 0, k-1, "emitted useful label")
        state = integer(entry[1], 0, m-1, "destination state")
        return label, state, probability(entry[2])

    initial = list(map(parse_outcome, case["initial_joint"]))
    require(len(initial) == k and sorted(label for label, _, _ in initial) == list(range(k)),
            "wrong initial support")
    require(sum(p for _, _, p in initial) == 1, "initial law is not normalized")
    for label, dest, mass in initial:
        require(dest == assignments[0][label] and mass == F(1, k), "wrong joint initial law")
    require(len(case["emission_layers"]) == cuts, "wrong emission horizon")
    kernels = []
    for t, layer in enumerate(case["emission_layers"]):
        require(len(layer) == m, "wrong kernel state count")
        parsed = []
        for state, row in enumerate(layer):
            outcomes = list(map(parse_outcome, row))
            require(sorted(label for label, _, _ in outcomes) == sorted(partitions[t][state]),
                    "row emits labels outside its block or repeats an outcome")
            require(sum(p for _, _, p in outcomes) == 1, "emission row is not normalized")
            for label, dest, mass in outcomes:
                require(mass == F(1, len(partitions[t][state])), "nonuniform block emission")
                require(dest == (assignments[t+1][label] if t+1 < cuts else 0), "wrong update state")
            parsed.append(outcomes)
        kernels.append(parsed)
    law = {}

    def visit(word, state, mass):
        if len(word) == cuts+1:
            law[word] = law.get(word, F(0)) + mass
            return
        for label, dest, probability_value in kernels[len(word)-1][state]:
            visit(word+(label,), dest, mass*probability_value)

    for label, state, mass in initial:
        visit((label,), state, mass)
    require(sum(law.values()) == 1, "full word law is not normalized")
    diagonal = [law.get((i,)*(cuts+1), F(0)) for i in range(k)]
    require(diagonal == [F(1, n)]*k, "each useful diagonal must equal 1/n")
    require(case["diagonal_probabilities"] == list(map(str, diagonal)), "claimed diagonal differs")
    require(type(case["ignored_diagonal_count"]) is int and case["ignored_diagonal_count"] == n-k,
            "wrong ignored diagonal count")
    # Direct L1 sum over the union of Q's sparse support and the source's n constants.
    l1 = F(n-k, n)
    for word, mass in law.items():
        source_mass = F(1, n) if len(set(word)) == 1 else F(0)
        l1 += abs(mass-source_mass)
    distance = l1/2
    require(distance == F(case["distance"]) == 1-F(k, n), "wrong direct total variation")
    require(F(case["overlap"]) == F(k, n), "wrong overlap")
    require(type(case["law_support_size"]) is int and case["law_support_size"] == len(law), "wrong law support size")
    law_data = [[list(word), str(mass)] for word, mass in sorted(law.items())]
    digest = sha256(json.dumps(law_data, separators=(",", ":")).encode()).hexdigest()
    require(case["law_sha256"] == digest, "full sparse law digest differs")
    return {"K": k, "m": m, "N": cuts, "n": n, "distance": str(distance),
            "law_support_size": len(law), "static_cost": static_cost,
            "arithmetic_equality_condition": True, "law_sha256": digest}


def verify(path):
    raw = Path(path).read_bytes()
    require(len(raw) <= 2000000, "certificate exceeds size bound")
    data = json.loads(raw)
    require(data["schema"] == "cyclic-capacity-examples-v1", "wrong schema")
    require(len(data["cases"]) == 4, "exactly four cases required")
    parameters = ((4, 3, 2, 8), (3, 2, 3, 12), (6, 4, 3, 24), (5, 2, 5, 540))
    results = [verify_case(case, expected) for case, expected in zip(data["cases"], parameters)]
    return {"verified": True, "cases": results, "certificate_sha256": sha256(raw).hexdigest(),
            "scope": "finite laws and arithmetic verified; global optimality relies on proofs/entropy_capacity.md"}


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parents[1] / "experiments/round4/capacity_examples.json"
    print(json.dumps(verify(path), indent=2))
