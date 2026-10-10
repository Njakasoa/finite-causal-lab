"""Independent exact checks of discovered witnesses, never global optima.

No imports from src, normal_form, or the discovery code. The initial LP is
verified by enumerating all its vertices, independently of greedy selection.
"""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def probability(value):
    require(isinstance(value, str), "probability must be a rational string")
    result = F(value)
    require(0 <= result <= 1, "probability outside [0,1]")
    return result


def check_model(n, horizon, partitions, emissions, alpha, raw_kernels):
    require(type(n) is int and 2 <= n <= 12 and type(horizon) is int and 2 <= horizon <= 4,
            "unsupported bounded interface")
    k = len(alpha)
    require(2 <= k <= n and sum(alpha) == 1, "invalid initial symbol distribution")
    require(len(partitions) == len(emissions) == horizon - 1, "wrong number of cuts")
    for part, row in zip(partitions, emissions):
        require(len(part) == len(row) == k and set(part) == {0, 1}
                and all(type(b) is int for b in part), "invalid partition")
        for b in (0, 1):
            require(sum(row[i] for i in range(k) if part[i] == b) == 1,
                    "emission block is not normalized")
    kernels = [[[[probability(p) for p in outcome] for outcome in row] for row in layer]
               for layer in raw_kernels]
    require(len(kernels) == horizon, "wrong kernel horizon")
    for t, layer in enumerate(kernels):
        require(len(layer) == 2, "wrong state count")
        for state, row in enumerate(layer):
            require(len(row) == n and all(len(outcome) == 2 for outcome in row), "wrong row size")
            require(sum(sum(outcome) for outcome in row) == 1, "unnormalized kernel row")
            for label, outcome in enumerate(row):
                for dest, mass in enumerate(outcome):
                    expected = F(0)
                    if label < k:
                        if t == 0 and dest == partitions[0][label]:
                            expected = alpha[label]
                        elif t > 0 and partitions[t-1][label] == state:
                            destination = 0 if t == horizon - 1 else partitions[t][label]
                            if destination == dest:
                                expected = emissions[t-1][label]
                    require(mass == expected, "kernel disagrees with declared partition model")
    diagonal = []
    for symbol in range(n):
        mass = F(0)
        for hidden in product((0, 1), repeat=horizon):
            p, state = F(1), 0
            for t, dest in enumerate(hidden):
                p *= kernels[t][state][symbol][dest]
                state = dest
            mass += p
        diagonal.append(mass)
    values = []
    for i in range(k):
        p = F(1)
        for row in emissions:
            p *= row[i]
        values.append(p)
        require(p * alpha[i] == diagonal[i], "normal form product differs from hidden paths")
    overlap = sum(min(F(1, n), mass) for mass in diagonal)
    return values, diagonal, overlap


def initial_lp_vertices(values, n):
    """Vertices have saturated coordinates and at most one partial coordinate."""
    indices = [i for i, value in enumerate(values) if value > 0]
    best = F(0)
    for size in range(len(indices) + 1):
        for saturated in combinations(indices, size):
            spent = sum((F(1, n) / values[i] for i in saturated), F(0))
            if spent > 1:
                continue
            base = F(size, n)
            best = max(best, base)
            for partial in set(indices) - set(saturated):
                best = max(best, base + min(F(1, n), (1-spent)*values[partial]))
    return best


def verify(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    require(len(data["results"]) == 3, "expected exactly three discovery witnesses")
    expected_cases = [(5, 3), (6, 3), (5, 4)]
    checked = []
    for row, (n, horizon) in zip(data["results"], expected_cases):
        require(row["n"] == n and row["horizon"] == horizon and row["m"] == 2,
                "wrong discovery interface")
        emissions = [list(map(probability, layer)) for layer in row["rational_probabilities"]]
        alpha = list(map(probability, row["initial_symbol_probabilities"]))
        values, diagonal, overlap = check_model(n, horizon, row["best_partitions"], emissions,
                                                alpha, row["kernels"])
        require(overlap == initial_lp_vertices(values, n), "initial LP vertex maximum differs")
        require(1-overlap == F(row["exact_error"]), "claimed TV is incorrect")
        checked.append({"n": n, "horizon": horizon, "error": str(1-overlap),
                        "positive_initial_labels": sum(p > 0 for p in alpha),
                        "diagonal_probabilities": list(map(str, diagonal))})
    costs = []
    require(len(data["equal_mass_cost"]) == 2, "expected two equal mass examples")
    for row in data["equal_mass_cost"]:
        part = row["partitions"]
        probabilities = [list(map(probability, layer)) for layer in row["probabilities"]]
        require(len(part) == len(probabilities) == 2, "wrong equal mass horizon")
        for partition, layer in zip(part, probabilities):
            require(len(partition) == len(layer) == 3 and set(partition) == {0, 1}, "wrong partition")
            for b in (0, 1):
                require(sum(layer[i] for i in range(3) if partition[i] == b) == 1,
                        "unnormalized equal mass emission")
        values = [probabilities[0][i]*probabilities[1][i] for i in range(3)]
        require(min(values) > 0, "zero equal mass coefficient")
        cost = sum(1/p for p in values)
        require(cost == F(row["exact_cost"]), "wrong equal mass cost")
        costs.append(str(cost))
    return {"verified": True, "witnesses": checked, "equal_mass_cost_upper_bounds": costs,
            "scope": "feasibility and fixed-emissions initial LP only; no global optimality",
            "sha256": sha256(raw).hexdigest()}


def verify_simple(path):
    raw = path.read_bytes()
    data = json.loads(raw)
    require(data["schema"] == "round4-simple-stars-v1" and len(data["cases"]) == 2, "wrong simple schema")
    answer = []
    for row, horizon, expected in zip(data["cases"], (3, 4), (F(525509, 964800), F(797, 1350))):
        require(row["n"] == 5 and row["m"] == 2 and row["horizon"] == horizon
                and row["actions"] == [0] and row["initial_state"] == ["1", "0"], "wrong interface")
        emissions = [list(map(probability, layer)) for layer in row["emissions"]]
        alpha = list(map(probability, row["alpha"]))
        values, diagonal, overlap = check_model(5, horizon, row["partitions"], emissions, alpha, row["kernels"])
        require(overlap == F(row["overlap"]) == initial_lp_vertices(values, 5), "wrong initial LP optimum")
        require(1-overlap == F(row["error"]) == expected, "wrong simple witness distance")
        answer.append({"horizon": horizon, "error": str(expected), "diagonal": list(map(str, diagonal))})
    return {"verified": True, "cases": answer, "sha256": sha256(raw).hexdigest(),
            "scope": "finite feasible upper bounds only"}


if __name__ == "__main__":
    print(json.dumps(verify(Path(__file__).with_name("partition_search_results.json")), indent=2))
    print(json.dumps(verify_simple(Path(__file__).with_name("simple_stars_certificate.json")), indent=2))
