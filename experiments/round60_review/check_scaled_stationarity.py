"""Independent Fraction reconstruction of the scaled CT29 face obstruction.

Only the historical JSON certificate is read. The kernel and endpoint order
are reconstructed, without importing a builder/checker or reading its kernel.
The global completion exclusion additionally uses the analytical CO exchange.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def dot(a, b):
    return sum((v * w for v, w in zip(a, b)), F(0))


def kernel(matrix):
    a = [list(map(F, row)) for row in matrix]
    pivots = []
    for col in range(len(a[0])):
        row = len(pivots)
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        divisor = a[row][col]
        a[row] = [v / divisor for v in a[row]]
        for i in range(len(a)):
            if i != row:
                factor = a[i][col]
                a[i] = [v - factor * w for v, w in zip(a[i], a[row])]
        pivots.append(col)
    free_columns = [i for i in range(len(a[0])) if i not in pivots]
    assert len(free_columns) == 1
    direction = [F(0)] * len(a[0])
    direction[free_columns[0]] = F(1)
    for row, col in enumerate(pivots):
        direction[col] = -a[row][free_columns[0]]
    assert all(dot(row, direction) == 0 for row in matrix)
    return len(pivots), direction


def verify(source):
    data = json.loads(source.read_text())["obstruction"]
    columns = [tuple(c) for c in data["columns"]]
    expected = {a + b for a in product(range(3), repeat=4) if sum(a) == 2
                for b in product(range(2), repeat=4) if sum(b) == 1
                and a[2] + a[3] + b[2] + b[3] == 1}
    assert len(columns) == len(expected) == 14 and set(columns) == expected
    h = [F(v) / 8 for v in data["projected_potential"]]
    dual = [F(v) / 64 for v in data["projected_dual"]]
    masses = list(map(F, data["positive_weights"]))
    assert len(masses) == 14 and min(masses) >= 0
    populations = [4, 1, 1, 3, 3, 2, 2, 2]
    aggregate = [pop * (2 if i < 4 else 1) for i, pop in enumerate(populations)]
    margins = [sum(mass * col[i] for mass, col in zip(masses, columns)) for i in range(8)]
    assert margins == [pop * (F(4, 5) if i % 4 < 2 else F(1, 2))
                       for i, pop in enumerate(aggregate)]
    assert sum(masses) == 6
    assert all(dot(populations[off:off + 4], h[off:off + 4]) == 0 for off in (0, 4))
    assert sum(pop * value * (-4 if i % 4 < 2 else 5)
               for i, (pop, value) in enumerate(zip(aggregate, h))) == 0
    slacks = [dot(col, h) ** 2 - dot(col, dual) for col in columns]
    assert min(slacks) >= 0
    tight = [i for i, slack in enumerate(slacks) if slack == 0]
    support = [i for i, mass in enumerate(masses) if mass > 0]
    assert tight == support and len(tight) == 7
    margin_matrix = [[columns[j][i] for j in support] for i in range(8)]
    rank, direction = kernel(margin_matrix)
    assert rank == 6
    lower = max(-masses[j] / v for j, v in zip(support, direction) if v > 0)
    upper = min(-masses[j] / v for j, v in zip(support, direction) if v < 0)
    assert (lower, upper) == (F(-1, 5), F(1, 5))

    def conditional_difference(parameter):
        weights = [masses[j] + parameter * v for j, v in zip(support, direction)]
        assert min(weights) >= 0
        means = []
        for cat in (0, 1):
            response = sum(weight * columns[j][cat] * (dot(columns[j], h) - h[cat])
                           for j, weight in zip(support, weights))
            means.append(response / margins[cat])
        return means[1] - means[0]

    differences = [conditional_difference(t) for t in (lower, F(0), upper)]
    assert set(differences[::2]) == {F(-151, 512), F(-157, 512)}
    assert differences[1] == F(-77, 256)
    contrasts = [h[i + 1] - h[i] for i in (0, 2, 4, 6)]
    assert contrasts == [F(1, 2), F(1, 8), F(1, 4), F(3, 8)]
    x, z, u, w = contrasts
    y = h[2] - h[0] - h[6] + h[4]
    Y = y - x + u + z - w
    assert (y, Y) == (F(-1, 16), F(-9, 16))
    required_weighted_difference = 2 * x - 1
    defect = required_weighted_difference - F(4, 5) * max(differences)
    assert required_weighted_difference == 0 and defect == F(151, 640)
    return dict(status="PASS_INDEPENDENT_SCALED_FACE_STATIONARITY_OBSTRUCTION",
                source=str(source.relative_to(ROOT)), source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                all_orbits=14, tight_orbits=7, strict_slacks=7, margin_rank=rank, nullity=1,
                support_indices=support, reconstructed_direction=list(map(str, direction)),
                parameter_interval=list(map(str, (lower, upper))),
                conditional_differences_at_lower_zero_upper=list(map(str, differences)),
                contrasts=list(map(str, contrasts)), y=str(y), Y=str(Y),
                required_weighted_difference=str(required_weighted_difference),
                stationarity_defect_lower_bound=str(defect),
                scope="Exact fixed-potential layer face; exclusion of energy-optimal completions additionally uses CO transport exchange. No universal alignment theorem.")


def main():
    signal.alarm(540)
    parser = ArgumentParser()
    parser.add_argument("--source", type=Path, default=ROOT / "experiments/round29_canonical/certificate.json")
    parser.add_argument("--output", type=Path, default=HERE / "scaled_stationarity_verification.json")
    args = parser.parse_args()
    started = time.monotonic()
    out = verify(args.source)
    out["elapsed_seconds"] = time.monotonic() - started
    args.output.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
