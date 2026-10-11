"""Independent exact review of the root scalar certificate, without code imports.

Enumerate category patterns first, derive their labeled multiplicities and
verify per-category responses. Enumerate positive labeled cells separately
for graph connectivity. All mathematical computations use Fraction.
"""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EF_COLS = (
    (0, 0, 1, 1, 1, 1, 0, 0),
    (1, 0, 0, 1, 1, 0, 0, 1),
    (0, 2, 0, 0, 0, 0, 0, 2),
    (0, 2, 0, 0, 0, 0, 1, 1),
    (0, 0, 1, 1, 0, 2, 0, 0),
    (0, 1, 1, 0, 1, 0, 1, 0),
    (1, 1, 0, 0, 0, 0, 2, 0),
)
EF_D = (2, -1, 1, -1, -1, -1, 1)
EF_BETA = tuple(map(F, ("7/4", "63/40", "63/40", "7/8", "7/8", "7/40", "7/40")))


def verify(cert):
    profile = cert["profile"]
    m, horizon, r = (profile[key] for key in ("m", "T", "r"))
    q0, period = (profile[key] for key in ("q_residue", "q_period"))
    assert (m, horizon, r, q0, period) == (9, 4, 5, 6, 40)
    n = profile["populations"]
    assert n == [1, 3, 2, 3, 2, 2, 1, 4]
    ell, k = m - r, horizon * r // m
    remainder = horizon * r - k * m
    a0 = (m - remainder) * q0 + r * (k + 1 - horizon)
    dl, dh = F((horizon - k) * a0, horizon * ell), F(k * a0, horizon * r)
    fl, fh = dl % 1, dh % 1
    assert (fl, fh) == (F(5, 8), F(7, 10))
    assert F((horizon - k) * (m - remainder) * period, horizon * ell).denominator == 1
    assert F(k * (m - remainder) * period, horizon * r).denominator == 1
    charge = [-fl, 1 - fl, -fh, 1 - fh] * 2
    marked_per_mode = ell * fl + r * fh
    high_marks = horizon * r * fh
    assert marked_per_mode == 6 and high_marks == 14
    assert n[1] + n[3] == n[5] + n[7] == marked_per_mode
    assert 2 * (n[3] + n[7]) == high_marks
    assert n[3] == high_marks // horizon and n[7] == high_marks // horizon + 1
    for seed in (q0, q0 + 2 * period):
        a = (m - remainder) * seed + r * (k + 1 - horizon)
        ideals = [F((horizon - k) * a, horizon * ell)] * 2 + [F(k * a, horizon * r)] * 2
        degree = [value.numerator // value.denominator + int(i % 2)
                  for i, value in enumerate(ideals)]
        for offset in (0, 4):
            assert sum(n[offset + i] * degree[i] for i in range(4)) == a
            assert all(0 <= degree[i] <= seed + int(i >= 2) for i in range(4))
        assert 2 * sum(n[offset + i] * degree[i] for offset in (0, 4) for i in (2, 3)) == k * a

    slopes = {2: (F(7, 8), F(7, 10)), 3: (F(1, 8), F(3, 10))}
    masses = {2: F(m - remainder), 3: F(remainder)}
    mu = {j: (horizon - j) * fl + j * fh for j in (2, 3)}
    norm2 = horizon * (ell * fl * (1 - fl) + r * fh * (1 - fh))
    variance = sum(masses[j] * (mu[j] % 1) * (1 - mu[j] % 1) for j in (2, 3))
    alpha = norm2 / (horizon * norm2 - variance)
    assert (norm2, variance, alpha) == (F(159, 20), F(1593, 800), F(2120, 7949))
    potential = tuple(map(F, cert["potential"]))
    assert potential == tuple(alpha * d for d in charge)
    assert F(cert["scale"]) == alpha
    duals = {int(j): tuple(map(F, values)) for j, values in cert["duals"].items()}
    assert set(duals) == {2, 3}
    for j in duals:
        expected = tuple(alpha * alpha * ((5 - 2 * mu[j]) * int(i % 2) + (mu[j] * mu[j] - 6) / 4)
                         for i in range(8))
        assert duals[j] == expected
    weights = {(entry["layer"], tuple(entry["column"])): F(entry["weight"])
               for entry in cert["positive_orbits"]}
    assert len(weights) == len(cert["positive_orbits"]) == 16 and min(weights.values()) > 0

    mode_n = [n[:4], n[:4], n[4:], n[4:]]
    patterns = defaultdict(list)
    labeled_multiplicity = defaultdict(int)
    for cats in product(range(4), repeat=horizon):
        layer = sum(cat >= 2 for cat in cats)
        if layer not in (2, 3):
            continue
        column = [0] * 8
        multiplicity = 1
        for t, cat in enumerate(cats):
            column[4 * (t // 2) + cat] += 1
            multiplicity *= mode_n[t][cat]
        key = (layer, tuple(column))
        patterns[key].append((cats, multiplicity))
        labeled_multiplicity[key] += multiplicity
    assert len(patterns) == 58 and len([key for key in patterns if key[0] == 2]) == 34
    assert set(weights) <= set(patterns) and sum(labeled_multiplicity.values()) == 4400
    marginals = {(j, t, cat): F(0) for j in (2, 3) for t in range(4) for cat in range(4)}
    responses = {(t, cat): F(0) for t in range(4) for cat in range(4)}
    all_slacks = {}
    scalar_variance = F(0)
    adjacency = [set() for _ in range(m * horizon)]
    category_labels = []
    for t in range(4):
        start, labels = 0, []
        for pop in mode_n[t]:
            labels.append(range(start, start + pop))
            start += pop
        assert start == m
        category_labels.append(labels)
    positive_labeled = 0
    for key, items in patterns.items():
        layer, column = key
        total = sum(c * h for c, h in zip(column, potential))
        marks = sum(column[i] for i in (1, 3, 5, 7))
        slack = total * total - sum(c * lam for c, lam in zip(column, duals[layer]))
        assert slack == alpha * alpha * (marks - 2) * (marks - 3) >= 0
        all_slacks[key] = slack
        if key not in weights:
            continue
        assert slack == 0
        weight = weights[key]
        scalar_variance += weight * (marks - mu[layer]) ** 2
        for cats, multiplicity in items:
            pattern_mass = weight * F(multiplicity, labeled_multiplicity[key])
            for t, cat in enumerate(cats):
                per_vertex_mass = pattern_mass / mode_n[t][cat]
                marginals[layer, t, cat] += per_vertex_mass
                responses[t, cat] += per_vertex_mass * total
            for labels in product(*(category_labels[t][cat] for t, cat in enumerate(cats))):
                positive_labeled += 1
                vertices = [m * t + label for t, label in enumerate(labels)]
                for vertex in vertices[1:]:
                    adjacency[vertices[0]].add(vertex)
                    adjacency[vertex].add(vertices[0])
    assert scalar_variance == variance and positive_labeled == 2036
    for t in range(4):
        assert sum(mode_n[t][cat] * potential[4 * (t // 2) + cat] for cat in range(4)) == 0
        for cat in range(4):
            index = 4 * (t // 2) + cat
            for j in (2, 3):
                assert marginals[j, t, cat] == slopes[j][int(cat >= 2)]
            assert horizon * potential[index] - responses[t, cat] == charge[index]
    visited, pending = {0}, [0]
    while pending:
        for vertex in adjacency[pending.pop()]:
            if vertex not in visited:
                visited.add(vertex)
                pending.append(vertex)
    assert len(visited) == m * horizon
    energy = sum(2 * n[i] * charge[i] * potential[i] for i in range(8))
    assert energy == alpha * norm2 == F(cert["energy"]) == F(16854, 7949)
    p, beta = F(r, m), F(remainder, m)
    ig_scale = horizon * p * (1 - p) / (horizon * horizon * p * (1 - p) - beta * (1 - beta))
    factor = ig_scale * ig_scale / (2 * m)
    assert ig_scale == F(40, 153) and factor * energy == F(4494400, 558234423)

    # The complete closed EF56 segment, independently of the upper layer.
    assert all(sum(d * c[i] for d, c in zip(EF_D, EF_COLS)) == 0 for i in range(8))
    assert all(sum(b * c[i] for b, c in zip(EF_BETA, EF_COLS)) == 2 * n[i] * slopes[2][int(i % 4 >= 2)]
               for i in range(8))
    left = max(-b / d for b, d in zip(EF_BETA, EF_D) if d > 0)
    right = min(-b / d for b, d in zip(EF_BETA, EF_D) if d < 0)
    assert (left, right) == (F(-7, 40), F(7, 40))
    slacks = [all_slacks[2, col] for col in EF_COLS]
    assert slacks == [2 * alpha * alpha * int(i in (2, 5, 6)) for i in range(7)]
    base_gap = sum(b * s for b, s in zip(EF_BETA, slacks))
    slope_gap = sum(d * s for d, s in zip(EF_D, slacks))
    assert (base_gap, slope_gap) == (F(77, 20) * alpha * alpha, 2 * alpha * alpha)
    gap = min(base_gap + endpoint * slope_gap for endpoint in (left, right))
    assert gap == F(7, 2) * alpha * alpha == F(15730400, 63186601)
    assert factor * gap == F(12584320000, 13312216285281)
    return dict(status="PASS_INDEPENDENT_EXACT_SCALAR_AND_CLOSED_SEGMENT_GAP",
                energy=str(energy),IG_constant=str(factor * energy),
                scale=str(alpha),charge_norm_squared=str(norm2),
                integer_variance_lower_bound=str(variance),
                layers=list(masses),layer_means={j: str(v) for j, v in mu.items()},
                category_patterns=sum(map(len, patterns.values())),orbits=len(patterns),
                labeled_cells_covered_by_category_lift=sum(labeled_multiplicity.values()),
                positive_orbits=len(weights),positive_labeled_cells_enumerated=positive_labeled,
                per_category_layer_margins=32,implied_labeled_layer_margins=72,
                per_category_stationarity_equalities=16,implied_labeled_stationarity_equalities=36,
                graph_connected_vertices=len(visited),potential_in_U=True,
                tight_orbits=sum(s == 0 for s in all_slacks.values()),
                EF56_positive_slack_columns=[2, 5, 6],
                EF56_closed_segment=[str(left), str(right)],
                EF56_energy_gap=str(gap),EF56_IG_coefficient_gap=str(factor * gap),
                scope="Independent exact finite certificate plus IG/PB analytical passage; no discovery code imported.")


def main():
    signal.alarm(540)
    parser = ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=ROOT / "experiments/round57_exact/certificate.json")
    parser.add_argument("--output", type=Path, default=HERE / "scalar_verification.json")
    args = parser.parse_args()
    started = time.monotonic()
    result = verify(json.loads(args.certificate.read_text()))
    result["elapsed_seconds"] = time.monotonic() - started
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
