"""Exact finite audits for R61, without importing any repository module.

The ray audit enumerates all vertices of its two tiny tight polytopes;
it does not reuse the builder's optimizer or its extremum certificates.
The catalogue audit only classifies archived linear restrictions, not
physical feasibility or energetic stationarity.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def dot(a, b):
    assert len(a) == len(b)
    return sum((x * y for x, y in zip(a, b)), F(0))


def reduced(rows, variable_columns=None):
    rows = [[F(x) for x in row] for row in rows]
    if not rows:
        return rows, []
    n = len(rows[0]) if variable_columns is None else variable_columns
    pivots = []
    for col in range(n):
        pivot = next((i for i in range(len(pivots), len(rows))
                      if rows[i][col]), None)
        if pivot is None:
            continue
        k = len(pivots)
        rows[k], rows[pivot] = rows[pivot], rows[k]
        divisor = rows[k][col]
        rows[k] = [x / divisor for x in rows[k]]
        for i in range(len(rows)):
            if i != k and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[k])]
        pivots.append(col)
    return rows, pivots


def rank(rows):
    return len(reduced(rows)[1])


def solve_independent(columns, target):
    n = len(columns)
    rows = [[columns[j][i] for j in range(n)] + [target[i]]
            for i in range(len(target))]
    rows, pivots = reduced(rows, n)
    if len(pivots) != n or any(not any(row[:n]) and row[n] for row in rows):
        return None
    answer = [F(0)] * n
    for i, col in enumerate(pivots):
        answer[col] = rows[i][n]
    return answer


def vertices(columns, target):
    matrix = [list(row) for row in zip(*columns)]
    dimension_rank = rank(matrix)
    found = set()
    # Every vertex has linearly independent positive columns. Enumerate all
    # possible positive supports, including degenerate vertices.
    for size in range(1, dimension_rank + 1):
        for indices in combinations(range(len(columns)), size):
            weights = solve_independent([columns[i] for i in indices], target)
            if weights is None or any(w < 0 for w in weights):
                continue
            full = [F(0)] * len(columns)
            for i, w in zip(indices, weights):
                full[i] = w
            assert all(sum(w * c[i] for w, c in zip(full, columns)) == target[i]
                       for i in range(len(target)))
            found.add(tuple(full))
    assert found
    return dimension_rank, sorted(found)


def ray_audit():
    source = ROOT / 'experiments/round29_canonical/certificate.json'
    data_path = ROOT / 'experiments/round61_ray/discovery.json'
    old = json.loads(source.read_text())['obstruction']
    data = json.loads(data_path.read_text())
    v = [F(value) / 8 for value in old['projected_potential']]
    assert v == list(map(F, data['potential']))
    populations = [4, 1, 1, 3, 3, 2, 2, 2]
    multiplicities = [2, 2, 2, 2, 1, 1, 1, 1]
    counts = [n * k for n, k in zip(populations, multiplicities)]
    assert all(dot(populations[g:g + 4], v[g:g + 4]) == 0 for g in (0, 4))
    assert sum(counts[i] * v[i] * (-4 if i % 4 < 2 else 5)
               for i in range(8)) == 0
    contrasts = [v[i + 1] - v[i] for i in (0, 2, 4, 6)]
    assert contrasts == [F(1, 2), F(1, 8), F(1, 4), F(3, 8)]
    offset = v[2] - v[0] - v[6] + v[4]
    other_offset = offset - contrasts[0] + contrasts[2] + contrasts[1] - contrasts[3]
    assert (offset, other_offset) == (F(-1, 16), F(-9, 16))
    layers = []
    for layer in (1, 2):
        archived = data['layers'][layer - 1]
        assert archived['layer'] == layer
        columns = sorted({a + b for a in product(range(3), repeat=4) if sum(a) == 2
                          for b in product(range(2), repeat=4) if sum(b) == 1
                          and a[2] + a[3] + b[2] + b[3] == layer})
        assert len(columns) == 14 and columns == [tuple(c) for c in archived['columns']]
        target = [F(counts[i]) * (slope if layer == 1 else 1 - slope)
                  for i in range(8) for slope in [F(4, 5) if i % 4 < 2 else F(1, 2)]]
        assert target == list(map(F, archived['margins']))
        dual = list(map(F, archived['dual']))
        slacks = [dot(c, v) ** 2 - dot(c, dual) for c in columns]
        assert min(slacks) >= 0 and slacks == list(map(F, archived['slacks']))
        tight_indices = [i for i, slack in enumerate(slacks) if not slack]
        assert tight_indices == archived['tight']
        tight = [columns[i] for i in tight_indices]
        matrix_rank, points = vertices(tight, target)
        # Feasible tight vertices prove attainment of the displayed lower
        # transport dual. Strict outside slacks identify the entire face.
        assert all(sum(w * dot(c, v) ** 2 for w, c in zip(point, tight))
                   == dot(target, dual) for point in points)
        layers.append((tight, points, matrix_rank))
    assert [len(points) for _, points, _ in layers] == [2, 1]
    responses = []
    for choice in product(*(points for _, points, _ in layers)):
        # Direct reconstruction of L_B v, rather than conditional-response
        # coefficients or the archived LP objective vectors.
        image = [3 * counts[i] * v[i] for i in range(8)]
        for (columns, _, _), weights in zip(layers, choice):
            for c, weight in zip(columns, weights):
                cell_sum = dot(c, v)
                for i in range(8):
                    image[i] -= weight * c[i] * cell_sum
        values = [image[i + 1] / counts[i + 1] - image[i] / counts[i]
                  for i in (0, 2, 4, 6)]
        responses.append(values)
    coefficient_intervals = [[min(row[i] for row in responses),
                              max(row[i] for row in responses)] for i in range(4)]
    assert all(0 < lo <= hi for lo, hi in coefficient_intervals)
    scale_intervals = [[1 / hi, 1 / lo] for lo, hi in coefficient_intervals]
    expected = [[F(640, 837), F(640, 831)], [F(30, 17), F(15, 8)],
                [F(8, 5), F(5, 3)], [F(80, 89), F(80, 81)]]
    assert scale_intervals == expected == [list(map(F, p)) for p in data['scale_intervals']]
    joint_gap = min(row[0] - row[1] for row in responses)
    assert joint_gap == F(281, 384)
    assert scale_intervals[1][0] - scale_intervals[0][1] == F(14050, 14127)
    return {
        'status': 'PASS_INDEPENDENT_VERTEX_RAY_EXCLUSION',
        'method': 'All independent positive column subsets; direct L_B v at every product vertex',
        'layer_ranks': [matrix_rank for _, _, matrix_rank in layers],
        'tight_counts': [len(columns) for columns, _, _ in layers],
        'vertex_counts': [len(points) for _, points, _ in layers],
        'coefficient_intervals': [[str(x) for x in pair] for pair in coefficient_intervals],
        'scale_intervals': [[str(x) for x in pair] for pair in scale_intervals],
        'contrast_response_gap': str(joint_gap),
        'excluded_scales': 'all s>0 on this fixed ray only',
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'ray_data_sha256': hashlib.sha256(data_path.read_bytes()).hexdigest(),
    }


def catalogue_audit():
    source = ROOT / 'experiments/round51/soft_orders.json'
    circuit_path = ROOT / 'experiments/round51_circuits/certificate.json'
    raw = json.loads(source.read_text())['supports']
    circuits = json.loads(circuit_path.read_text())
    assert circuits['source_sha256'] == hashlib.sha256(source.read_bytes()).hexdigest()
    sizes = Counter(len(row['cells']) for row in raw)
    assert sizes == {5: 55, 6: 103, 7: 57, 8: 7}
    targets = {'H0': [0, 1, 0, 0, 0], 'H1': [-1, 1, 1, 1, -1]}
    implications = {name: [] for name in targets}
    remaining = []
    for row in circuits['supports']:
        index = row['source_index']
        assert row['cells'] == raw[index]['cells']
        if row['excluded_from_one_hard_pair']:
            continue
        remaining.append(row)
        restrictions = row['rational_restrictions']
        for name, target in targets.items():
            if rank(restrictions + [target]) == rank(restrictions):
                implications[name].append(index)
    assert implications == {'H0': [113], 'H1': [161]}
    pure_cube = [row for row in remaining if row['family'] == 'cube']
    assert [row['source_index'] for row in pure_cube] == [78, 79, 218, 219]
    for row in pure_cube:
        index = row['source_index']
        expected_pair = [0, 0] if index < 100 else [1, 1]
        assert all(context[:2] == expected_pair and context[2] == 0
                   for context in row['one_hard_pair_contexts'])
        assert rank(row['rational_restrictions'] + [[1, 0, 0, 0, -1]]) == 1
    return {
        'status': 'PASS_ARCHIVED_LINEAR_RESTRICTION_AUDIT',
        'source_supports': len(raw),
        'soft_kernel_zero_sur_supports': sizes[5] + sizes[6],
        'nonzero_kernel_families': dict(Counter(row['family'] for row in remaining)),
        'direct_alignment_by_linear_span': implications,
        'pure_cube_remaining': [row['source_index'] for row in pure_cube],
        'scope': 'Archived sur-supports only; no margin feasibility, energy exclusion or universal alignment claim',
    }


def main():
    signal.alarm(540)
    started = time.perf_counter()
    parser = ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    result = {'status': 'PASS', 'ray': ray_audit(), 't3_catalogue': catalogue_audit(),
              'universal_alignment_proved': False, 'universal_alignment_refuted': False,
              'elapsed_seconds': time.perf_counter() - started}
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
