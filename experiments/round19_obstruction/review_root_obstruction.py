"""Direct labelled-cell audit of the parent agent's primal/dual witness."""

from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import signal
import sys


def review(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    delta = [[F(x) for x in row] for row in data["profile"]]
    h = [[F(x) for x in row] for row in data["inverse_witness"]]
    potentials = [[[F(x) for x in row] for row in layer] for layer in data["potentials"]]
    assert all(sum(row) == 0 for row in h)
    central = [cell for cell in product(range(5), repeat=3)
               if sum(state >= 3 for state in cell) in (1, 2)]
    slacks = []
    for cell in central:
        layer = sum(state >= 3 for state in cell)
        values = [h[mode][state] for mode, state in enumerate(cell)]
        cost = sum((values[a] - values[b]) ** 2 for a, b in combinations(range(3), 2))
        upper = sum(potentials[layer - 1][mode][state] for mode, state in enumerate(cell))
        slacks.append(upper - cost)
    assert all(slack >= 0 for slack in slacks)
    degrees = [[[F(0) for _ in range(5)] for _ in range(3)] for _ in range(2)]
    action = [[F(0) for _ in range(5)] for _ in range(3)]
    for row in data["optimal_tensor"]:
        cell = row["cell"]
        weight = F(row["weight"])
        assert weight > 0
        layer = sum(state >= 3 for state in cell)
        assert layer in (1, 2)
        for mode, state in enumerate(cell):
            degrees[layer - 1][mode][state] += weight
        values = [h[mode][state] for mode, state in enumerate(cell)]
        cost = sum((values[a] - values[b]) ** 2 for a, b in combinations(range(3), 2))
        assert sum(potentials[layer - 1][mode][state]
                   for mode, state in enumerate(cell)) == cost
        for left, right in combinations(range(3), 2):
            difference = values[left] - values[right]
            action[left][cell[left]] += weight * difference
            action[right][cell[right]] -= weight * difference
    assert action == delta
    assert degrees[0] == [[F(8, 9)] * 3 + [F(2, 3)] * 2] * 3
    assert degrees[1] == [[F(1, 9)] * 3 + [F(1, 3)] * 2] * 3
    value = sum(delta[t][i] * h[t][i] for t in range(3) for i in range(5))
    dual_value = sum(potentials[layer][t][i] * degrees[layer][t][i]
                     for layer in range(2) for t in range(3) for i in range(5))
    assert value == dual_value == F(284, 313)
    c, norm, variance = F(9, 25), F(20, 9), F(94, 81)
    optimum = c * c * value / 10
    ray_bound = c * c * norm * norm / (10 * (3 * norm - variance))
    next_norm = norm + 2
    next_bound = c * c * next_norm * next_norm / (10 * (3 * next_norm - variance))
    assert ray_bound == F(324, 27875) < optimum == F(11502, 978125) < next_bound == F(29241, 1456250)
    return {"source": str(path), "source_sha256": sha256(path.read_bytes()).hexdigest(),
            "all_labelled_central_cells_checked": len(central),
            "nonnegative_dual_slacks": len(slacks),
            "tight_cell_count": sum(slack == 0 for slack in slacks),
            "inverse_coordinates_checked": 15, "dual_and_primal_value": str(value),
            "strict_bounds": [str(ray_bound), str(optimum), str(next_bound)], "status": "PASS"}


if __name__ == "__main__":
    signal.alarm(590)
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("experiments/round19/obstruction_certificate.json")
    result = review(source)
    destination = Path(__file__).with_name("root_review.json")
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))
