"""Independent exact categorical audit of NS58 and the scalar capacity obstruction.

Only certificate data are read. No builder, previous checker, or solver imports.
Full labeled statements follow from an explicit uniform Cartesian lift.
"""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def rref(matrix):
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
            if i != row and a[i][col]:
                factor = a[i][col]
                a[i] = [v - factor * w for v, w in zip(a[i], a[row])]
        pivots.append(col)
    return a, pivots


def nullspace(matrix):
    reduced, pivots = rref(matrix)
    basis = []
    for free in range(len(matrix[0])):
        if free in pivots:
            continue
        v = [F(0)] * len(matrix[0])
        v[free] = F(1)
        for row, pivot in enumerate(pivots):
            v[pivot] = -reduced[row][free]
        assert all(sum(a * b for a, b in zip(row, v)) == 0 for row in matrix)
        basis.append(v)
    return len(pivots), basis


def verify(cert):
    p = cert["profile"]
    assert p == dict(m=23, l=13, r=10, q=81, T=5, groups=[2, 3], k=2, h=4,
                     fL="7/65", fH="19/25", populations=[11, 2, 3, 7, 12, 1, 2, 8])
    m, ell, r, horizon = p["m"], p["l"], p["r"], p["T"]
    groups, n = p["groups"], p["populations"]
    k = horizon * r // m
    remainder = horizon * r - k * m
    a0 = (m - remainder) * p["q"] + r * (k + 1 - horizon)
    dl = F((horizon - k) * a0, horizon * ell)
    dh = F(k * a0, horizon * r)
    f, g = dl % 1, dh % 1
    assert (k, remainder, f, g) == (2, 4, F(7, 65), F(19, 25))
    slopes = {2: (F((horizon - k) * (m - remainder), horizon * ell),
                  F(k * (m - remainder), horizon * r))}
    slopes[3] = tuple(1 - v for v in slopes[2])
    period = lcm(*(v.denominator for v in slopes[2]))
    assert period == 325
    charge = [-f, 1 - f, -g, 1 - g] * 2
    populations = [n[:4]] * groups[0] + [n[4:]] * groups[1]
    aggregate = [groups[i // 4] * n[i] for i in range(8)]
    for seed in (p["q"], p["q"] + period):
        a = (m - remainder) * seed + r * (k + 1 - horizon)
        low = F((horizon - k) * a, horizon * ell)
        high = F(k * a, horizon * r)
        assert (low % 1, high % 1) == (f, g)
        degree = [int(low), int(low) + 1, int(high), int(high) + 1]
        for counts in populations:
            assert sum(counts[i] * degree[i] for i in range(4)) == a
            assert all(0 <= degree[i] <= seed + int(i >= 2) for i in range(4))
        assert sum(counts[i] * degree[i] for counts in populations for i in (2, 3)) == k * a
    assert ell * f + r * g == 9 and horizon * r * g == 38
    assert groups[0] * n[3] + groups[1] * n[7] == 38

    h = tuple(map(F, cert["potential"]))
    dual = {int(j): tuple(map(F, values)) for j, values in cert["duals"].items()}
    assert len(h) == 8 and set(dual) == {2, 3}
    weights = {(entry["layer"], tuple(entry["column"])): F(entry["weight"])
               for entry in cert["positive_orbits"]}
    assert len(weights) == len(cert["positive_orbits"]) == 14 and min(weights.values()) > 0
    patterns, multiplicity = defaultdict(list), defaultdict(int)
    for cats in product(range(4), repeat=horizon):
        layer = sum(cat >= 2 for cat in cats)
        if layer not in (2, 3):
            continue
        column = [0] * 8
        count = 1
        for mode, cat in enumerate(cats):
            column[4 * int(mode >= groups[0]) + cat] += 1
            count *= populations[mode][cat]
        key = layer, tuple(column)
        patterns[key].append((cats, count))
        multiplicity[key] += count
    assert len(patterns) == 108 and set(weights) <= set(patterns)
    assert sum(map(len, patterns.values())) == 640 and sum(multiplicity.values()) == 3887000
    margins = {(j, t, cat): F(0) for j in (2, 3) for t in range(horizon) for cat in range(4)}
    response = {(t, cat): F(0) for t in range(horizon) for cat in range(4)}
    adjacency = [set() for _ in range(4 * horizon)]
    all_slacks, tight, positive_patterns, positive_cells = {}, [], 0, 0
    actual_variance = F(0)
    means = {j: (horizon - j) * f + j * g for j in (2, 3)}
    floors = {j: int(v) for j, v in means.items()}
    taus = {j: means[j] - floors[j] for j in means}
    for key, items in patterns.items():
        layer, col = key
        total = sum(c * value for c, value in zip(col, h))
        slack = total * total - sum(c * value for c, value in zip(col, dual[layer]))
        assert slack >= 0
        all_slacks[key] = slack
        if slack == 0:
            tight.append(key)
        if key not in weights:
            continue
        assert slack == 0
        marks = sum(col[i] for i in (1, 3, 5, 7))
        assert marks in (floors[layer], floors[layer] + 1)
        actual_variance += weights[key] * (marks - means[layer]) ** 2
        positive_cells += multiplicity[key]
        for cats, count in items:
            positive_patterns += 1
            mass = weights[key] * F(count, multiplicity[key])
            vertices = []
            for mode, cat in enumerate(cats):
                per_vertex = mass / populations[mode][cat]
                margins[layer, mode, cat] += per_vertex
                response[mode, cat] += per_vertex * total
                vertices.append(4 * mode + cat)
            for vertex in vertices[1:]:
                adjacency[vertices[0]].add(vertex)
                adjacency[vertex].add(vertices[0])
    assert positive_patterns == 97 and positive_cells == 2028896
    for mode in range(horizon):
        offset = 4 * int(mode >= groups[0])
        assert sum(populations[mode][cat] * h[offset + cat] for cat in range(4)) == 0
        for cat in range(4):
            for layer in (2, 3):
                assert margins[layer, mode, cat] == slopes[layer][int(cat >= 2)]
            assert horizon * h[offset + cat] - response[mode, cat] == charge[offset + cat]
    visited, pending = {0}, [0]
    while pending:
        for vertex in adjacency[pending.pop()]:
            if vertex not in visited:
                visited.add(vertex)
                pending.append(vertex)
    assert len(visited) == 4 * horizon
    slack_summary = {}
    for layer in (2, 3):
        values = [s for (j, col), s in all_slacks.items() if j == layer]
        slack_summary[str(layer)] = dict(orbits=len(values), tight=sum(s == 0 for s in values),
                                         min_positive=str(min(s for s in values if s)))
    assert slack_summary == cert["slack_summary"]
    energy = sum(pop * d * value for pop, d, value in zip(aggregate, charge, h))
    assert energy == F(cert["energy"]) == F(704326304, 218700093)
    non_scalar_witness = h[1] * charge[0] - h[0] * charge[1]
    assert non_scalar_witness != 0 and cert["non_scalar_exact"]
    rho, beta = F(r, m), F(remainder, m)
    ig_scale = horizon * rho * (1 - rho) / (horizon * horizon * rho * (1 - rho) - beta * (1 - beta))
    ig_constant = ig_scale * ig_scale * energy / (2 * m)
    assert ig_scale == F(325, 1587) and ig_constant == F(37197232930000, 12668659314119091)

    # Existing CI / SC condition, expressed as a per-state capacity bound.
    norm2 = sum(pop * d * d for pop, d in zip(aggregate, charge))
    layer_masses = {2: m - remainder, 3: remainder}
    variance = sum(layer_masses[j] * taus[j] * (1 - taus[j]) for j in (2, 3))
    assert norm2 == F(4994, 325) and variance == actual_variance == F(371122, 105625)
    kappa = variance / norm2
    tbar_low = sum(slopes[j][0] * taus[j] for j in (2, 3))
    upper_capacity = sum(slopes[j][0] for j in (2, 3) if taus[j] > 0)
    capacity_defect = kappa * (1 - f) - (upper_capacity - tbar_low)
    assert upper_capacity == 1 and capacity_defect == F(3503, 811525) > 0
    ci_intervals = {}
    ci_upper = F(0)
    for j in (2, 3):
        x, d, tau = (horizon - j) * f, floors[j], taus[j]
        lower0, upper0 = max(0, d - j), min(horizon - j, d)
        lower1, upper1 = max(0, d + 1 - j), min(horizon - j, d + 1)
        low = max(tau * lower1, x - (1 - tau) * upper0) - x * tau
        high = min(tau * upper1, x - (1 - tau) * lower0) - x * tau
        assert low <= high
        ci_intervals[str(j)] = [str(low), str(high)]
        ci_upper += layer_masses[j] * high
    ci_target = kappa * horizon * ell * f * (1 - f)
    assert ci_target - ci_upper == F(24521, 811525) == horizon * ell * f * capacity_defect
    arithmetic_bound = norm2 * norm2 / (horizon * norm2 - variance)
    assert arithmetic_bound == F(6235009, 1936032)
    assert energy - arithmetic_bound == F(134981099, 47045597605664) > 0

    # Diagnose the rational reconstruction subspace on ALL 29 tight columns.
    raw = [[F(0)] * 4 for _ in range(8)]
    raw[1][0] = raw[5][1] = F(1)
    for i in (2, 3, 6, 7):
        raw[i][2] = F(1)
    for i in (3, 7):
        raw[i][3] = F(1)
    projection = [[raw[i][a] - sum(n[t] * raw[t][a] for t in range(4 * (i // 4), 4 * (i // 4) + 4)) / m
                   for a in range(4)] for i in range(8)]
    theta = (h[1] - h[0], h[5] - h[4], h[2] - h[0], h[3] - h[2])
    assert all(sum(projection[i][a] * theta[a] for a in range(4)) == h[i] for i in range(8))
    ordered_tight = sorted(tight)
    margin_matrix = [[col[i] if j == layer else 0 for j, col in ordered_tight]
                     for layer in (2, 3) for i in range(8)]
    margin_rank, directions = nullspace(margin_matrix)
    assert (len(ordered_tight), margin_rank, len(directions)) == (29, 12, 17)
    projected_columns = [[sum(col[i] * projection[i][a] for i in range(8)) for a in range(4)]
                         for layer, col in ordered_tight]
    zero_coefficients = 0
    for direction in directions:
        for a in range(4):
            for b in range(4):
                assert sum(d * row[a] * row[b] for d, row in zip(direction, projected_columns)) == 0
                zero_coefficients += 1
    curvature = [[horizon * sum(aggregate[i] * projection[i][a] * projection[i][b] for i in range(8))
                  - sum(weight * sum(col[i] * projection[i][a] for i in range(8))
                        * sum(col[i] * projection[i][b] for i in range(8))
                        for (layer, col), weight in weights.items())
                  for b in range(4)] for a in range(4)]
    rhs = [sum(aggregate[i] * charge[i] * projection[i][a] for i in range(8)) for a in range(4)]
    assert len(rref(curvature)[1]) == 4
    assert all(sum(curvature[a][b] * theta[b] for b in range(4)) == rhs[a] for a in range(4))

    return dict(status="PASS_INDEPENDENT_NS58_AND_CONDITIONAL_OBSTRUCTION",
                energy=str(energy), IG_constant=str(ig_constant), IG_scale=str(ig_scale),
                q_residue=81, q_period=period, orbits=len(patterns), category_patterns=640,
                labeled_cells_covered_by_uniform_lift=sum(multiplicity.values()),
                positive_orbits=14, positive_category_patterns=positive_patterns,
                positive_labeled_cells=positive_cells, connected_category_vertices=len(visited),
                connected_labeled_vertices=m * horizon, category_layer_margin_checks=40,
                implied_labeled_layer_margins=230, category_stationarity_checks=20,
                implied_labeled_stationarity=115, potential_in_U=True, unique_optimal_potential=True,
                non_scalar_cross_product=str(non_scalar_witness), slacks=slack_summary,
                cell_mark_means={j: str(v) for j, v in means.items()},
                floor_by_layer=floors, charge_norm_squared=str(norm2),
                attained_integer_variance=str(variance), scalar_kappa=str(kappa),
                low_weighted_tau=str(tbar_low), low_upper_branch_capacity=str(upper_capacity),
                low_marked_capacity_defect=str(capacity_defect), CI_intervals=ci_intervals,
                CI_target=str(ci_target), CI_upper=str(ci_upper), CI_defect=str(ci_target - ci_upper),
                arithmetic_bound=str(arithmetic_bound), energy_excess=str(energy - arithmetic_bound),
                restricted_parameters=list(map(str, theta)), restricted_dimension=4,
                tight_margin_rank=margin_rank, tight_margin_nullity=len(directions),
                vanished_restricted_moment_coefficients=zero_coefficients, restricted_curvature_rank=4,
                scope="Exact finite certificate; global IG/PB and capacity statements require the analytical arguments.")


def main():
    signal.alarm(540)
    parser = ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=ROOT / "experiments/round58_central/certificate.json")
    parser.add_argument("--output", type=Path, default=HERE / "verification.json")
    args = parser.parse_args()
    started = time.monotonic()
    out = verify(json.loads(args.certificate.read_text()))
    out["elapsed_seconds"] = time.monotonic() - started
    args.output.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
