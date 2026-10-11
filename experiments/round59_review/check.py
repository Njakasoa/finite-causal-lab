"""Independent exact audit of the nonzero-offset witnesses and mark complement.

Only JSON certificate data and stdlib are used. Orbit counts, Cartesian lift,
stationarity, dual inequalities, and connectivity are recomputed here. No
builder, archived checker, or solver is imported.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from math import comb, factorial, lcm
from pathlib import Path
import copy
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SWAP = (1, 0, 3, 2, 5, 4, 7, 6)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def compositions(total, width):
    if width == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, width - 1):
            yield (first,) + rest


def multinomial(column):
    answer = factorial(sum(column))
    for value in column:
        answer //= factorial(value)
    return answer


def connected_lift(weights, groups, populations):
    """Category graph edges correspond to complete bipartite labeled edges.

    Two categories in different modes can coexist in an orbit iff its count
    vector contains both (twice when they are the same category and group).
    Cartesian filling then joins every labeled vertex in each adjacent fiber.
    """
    mode_groups = [0] * groups[0] + [1] * groups[1]
    vertices = [(t, cat) for t, g in enumerate(mode_groups) for cat in range(4)
                if populations[4 * g + cat] > 0]
    edges = {v: set() for v in vertices}
    for layer, column in weights:
        for t, cat in vertices:
            i = 4 * mode_groups[t] + cat
            if not column[i]:
                continue
            for s, other in vertices:
                if s <= t:
                    continue
                j = 4 * mode_groups[s] + other
                if column[j] and (i != j or column[i] >= 2):
                    edges[t, cat].add((s, other))
                    edges[s, other].add((t, cat))
    seen, todo = {vertices[0]}, [vertices[0]]
    while todo:
        for v in edges[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    assert len(seen) == len(vertices) and all(edges.values())
    return len(vertices), sum(populations[4 * g + cat] for t, g in enumerate(mode_groups)
                              for cat in range(4))


def verify(data):
    p = data["profile"]
    m, ell, r, T, q = (p[key] for key in ("m", "l", "r", "T", "q"))
    groups, n = p["groups"], p["populations"]
    assert m == ell + r and sum(groups) == T and len(groups) == 2
    assert len(n) == 8 and all(isinstance(v, int) and v >= 0 for v in n)
    k, remainder = divmod(T * r, m)
    assert (k, remainder) == (p["k"], p["h"]) and 0 < remainder < m
    layers = (k, k + 1)
    f, g = F(p["fL"]), F(p["fH"])
    assert 0 < f < 1 and 0 < g < 1
    marks_per_mode = ell * f + r * g
    high_marks = T * r * g
    assert marks_per_mode.denominator == high_marks.denominator == 1
    high_floor = high_marks // T
    for off in (0, 4):
        assert n[off] + n[off + 1] == ell and n[off + 2] + n[off + 3] == r
        assert n[off + 1] + n[off + 3] == marks_per_mode
        assert n[off + 3] in (high_floor, high_floor + 1)
    assert groups[0] * n[3] + groups[1] * n[7] == high_marks

    slope = (F((T - k) * (m - remainder), T * ell),
             F(k * (m - remainder), T * r))
    assert all(0 < v < 1 for v in slope)
    u = {k: slope, k + 1: tuple(1 - v for v in slope)}
    period = lcm(*(v.denominator for v in slope))
    seed_degrees = None
    for seed in (q, q + period):
        a = (m - remainder) * seed + r * (k + 1 - T)
        low, high = F((T - k) * a, T * ell), F(k * a, T * r)
        assert (low % 1, high % 1) == (f, g)
        degrees = (low // 1, low // 1 + 1, high // 1, high // 1 + 1)
        assert all(0 <= degrees[i] <= seed + int(i >= 2) for i in range(4))
        for off in (0, 4):
            assert dot(n[off:off + 4], degrees) == a
        assert sum(groups[t] * dot(n[4 * t + 2:4 * t + 4], degrees[2:])
                   for t in range(2)) == k * a
        if seed_degrees is None:
            seed_degrees = degrees
        else:
            assert tuple(degrees[i] - seed_degrees[i] for i in range(4)) == (
                period * slope[0], period * slope[0], period * slope[1], period * slope[1])
    # Period increments remain inside the degree bounds for every later seed.
    assert all(0 <= period * v <= period for v in slope)

    h = tuple(map(F, data["potential"]))
    delta = (-f, 1 - f, -g, 1 - g) * 2
    aggregate = tuple(groups[i // 4] * n[i] for i in range(8))
    assert len(h) == 8 and all(dot(n[off:off + 4], h[off:off + 4]) == 0 for off in (0, 4))
    dual = {int(layer): tuple(map(F, values)) for layer, values in data["duals"].items()}
    assert set(dual) == set(layers) and all(len(v) == 8 for v in dual.values())
    weights = {(entry["layer"], tuple(entry["column"])): F(entry["weight"])
               for entry in data["positive_orbits"]}
    assert len(weights) == len(data["positive_orbits"]) and min(weights.values()) > 0

    margins = {layer: [F(0)] * 8 for layer in layers}
    response = [F(0)] * 8
    slacks, orbit_count, all_cells = {j: [] for j in layers}, {j: 0 for j in layers}, {j: 0 for j in layers}
    support, positive_patterns, positive_cells = set(), 0, 0
    moment = F(0)
    for a in compositions(groups[0], 4):
        for b in compositions(groups[1], 4):
            col = a + b
            if any(c and not pop for c, pop in zip(col, n)):
                continue
            layer = a[2] + a[3] + b[2] + b[3]
            if layer not in layers:
                continue
            key = layer, col
            support.add(key)
            pattern_count = multinomial(a) * multinomial(b)
            cell_count = pattern_count
            for c, pop in zip(col, n):
                cell_count *= pop ** c
            orbit_count[layer] += 1
            all_cells[layer] += cell_count
            total = dot(col, h)
            slack = total * total - dot(col, dual[layer])
            assert slack >= 0
            slacks[layer].append(slack)
            weight = weights.get(key, F(0))
            if weight:
                assert slack == 0
                positive_patterns += pattern_count
                positive_cells += cell_count
                moment += weight * total * total
                for i, count in enumerate(col):
                    margins[layer][i] += weight * count
                    response[i] += weight * count * total
    assert set(weights) <= support
    assert all(all_cells[j] == comb(T, j) * ell ** (T - j) * r ** j for j in layers)
    for j in layers:
        expected = [aggregate[i] * u[j][int(i % 4 >= 2)] for i in range(8)]
        assert margins[j] == expected
        assert sum(weights.get((j, col), 0) for jj, col in support if jj == j) == (
            m - remainder if j == k else remainder)
    assert all(T * aggregate[i] * h[i] - response[i] == aggregate[i] * delta[i] for i in range(8))
    energy = dot(tuple(pop * d for pop, d in zip(aggregate, delta)), h)
    assert energy == F(data["energy"])
    quadratic = T * sum(pop * value * value for pop, value in zip(aggregate, h)) - moment
    assert quadratic == energy
    dual_moment = sum(dot(margins[j], dual[j]) for j in layers)
    assert dual_moment == moment
    category_vertices, labeled_vertices = connected_lift(weights, groups, n)
    assert labeled_vertices == T * m
    y = h[2] - h[0] - h[6] + h[4]
    contrast_pairs = ((0, 1), (2, 3), (4, 5), (6, 7))
    contrasts = [str(h[b] - h[a]) if n[a] and n[b] else None for a, b in contrast_pairs]
    assert y != 0 or data.get("allow_zero_offset", False)
    if "intergroup_offset" in data:
        assert y == F(data["intergroup_offset"])
    scale = F(T * r * ell, T * T * r * ell - remainder * (m - remainder))
    constant = scale * scale * energy / (2 * m)
    summaries = {str(j): dict(orbits=orbit_count[j], tight=sum(v == 0 for v in slacks[j]),
                              min_positive=str(min(v for v in slacks[j] if v > 0))) for j in layers}
    if "slack_summary" in data:
        assert summaries == data["slack_summary"]
    return dict(status="PASS_EXACT_CATEGORICAL_CERTIFICATE", energy=str(energy),
                q_residue=q, q_period=period, populations=n, groups=groups,
                IG_scale=str(scale), IG_constant=str(constant), intergroup_offset=str(y),
                contrasts=contrasts, all_eight_categories_positive=min(n) > 0,
                orbit_count=sum(orbit_count.values()), labeled_cells=sum(all_cells.values()),
                positive_orbits=len(weights), positive_patterns=positive_patterns,
                positive_labeled_cells=positive_cells, connected_category_vertices=category_vertices,
                connected_labeled_vertices=labeled_vertices, separated_margin_checks=16,
                aggregate_stationarity_checks=8, unique_centered_optimal_potential=True,
                primal_quadratic_equals_energy=True, dual_objective_equals_moment=True,
                slacks=summaries)


def complement(data, seed):
    answer = copy.deepcopy(data)
    p = answer["profile"]
    p["q"] = seed
    p["populations"] = [data["profile"]["populations"][i] for i in SWAP]
    p["fL"], p["fH"] = str(1 - F(p["fL"])), str(1 - F(p["fH"]))
    answer["potential"] = [str(-F(data["potential"][i])) for i in SWAP]
    answer["duals"] = {j: [values[i] for i in SWAP] for j, values in data["duals"].items()}
    for orbit in answer["positive_orbits"]:
        orbit["column"] = [orbit["column"][i] for i in SWAP]
    h = tuple(map(F, answer["potential"]))
    answer["intergroup_offset"] = str(h[2] - h[0] - h[6] + h[4])
    answer.pop("allow_zero_offset", None)
    answer["status"] = "DERIVED_BY_EXACT_MARK_COMPLEMENT_REQUIRES_CHECK"
    return answer


def historical_vo19():
    """Literal seven-orbit data from VO.4; convert its Q upper dual to cost lower dual."""
    h_num = (-8, 226, -105, 0, -35, 0, -66, 171)
    upper = {1: (5054, 154346, 9800, 0, 0, 0, 0, 70152),
             2: (6728, 170528, 38666, 0, 0, 0, 0, 84846)}
    rows = ((2, 2, 0, 3, "2/3"), (1, 2, 0, 0, "4/3"),
            (2, 1, 2, 2, "1/9"), (1, 1, 0, 2, "8/9"),
            (2, 0, 2, 2, "2/9"), (1, 0, 0, 3, "4/3"),
            (1, 0, 0, 2, "4/9"))
    orbits = []
    for j, a, b, c, mass in rows:
        column = [0] * 8
        column[a] += 1
        column[4 + b] += 1
        column[4 + c] += 1
        orbits.append(dict(layer=j, column=column, weight=mass))
    return dict(profile=dict(m=5, l=3, r=2, T=3, q=4, groups=[1, 2], k=1, h=1,
                             fL="1/9", fH="1/3", populations=[2, 1, 2, 0, 3, 0, 1, 1]),
                potential=[str(F(v, 626)) for v in h_num], energy="284/313",
                intergroup_offset="-33/313", positive_orbits=orbits,
                duals={str(j): [str(F(3 * h_num[i] ** 2 - values[i], 626 ** 2))
                               for i in range(8)] for j, values in upper.items()})


def main():
    signal.alarm(540)
    parser = ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=ROOT / "experiments/round59_offset/certificate.json")
    parser.add_argument("--source", type=Path, default=ROOT / "experiments/round58_central/certificate.json")
    parser.add_argument("--output", type=Path, default=HERE / "verification.json")
    parser.add_argument("--write-complement", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    direct = json.loads(args.certificate.read_text())
    source = json.loads(args.source.read_text())
    source["allow_zero_offset"] = True
    transformed = complement(source, 229)
    direct_result, source_result = verify(direct), verify(source)
    transformed_result, historical_result = verify(transformed), verify(historical_vo19())
    assert direct_result["intergroup_offset"] == "-18375/201452299"
    assert transformed_result["intergroup_offset"] == "-17515/656100279"
    assert direct_result["IG_constant"] == "46732073861475/17102919238802591"
    assert transformed_result["energy"] == source_result["energy"]
    assert transformed_result["IG_constant"] == source_result["IG_constant"]
    assert transformed_result["slacks"] == source_result["slacks"]
    assert transformed_result["positive_labeled_cells"] == source_result["positive_labeled_cells"]
    h = tuple(map(F, source["potential"]))
    y, x, z, u, w = h[2] - h[0] - h[6] + h[4], h[1] - h[0], h[3] - h[2], h[5] - h[4], h[7] - h[6]
    assert F(transformed_result["intergroup_offset"]) == x - u - z + w - y
    for name, certificate in (("direct", direct), ("complement", transformed)):
        values = tuple(map(F, certificate["potential"]))
        assert values[3] - values[2] == values[7] - values[6]
        assert values[2] - values[0] - values[6] + values[4] == (
            values[1] - values[0] - values[5] + values[4])
    if args.write_complement:
        args.write_complement.write_text(json.dumps(transformed, indent=2) + "\n")
    out = dict(status="PASS_INDEPENDENT_NONZERO_OFFSET_REVIEW", direct=direct_result,
               source_NS58=source_result, complemented_NS58=transformed_result,
               historical_VO19=historical_result, complement_transport_verified=True,
               scope="Finite exact certificates plus analytical global dual and connectivity arguments; no universal compression claim.",
               elapsed_seconds=time.monotonic() - started)
    args.output.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out))


if __name__ == "__main__":
    main()
