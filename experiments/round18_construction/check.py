"""Independent exact checker: no imports from the constructor or src."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import signal
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse_tensor(rows):
    result = {}
    for row in rows:
        cell = tuple(row["cell"])
        require(len(cell) == 4 and all(type(i) is int and 0 <= i <= 2 for i in cell), "cell")
        require(cell not in result, "duplicate cell")
        weight = Fraction(row["weight"])
        require(weight > 0 and cell.count(2) in (1, 2), "weight or layer")
        result[cell] = weight
    return result


def degree_rows(tensor, layer):
    rows = [[Fraction(0) for _ in range(3)] for _ in range(4)]
    for cell, weight in tensor.items():
        if layer is None or cell.count(2) == layer:
            for mode, state in enumerate(cell):
                rows[mode][state] += weight
    return rows


def read_matrix(rows):
    require(len(rows) == 4 and all(len(row) == 3 for row in rows), "matrix shape")
    return [[Fraction(x) for x in row] for row in rows]


def expected_profile(residue):
    if residue == 1:
        return [[Fraction(0)] * 3 for _ in range(4)]
    if residue == 3:
        return [[Fraction(1, 2), Fraction(-1, 2), Fraction(0)] for _ in range(4)]
    rows = [[Fraction(-1, 4), Fraction(-1, 4), Fraction(1, 2)] for _ in range(2)]
    rows += [[Fraction(3, 4), Fraction(-1, 4), Fraction(-1, 2)] for _ in range(2)]
    return rows if residue == 0 else [[-x for x in row] for row in rows]


def check_calendar(tensor, q, delta):
    require(all(weight.denominator == 1 for weight in tensor.values()), "noninteger calendar")
    require(degree_rows(tensor, None) == [[q, q, q + 1]] * 4, "calendar margins")
    lower = degree_rows(tensor, 1)
    upper = degree_rows(tensor, 2)
    require(sum(sum(row) for row in lower) == 4 * (2 * q - 2), "lower mass")
    require(sum(sum(row) for row in upper) == 4 * (q + 3), "upper mass")
    reference = [Fraction(3 * (q - 1), 4), Fraction(3 * (q - 1), 4), Fraction(q - 1, 2)]
    require([[lower[t][i] - reference[i] for i in range(3)] for t in range(4)] == delta,
            "calendar profile")


def check(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    require(data["parameters"] == {"m": 3, "T": 4, "r": 1, "period": 4}, "parameters")
    require(data["finite_q_optimality_claimed"] is False and data["compiled_formalization"] is False,
            "scope")
    lower_target = [[Fraction(3, 4), Fraction(3, 4), Fraction(1, 2)]] * 4
    upper_target = [[Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]] * 4
    seeds = {}
    for row in data["seeds"]:
        residue, q = row["residue"], row["q"]
        require(residue == q % 4 and residue not in seeds, "seed class")
        tensor = parse_tensor(row["cells"])
        delta = expected_profile(residue)
        require(read_matrix(row["profile"]) == delta, "archived profile")
        check_calendar(tensor, q, delta)
        require(degree_rows(tensor, 1) == read_matrix(row["lower_degrees"]), "seed lower degrees")
        require(degree_rows(tensor, 2) == read_matrix(row["upper_degrees"]), "seed upper degrees")
        seeds[residue] = (q, tensor)
    require(set(seeds) == set(range(4)), "four seed classes")
    step = parse_tensor(data["increment"])
    require(degree_rows(step, 1) == [[3, 3, 2]] * 4, "increment lower degrees")
    require(degree_rows(step, 2) == [[1, 1, 2]] * 4, "increment upper degrees")
    require(all(w.denominator == 1 for w in step.values()), "increment integer")
    base = parse_tensor(data["symmetric_limit"])
    all_central = {cell for cell in product(range(3), repeat=4) if cell.count(2) in (1, 2)}
    require(set(base) == all_central, "symmetric support")
    require(all(w == (Fraction(1, 16) if cell.count(2) == 1 else Fraction(1, 24))
                for cell, w in base.items()), "symmetric weights")
    limits = {}
    for row in data["limits"]:
        residue = row["residue"]
        require(residue in (0, 2, 3) and residue not in limits, "limit class")
        tensor = parse_tensor(row["cells"])
        delta = expected_profile(residue)
        require(read_matrix(row["profile"]) == delta, "limit profile")
        require(degree_rows(tensor, 1) == lower_target, "limit lower degrees")
        require(degree_rows(tensor, 2) == upper_target, "limit upper degrees")
        action = [[Fraction(0) for _ in range(3)] for _ in range(4)]
        laws = [{}, {}]
        for cell, weight in tensor.items():
            value = sum(delta[t][cell[t]] for t in range(4))
            law = laws[cell.count(2) - 1]
            law[value] = law.get(value, Fraction(0)) + weight
            for t in range(4):
                for s in range(t + 1, 4):
                    contribution = weight * (delta[t][cell[t]] - delta[s][cell[s]])
                    action[t][cell[t]] += contribution
                    action[s][cell[s]] -= contribution
        eigenvalue = Fraction(15, 4)
        require(action == [[eigenvalue * x for x in row] for row in delta], "eigen equation")
        require(action == read_matrix(row["laplacian_profile"]), "archived action")
        require(Fraction(row["eigenvalue"]) == eigenvalue, "archived eigenvalue")
        norm_squared = sum(x * x for row in delta for x in row)
        require(Fraction(row["norm_squared"]) == norm_squared, "profile norm")
        phi = Fraction(4, 15) ** 2 * norm_squared / (6 * eigenvalue)
        expected = Fraction(64, 10125) if residue == 3 else Fraction(16, 2025)
        require(phi == expected == Fraction(row["phi"]), "quadratic energy")
        require(laws == [{Fraction(k): Fraction(v) for k, v in law.items()}
                         for law in row["layer_sum_laws"]], "layer laws")
        limits[residue] = tensor
    require(set(limits) == {0, 2, 3}, "limit coverage")
    checks = 0
    pairs = set()
    for row in data["regularized"]:
        residue, epsilon, denominator = row["residue"], Fraction(row["epsilon"]), row["denominator"]
        require((residue, epsilon) not in pairs, "duplicate regularization")
        pairs.add((residue, epsilon))
        require(0 < epsilon < 1 and type(denominator) is int and denominator % 4 == 0,
                "regularization parameters")
        tensor = parse_tensor(row["cells"])
        require(set(tensor) == all_central, "dense regularization")
        require(tensor == {cell: (1 - epsilon) * limits[residue].get(cell, Fraction(0)) + epsilon * w
                           for cell, w in base.items()}, "convex mixing")
        block = {cell: denominator * w for cell, w in tensor.items()}
        require(all(w.denominator == 1 for w in block.values()), "integer regularized block")
        require(degree_rows(tensor, 1) == lower_target and degree_rows(tensor, 2) == upper_target,
                "regularized layer degrees")
        q0, original = seeds[residue]
        require(row["tested_remainders"] == denominator // 4 and row["tested_blocks"] == [0, 1, 3],
                "test coverage metadata")
        for t in range(denominator // 4):
            for j in (0, 1, 3):
                grown = {cell: original.get(cell, Fraction(0)) + t * step.get(cell, Fraction(0))
                         + j * block.get(cell, Fraction(0)) for cell in all_central}
                check_calendar({cell: w for cell, w in grown.items() if w},
                               q0 + 4 * t + denominator * j, expected_profile(residue))
                checks += 1
    require(pairs == {(r, e) for r in (0, 2, 3)
                      for e in (Fraction(1, 2), Fraction(1, 5), Fraction(1, 17))}, "regularization coverage")
    require(checks == data["recovery_calendar_checks"] == 2592, "calendar count")
    return {"seeds": len(seeds), "limit_witnesses": len(limits), "regularizations": len(pairs),
            "recovery_calendar_checks": checks, "status": "PASS"}


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError("590 seconds")))
    signal.alarm(590)
    print(json.dumps(check(sys.argv[1]), indent=2, sort_keys=True))
