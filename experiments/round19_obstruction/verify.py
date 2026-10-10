"""Independent Fraction verification; does not import the constructor."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import signal
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def tensor_from_json(rows):
    result = {}
    for row in rows:
        cell = tuple(row["cell"])
        value = Fraction(row["weight"])
        require(len(cell) == 5 and all(type(x) is int and x in (0, 1, 2) for x in cell), "cell")
        require(cell.count(2) in (1, 2), "layer support")
        require(cell not in result and value > 0, "weight or duplicate")
        result[cell] = value
    return result


def degree_array(tensor, layer=None):
    result = [[Fraction(0) for _ in range(3)] for _ in range(5)]
    for cell, value in tensor.items():
        if layer is None or cell.count(2) == layer:
            for mode, state in enumerate(cell):
                result[mode][state] += value
    return result


def expected_profile(residue):
    one = [(-2, -2, 4)] + [(3, -2, -1)] * 4
    two = [(1, -4, 3)] * 2 + [(1, 1, -2)] * 3
    if residue == 0:
        return [[Fraction(0)] * 3 for _ in range(5)]
    rows = one if residue in (1, 4) else two
    sign = 1 if residue in (1, 2) else -1
    return [[Fraction(sign * value, 5) for value in row] for row in rows]


def verify_orbits(tensor, reported, residue):
    groups = defaultdict(list)
    for cell, weight in tensor.items():
        if residue in (1, 4):
            key = (cell.count(2), int(cell[0] == 2), cell[1:].count(0))
        else:
            key = (cell.count(2), cell[:2].count(2), cell[:2].count(1))
        groups[key].append(weight)
    actual = []
    for key, weights in sorted(groups.items()):
        require(len(set(weights)) == 1, "orbit uniformity")
        actual.append({"key": list(key), "size": len(weights),
                       "mass": str(sum(weights)), "weight": str(weights[0])})
    require(actual == reported, "reported orbits")


def verify(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    require(data["schema"] == "round19_ac_attainment_m3_t5_v1", "schema")
    require(data["parameters"] == {"m": 3, "T": 5, "r": 1, "k": 1, "h": 2,
                                   "c": "5/24", "period": 5, "symmetric_period": 80}, "parameters")
    require([w["residue_q_minus_3"] for w in data["limit_witnesses"]] == [1, 2, 3, 4], "residues")
    eigen_coordinates = 0
    support_cells = 0
    for witness in data["limit_witnesses"]:
        residue = witness["residue_q_minus_3"]
        delta = [[Fraction(value) for value in row] for row in witness["profile"]]
        require(delta == expected_profile(residue), "profile")
        require(all(sum(row) == 0 for row in delta), "tangent profile")
        require(sum(row[2] for row in delta) == 0, "high total")
        tensor = tensor_from_json(witness["tensor"])
        verify_orbits(tensor, witness["orbits"], residue)
        require(degree_array(tensor, 1) == [[Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)]] * 5, "lower degrees")
        require(degree_array(tensor, 2) == [[Fraction(3, 5), Fraction(3, 5), Fraction(4, 5)]] * 5, "upper degrees")
        norm = sum(value * value for row in delta for value in row)
        expected_norm = Fraction(16, 5) if residue in (1, 4) else Fraction(14, 5)
        require(norm == expected_norm == Fraction(witness["norm_squared"]), "norm")
        action = [[Fraction(0) for _ in range(3)] for _ in range(5)]
        laws = {1: defaultdict(Fraction), 2: defaultdict(Fraction)}
        energy_form = Fraction(0)
        for cell, weight in tensor.items():
            selected = [delta[mode][state] for mode, state in enumerate(cell)]
            laws[cell.count(2)][sum(selected)] += weight
            for left, right in combinations(range(5), 2):
                difference = selected[left] - selected[right]
                energy_form += weight * difference * difference
                action[left][cell[left]] += weight * difference
                action[right][cell[right]] -= weight * difference
        ell = Fraction(24, 5)
        require(action == [[ell * x for x in row] for row in delta], "full eigen equation")
        require(Fraction(witness["eigenvalue"]) == ell, "reported eigenvalue")
        require(energy_form == ell * norm, "pair energy")
        variance = Fraction(0)
        reported_laws = []
        for layer in (1, 2):
            law = laws[layer]
            require(len(law) == 2 and max(law) - min(law) == 1 and min(law) < 0 < max(law), "adjacent sums")
            require(sum(law.values()) == layer, "layer mass")
            require(sum(value * mass for value, mass in law.items()) == 0, "layer mean")
            variance += sum(value * value * mass for value, mass in law.items())
            reported_laws.append({"layer": layer, "law": [
                {"sum": str(value), "mass": str(mass)} for value, mass in sorted(law.items())]})
        require(reported_laws == witness["laws"], "reported law")
        require(variance == norm / 5 == Fraction(witness["variance"]), "variance")
        require(Fraction(witness["energy"]) == Fraction(25, 576) * norm / (6 * ell), "energy")
        eigen_coordinates += 15
        support_cells += len(tensor)
    require([seed["q"] for seed in data["seeds"]] == [3, 4, 5, 6, 7], "seed parameters")
    seed_cells = 0
    for seed in data["seeds"]:
        q = seed["q"]
        residue = (q - 3) % 5
        require(seed["residue_q_minus_3"] == residue, "seed residue")
        tensor = tensor_from_json(seed["tensor"])
        require(all(value.denominator == 1 for value in tensor.values()), "seed integrality")
        require(degree_array(tensor) == [[q, q, q + 1]] * 5, "seed margins")
        lower = degree_array(tensor, 1)
        gh = [Fraction(2 * (q - 3), 5), Fraction(2 * (q - 3), 5), Fraction(q - 3, 5)]
        require([[lower[mode][state] - gh[state] for state in range(3)] for mode in range(5)]
                == expected_profile(residue), "seed centered profile")
        require(sum(value for cell, value in tensor.items() if cell.count(2) == 1) == q - 3, "seed lower mass")
        require(sum(value for cell, value in tensor.items() if cell.count(2) == 2) == 2 * q + 4, "seed upper mass")
        for layer, field in ((1, "lower_highs"), (2, "upper_highs")):
            actual_highs = Counter()
            for cell, weight in tensor.items():
                if cell.count(2) == layer:
                    actual_highs[tuple(mode for mode, state in enumerate(cell) if state == 2)] += int(weight)
            require(actual_highs == Counter(map(tuple, seed[field])), "seed high-set metadata")
        seed_cells += len(tensor)
    step = tensor_from_json(data["increment"])
    require(all(value.denominator == 1 for value in step.values()), "increment integrality")
    require(degree_array(step, 1) == [[2, 2, 1]] * 5, "increment lower")
    require(degree_array(step, 2) == [[3, 3, 4]] * 5, "increment upper")
    require(degree_array(step) == [[5, 5, 5]] * 5, "increment margins")
    failed_data = data["failed_candidate"]
    failed = tensor_from_json(failed_data["tensor"])
    delta = expected_profile(1)
    require([[Fraction(value) for value in row] for row in failed_data["profile"]] == delta, "failed profile")
    require(degree_array(failed, 1) == [[Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)]] * 5, "failed lower margins")
    require(degree_array(failed, 2) == [[Fraction(3, 5), Fraction(3, 5), Fraction(4, 5)]] * 5, "failed upper margins")
    verify_orbits(failed, failed_data["orbits"], 1)
    failed_action = [[Fraction(0) for _ in range(3)] for _ in range(5)]
    failed_laws = {1: defaultdict(Fraction), 2: defaultdict(Fraction)}
    for cell, weight in failed.items():
        values = [delta[mode][state] for mode, state in enumerate(cell)]
        failed_laws[cell.count(2)][sum(values)] += weight
        for left, right in combinations(range(5), 2):
            difference = values[left] - values[right]
            failed_action[left][cell[left]] += weight * difference
            failed_action[right][cell[right]] -= weight * difference
    require(all(len(law) == 2 and max(law) - min(law) == 1
                and min(law) < 0 < max(law) for law in failed_laws.values()), "failed adjacent support")
    failed_variance = sum(value * value * mass for law in failed_laws.values() for value, mass in law.items())
    require(failed_variance == Fraction(16, 25) == Fraction(failed_data["variance"]), "failed variance")
    residual = [[failed_action[mode][state] - Fraction(24, 5) * delta[mode][state]
                 for state in range(3)] for mode in range(5)]
    require(residual == [[Fraction(value) for value in row] for row in failed_data["eigen_residual"]], "failed residual")
    require(any(value for row in residual for value in row), "failed candidate must fail eigen identity")
    return {"limit_witnesses": 4, "full_eigen_coordinates": eigen_coordinates,
            "limit_support_cells": support_cells, "integer_seeds": 5,
            "seed_support_cells": seed_cells, "increment_support_cells": len(step),
            "failed_variance_only_candidates": 1, "status": "PASS"}


if __name__ == "__main__":
    signal.alarm(590)
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("certificate.json")
    print(json.dumps(verify(source), sort_keys=True))
