"""Independent exact hidden-path checker; imports no generator or src module."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

try:
    from .verify_search import check_model
except ImportError:
    from verify_search import check_model


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(isinstance(value, str), "exact rational string required")
    value = F(value)
    require(0 <= value <= 1, "invalid probability")
    return value


def verify(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    require(data["schema"] == "round4-cycle12-v1", "wrong schema")
    require(data["states"] == 2 and data["alphabet_size"] == 12 and data["horizon"] == 4
            and data["actions"] == [0], "wrong interface")
    initial = list(map(rational, data["initial_state"]))
    require(initial == [F(1), F(0)], "wrong preparation")
    kernels = [[[[rational(p) for p in outcome] for outcome in row] for row in layer]
               for layer in data["kernels"]]
    require(len(kernels) == 4, "wrong horizon")
    for layer in kernels:
        require(len(layer) == 2, "wrong number of states")
        for row in layer:
            require(len(row) == 12 and all(len(outcome) == 2 for outcome in row), "wrong row dimensions")
            require(sum(sum(outcome) for outcome in row) == 1, "unnormalized row")
    diagonal = []
    for symbol in range(12):
        mass = F(0)
        for states in product(range(2), repeat=5):
            p = initial[states[0]]
            for t in range(4):
                p *= kernels[t][states[t]][symbol][states[t + 1]]
            mass += p
        diagonal.append(mass)
    require(diagonal == [F(1, 12)] * 3 + [F(0)] * 9, "wrong diagonal probabilities")
    require(diagonal == list(map(F, data["diagonal_probabilities"])), "claimed diagonals differ")
    overlap = sum(min(F(1, 12), p) for p in diagonal)
    require(overlap == F(data["overlap"]) == F(1, 4), "wrong overlap")
    require(1 - overlap == F(data["distance"]) == F(3, 4), "wrong total variation")
    alpha = list(map(rational, data["initial_symbol_probabilities"]))
    require(alpha == [F(1, 3)] * 3, "wrong initial symbol probabilities")
    emissions = [list(map(rational, row)) for row in data["emission_probabilities"]]
    declared_values, declared_diagonal, declared_overlap = check_model(
        12, 4, data["partitions"], emissions, alpha, data["kernels"])
    require(declared_diagonal == diagonal and declared_overlap == overlap,
            "declared normal form disagrees with independent path calculation")
    values = list(map(rational, data["diagonal_coefficients"]))
    require(values == declared_values == [F(1, 4)] * 3
            and all(alpha[i] * values[i] == diagonal[i] for i in range(3)),
            "wrong diagonal coefficients")
    require(sum(1 / c for c in values) == F(data["three_full_masses_cost"]) == 12, "wrong full mass cost")
    require(F(data["fixed_partition_three_full_masses_cost"]) == 1 + 2 ** 4 == 17,
            "wrong fixed partition cost")
    return {"verified": True, "distance": "3/4", "diagonal_probabilities": list(map(str, diagonal)),
            "coefficient_cost": "12", "fixed_partition_cost_formula": "17",
            "scope": "feasible witness and arithmetic formulas; universal optimality is analytical",
            "certificate_sha256": sha256(raw).hexdigest()}


if __name__ == "__main__":
    print(json.dumps(verify(Path(__file__).with_name("cycle12_certificate.json")), indent=2))
