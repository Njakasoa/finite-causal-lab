"""Independent Fraction checker, importing neither src nor the witness generator."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(isinstance(value, str), "probability must be a rational string")
    return F(value)


def verify(path):
    encoded = path.read_bytes()
    data = json.loads(encoded)
    require(data["schema"] == "round2-switching-witness-v1", "unknown schema")
    require(data["horizon"] == 3 and data["actions"] == [0], "wrong horizon/actions")
    require(data["states"] == [0, 1] and data["observations"] == [0, 1, 2], "wrong states/outputs")
    initial = [rational(p) for p in data["initial"]]
    require(len(initial) == 2 and sum(initial) == 1 and min(initial) >= 0, "invalid initial distribution")
    kernels = [[[[rational(p) for p in outcome] for outcome in row] for row in layer]
               for layer in data["kernels"]]
    require(len(kernels) == 3, "wrong number of kernels")
    for layer in kernels:
        require(len(layer) == 2, "wrong state dimension")
        for row in layer:
            require(len(row) == 3 and all(len(outcome) == 2 for outcome in row), "wrong row dimensions")
            require(min(p for outcome in row for p in outcome) >= 0, "negative probability")
            require(sum(sum(outcome) for outcome in row) == 1, "unnormalized kernel")
    laws = {}
    for ys in product(range(3), repeat=3):
        value = F(0)
        for states in product(range(2), repeat=4):
            probability = initial[states[0]]
            for t, y in enumerate(ys):
                probability *= kernels[t][states[t]][y][states[t + 1]]
            value += probability
        laws["".join(map(str, ys))] = value
    require(sum(laws.values()) == 1, "unnormalized path law")
    target = {key: F(value) for key, value in data["target"].items()}
    require(target == {"000": F(1, 3), "111": F(1, 3), "222": F(1, 3)}, "wrong target")
    distance = sum(abs(target.get(word, 0) - value) for word, value in laws.items()) / 2
    require(distance == F(data["distance"]) == F(47, 144), "wrong distance")
    require(1 - distance == F(data["overlap"]) == F(97, 144), "wrong overlap")
    require([laws[str(i) * 3] for i in range(3)] == list(map(F, data["diagonal_probabilities"])), "wrong diagonal masses")
    lo = F(data["comparison"]["alpha_strict_lower"])
    bound = F(1, 3) - F(2, 3) * (1 - lo) ** 3
    require(0 < lo < 1 and lo ** 3 < F(1, 2), "invalid root bound")
    require(bound == F(data["comparison"]["class_error_strict_lower"]) > distance, "strict separation not verified")
    return {"verified": True, "distance": str(distance), "diagonals": [str(laws[str(i)*3]) for i in range(3)],
            "strict_comparison_to_analytical_formula": True,
            "note": "global optimality of the static class is a separate analytical theorem",
            "certificate_sha256": sha256(encoded).hexdigest()}


if __name__ == "__main__":
    print(json.dumps(verify(Path(__file__).with_name("switching_witness.json")), indent=2))
