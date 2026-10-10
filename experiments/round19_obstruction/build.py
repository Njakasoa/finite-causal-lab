"""Exact positive resolution of the m=3,T=5 AC-attainment attempt."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path
import signal
import sys


ROOT = Path(__file__).resolve().parent
CELLS = tuple(product(range(3), repeat=5))
LOWER = ((F(2, 5), F(2, 5), F(1, 5)),) * 5
UPPER = ((F(3, 5), F(3, 5), F(4, 5)),) * 5
ELL = F(24, 5)
C = F(5, 24)


def profile(residue):
    if residue == 0:
        return ((F(0), F(0), F(0)),) * 5
    first = ((F(-2, 5), F(-2, 5), F(4, 5)),) + (
        (F(3, 5), F(-2, 5), F(-1, 5)),) * 4
    second = ((F(1, 5), F(-4, 5), F(3, 5)),) * 2 + (
        (F(1, 5), F(1, 5), F(-2, 5)),) * 3
    selected = first if residue in (1, 4) else second
    return selected if residue in (1, 2) else tuple(
        tuple(-value for value in row) for row in selected)


def orbit_key(cell, residue):
    if residue == 1:
        return (cell.count(2), int(cell[0] == 2), cell[1:].count(0))
    assert residue == 2
    return (cell.count(2), cell[:2].count(2), cell[:2].count(1))


def limit_tensor(residue, d=F(0), h=F(4, 5)):
    base_residue = residue if residue in (1, 2) else 5 - residue
    if base_residue == 1:
        masses = {(1, 0, 1): d, (1, 0, 2): F(4, 5) - d,
                  (1, 1, 0): F(1, 5) - d, (1, 1, 1): d,
                  (2, 0, 1): h, (2, 0, 2): F(6, 5) - h,
                  (2, 1, 0): F(4, 5) - h, (2, 1, 1): h}
    else:
        masses = {(1, 0, 0): F(1, 5), (1, 0, 1): F(2, 5),
                  (1, 1, 1): F(2, 5), (2, 0, 0): F(2, 5),
                  (2, 1, 0): F(2, 5), (2, 1, 1): F(6, 5)}
    tensor = {}
    orbits = []
    for key, mass in sorted(masses.items()):
        assert mass >= 0
        if not mass:
            continue
        cells = [cell for cell in CELLS if orbit_key(cell, base_residue) == key]
        assert cells
        weight = mass / len(cells)
        tensor.update({cell: weight for cell in cells})
        orbits.append({"key": list(key), "size": len(cells),
                       "mass": str(mass), "weight": str(weight)})
    return tensor, orbits


def degrees(tensor, layer=None):
    return tuple(tuple(sum(weight for cell, weight in tensor.items()
                           if cell[mode] == state and
                           (layer is None or cell.count(2) == layer))
                       for state in range(3)) for mode in range(5))


def masses(tensor):
    return tuple(sum(weight for cell, weight in tensor.items()
                     if cell.count(2) == layer) for layer in (1, 2))


def cell_sum(cell, delta):
    return sum(delta[mode][state] for mode, state in enumerate(cell))


def action(tensor, delta):
    return tuple(tuple(5 * delta[mode][state] - sum(
        weight * cell_sum(cell, delta) for cell, weight in tensor.items()
        if cell[mode] == state) for state in range(3)) for mode in range(5))


def assign_lows(high_sets, zero_degrees):
    columns = [[2 if mode in high else 1 for mode in range(5)] for high in high_sets]
    for mode, target in enumerate(zero_degrees):
        slots = [index for index, cell in enumerate(columns) if cell[mode] != 2]
        assert 0 <= target <= len(slots)
        for index in slots[:target]:
            columns[index][mode] = 0
    return Counter(map(tuple, columns))


def high_pairs(degree_sequence):
    """Loopless multigraph realization, largest two remaining degrees first."""
    degree = list(degree_sequence)
    assert sum(degree) % 2 == 0
    assert max(degree, default=0) <= sum(degree) // 2
    pairs = []
    while any(degree):
        ordered = sorted(range(5), key=lambda mode: (-degree[mode], mode))
        left, right = ordered[:2]
        assert degree[right] > 0
        degree[left] -= 1
        degree[right] -= 1
        pairs.append(tuple(sorted((left, right))))
    return tuple(pairs)


def seed(q):
    residue = (q - 3) % 5
    delta = profile(residue)
    gh = (F(2 * (q - 3), 5), F(2 * (q - 3), 5), F(q - 3, 5))
    target = tuple(tuple(gh[state] + row[state] for state in range(3))
                   for row in delta)
    assert all(x.denominator == 1 and x >= 0 for row in target for x in row)
    lower_highs = tuple((mode,) for mode in range(5)
                        for _ in range(int(target[mode][2])))
    upper_high_degrees = tuple(q + 1 - int(row[2]) for row in target)
    upper_highs = high_pairs(upper_high_degrees)
    tensor = assign_lows(lower_highs, tuple(int(row[0]) for row in target))
    tensor += assign_lows(upper_highs, tuple(q - int(row[0]) for row in target))
    assert degrees(tensor) == ((q, q, q + 1),) * 5
    assert degrees(tensor, 1) == target
    assert masses(tensor) == (q - 3, 2 * q + 4)
    return tensor, lower_highs, upper_highs


def increment():
    lower = assign_lows(tuple((mode,) for mode in range(5)), (2,) * 5)
    upper = assign_lows(tuple(combinations(range(5), 2)), (3,) * 5)
    result = lower + upper
    assert degrees(result, 1) == ((2, 2, 1),) * 5
    assert degrees(result, 2) == ((3, 3, 4),) * 5
    assert degrees(result) == ((5, 5, 5),) * 5
    assert masses(result) == (5, 10)
    return result


def encode(tensor):
    return [{"cell": list(cell), "weight": str(weight)}
            for cell, weight in sorted(tensor.items())]


def encode_matrix(matrix):
    return [[str(value) for value in row] for row in matrix]


def run():
    results = []
    for residue in (1, 2, 3, 4):
        delta = profile(residue)
        tensor, orbits = limit_tensor(residue)
        assert degrees(tensor, 1) == LOWER
        assert degrees(tensor, 2) == UPPER
        assert degrees(tensor) == ((F(1),) * 3,) * 5
        assert action(tensor, delta) == tuple(tuple(ELL * x for x in row) for row in delta)
        norm = sum(value * value for row in delta for value in row)
        variance = sum(weight * cell_sum(cell, delta) ** 2 for cell, weight in tensor.items())
        assert variance == norm / 5
        laws = []
        for layer in (1, 2):
            law = Counter()
            for cell, weight in tensor.items():
                if cell.count(2) == layer:
                    law[cell_sum(cell, delta)] += weight
            assert len(law) == 2
            assert max(law) - min(law) == 1
            assert min(law) < 0 < max(law)
            assert sum(value * weight for value, weight in law.items()) == 0
            laws.append({"layer": layer, "law": [
                {"sum": str(value), "mass": str(weight)}
                for value, weight in sorted(law.items())]})
        results.append({"residue_q_minus_3": residue, "profile": encode_matrix(delta),
                        "norm_squared": str(norm), "variance": str(variance),
                        "eigenvalue": str(ELL),
                        "energy": str(C * C * norm / (6 * ELL)),
                        "orbits": orbits, "tensor": encode(tensor), "laws": laws})
    seeds = []
    for q in (3, 4, 5, 6, 7):
        tensor, lower_highs, upper_highs = seed(q)
        seeds.append({"q": q, "residue_q_minus_3": (q - 3) % 5,
                      "lower_highs": list(map(list, lower_highs)),
                      "upper_highs": list(map(list, upper_highs)),
                      "tensor": encode(tensor)})
    failed, failed_orbits = limit_tensor(1, F(1, 5), F(4, 5))
    failed_delta = profile(1)
    failed_action = action(failed, failed_delta)
    failed_residual = tuple(tuple(failed_action[mode][state] - ELL * failed_delta[mode][state]
                                 for state in range(3)) for mode in range(5))
    assert degrees(failed, 1) == LOWER
    assert degrees(failed, 2) == UPPER
    assert any(value for row in failed_residual for value in row)
    assert sum(weight * cell_sum(cell, failed_delta) ** 2
               for cell, weight in failed.items()) == F(16, 25)
    output = {
        "schema": "round19_ac_attainment_m3_t5_v1",
        "parameters": {"m": 3, "T": 5, "r": 1, "k": 1, "h": 2,
                       "c": str(C), "period": 5, "symmetric_period": 80},
        "attempt": {"hypothesis": "incompatibility_of_adjacent_sums_and_full_eigen_identity",
                    "outcome": "refuted_by_exact_positive_witnesses",
                    "solver": "none", "arithmetic": "fractions.Fraction"},
        "limit_witnesses": results, "seeds": seeds, "increment": encode(increment()),
        "failed_candidate": {"reason": "adjacent_sums_and_degrees_do_not_imply_eigen_identity",
                             "d": "1/5", "h": "4/5", "variance": "16/25",
                             "profile": encode_matrix(failed_delta),
                             "tensor": encode(failed), "orbits": failed_orbits,
                             "eigen_residual": encode_matrix(failed_residual)},
        "elimination": {
            "residue_1": {"lower_mass_vector": ["d", "4/5-d", "1/5-d", "d"],
                          "upper_mass_vector": ["h", "6/5-h", "4/5-h", "h"],
                          "bounds": ["0<=d<=1/5", "0<=h<=4/5"],
                          "eigen_equation": "d+h=4/5", "chosen": ["0", "4/5"]},
            "residue_2": {"lower_mass_vector": ["1/5", "2/5", "2/5"],
                          "upper_mass_vector": ["2/5", "2/5", "6/5"],
                          "eigen_equation": "identity_after_degree_constraints"}},
    }
    return output


if __name__ == "__main__":
    signal.alarm(590)
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "certificate.json"
    destination.write_text(json.dumps(run(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(destination)
