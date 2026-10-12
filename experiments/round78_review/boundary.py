"""Independent presence-cut reconstruction and physical boundary controls."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import signal
import time

from .exact import (counts, determinant, dot, encode, kernel, multiply,
                    nodes, populations, rank, solve, transpose)

ROOT = Path(__file__).resolve().parents[2]
BLOCKS = tuple((2*j, 2*j+1) for j in range(4))


def presence():
    records = []
    for choices in product((1, 2, 3), repeat=4):
        present = [v for j, choice in enumerate(choices) for v in BLOCKS[j]
                   if choice & (1 << (v % 2))]
        if len(present) == 8:
            continue
        cuts = []
        for mask in range(1, 1 << len(present)):
            if mask % 2 != 1 or mask == (1 << len(present))-1:
                continue
            left = [v for j, v in enumerate(present) if mask & (1 << j)]
            right = [v for v in present if v not in left]
            missing = [[side, block] for side, vertices in enumerate((left, right))
                       for block, pair in enumerate(BLOCKS) if not set(pair).intersection(vertices)]
            assert missing
            cuts.append(dict(left=left, right=right, missing_blocks=missing))
        records.append(dict(vertices=present, cuts=cuts))
    assert len(records) == 3**4-1 == 80
    histogram = Counter(len(row['vertices']) for row in records)
    assert histogram == {4: 16, 5: 32, 6: 24, 7: 8}
    assert sum(len(row['cuts']) for row in records) == 1840
    return records, histogram


def product_masses(profile):
    """Aggregate ordered A draws, keeping the factor two of unlike A types."""
    l, r, _, _, _ = profile
    n = populations(profile)
    probabilities = [[F(n[i], l if i % 4 < 2 else r) for i in pair] for pair in BLOCKS]
    masses = defaultdict(F)
    for layer in (1, 2):
        scale = F(2*l-r if layer == 1 else 2*r-l, 3)
        al, ah, sl, sh = probabilities
        for i, j, k in product((0, 1), repeat=3):
            mass = 2*scale*(al[i]*ah[j]*sl[k] if layer == 1 else ah[i]*al[j]*sh[k])
            masses[layer, ('cube', (i, j, k))] += mass
        aa, ss = (al, sh) if layer == 1 else (ah, sl)
        for i, j, k in product((0, 1), repeat=3):
            masses[layer, ('line', (i+j, k))] += scale*aa[i]*aa[j]*ss[k]
    return masses


def physical_control(profile):
    l, r, a, b, s = profile
    n = populations(profile)
    assert min(n) == 0 and min(2*l-r, 2*r-l) > 0
    vertices = [i for i, count in enumerate(n) if count]
    location = {v: i for i, v in enumerate(vertices)}
    raw = [[F(0)]*len(vertices) for _ in vertices]
    margins = [[F(0)]*8 for _ in range(2)]
    adjacency = {i: set() for i in vertices}
    positive = 0
    for (layer, cell), mass in product_masses(profile).items():
        assert mass >= 0
        cats = nodes(layer, cell)
        for i in cats:
            margins[layer-1][i] += mass
        if mass == 0:
            continue
        positive += 1
        assert set(cats) <= set(vertices)
        for i, j in combinations(cats, 2):
            adjacency[i].add(j)
            adjacency[j].add(i)
            u, v = location[i], location[j]
            raw[u][u] += mass
            raw[v][v] += mass
            raw[u][v] -= mass
            raw[v][u] -= mass
    visited, pending = set(), {vertices[0]}
    while pending:
        v = pending.pop()
        visited.add(v)
        pending |= adjacency[v]-visited
    assert visited == set(vertices)
    c, h = 2*l-r, 2*r-l
    for j in range(2):
        ul, uh = (F(2*c, 3*l), F(c, 3*r)) if j == 0 else (F(h, 3*l), F(2*h, 3*r))
        target = [count*(2 if i < 4 else 1)*(ul if i % 4 < 2 else uh) for i, count in enumerate(n)]
        assert margins[j] == target
    assert rank(raw) == len(vertices)-1
    w = [F(n[i])*(2 if i < 4 else 1) for i in vertices]
    xi = [F(-r if i % 4 < 2 else l) for i in vertices]
    constraints = [[F(n[i]) if i < 4 else F(0) for i in vertices],
                   [F(n[i]) if i >= 4 else F(0) for i in vertices],
                   [weight*type_value for weight, type_value in zip(w, xi)]]
    assert rank(constraints) == 3
    assert dot(w, [x*x for x in xi]) == 3*l*r*(l+r)
    gamma = [F(1 if i < 4 else -2) for i in vertices]
    for vec, eigen in (([F(1)]*len(vertices), F(0)),
                       (gamma, F(3)), (xi, F(2*(l+r)**2, 3*l*r))):
        assert [dot(row, vec) for row in raw] == [eigen*x*y for x, y in zip(w, vec)]
    f, g = F(3*a-s, 3*l), F(3*b+s, 3*r)
    all_delta = (-f, 1-f, -g, 1-g)*2
    delta = [all_delta[i] for i in vertices]
    assert all(dot(row, delta) == 0 for row in constraints)
    vectors = kernel(constraints)
    assert len(vectors) == len(vertices)-3
    basis = transpose(vectors)
    physical = multiply(multiply(vectors, raw), basis)
    minors = [determinant([row[:j] for row in physical[:j]]) for j in range(1, len(vectors)+1)]
    assert min(minors) > 0
    rhs = [dot(vec, [weight*d for weight, d in zip(w, delta)]) for vec in vectors]
    coordinates = solve(physical, rhs)
    potential = [dot(row, coordinates) for row in basis]
    assert [dot(row, potential) for row in raw] == [weight*d for weight, d in zip(w, delta)]
    return dict(profile=list(profile), populations=list(n), present_vertices=vertices,
                physical_dimension=len(vertices)-3, raw_present_rank=len(vertices)-1,
                full_eight_rank=len(vertices)-1, positive_cells=positive,
                sylvester_minors=list(map(str, minors)), potential=list(map(str, potential)),
                CP_realization_asserted=False, illustrative_not_universal_profile_search=True)


def review(expected):
    records, histogram = presence()
    assert records == expected['presence_patterns']
    assert {str(k): v for k, v in histogram.items()} == expected['presence_histogram']
    controls = [physical_control(tuple(row['profile'])) for row in expected['rational_profile_controls']]
    assert controls == expected['rational_profile_controls']
    extra = physical_control((1, 1, 1, 0, 1))
    assert extra['physical_dimension'] == 1 and extra['raw_present_rank'] == 3
    return dict(status='PASS_INDEPENDENT_SG78_BOUNDARY_RECONSTRUCTION',
                presence_patterns=80, nontrivial_unoriented_cuts=1840,
                presence_histogram=histogram, complete_root_patterns_and_controls_equal=True,
                rational_controls=controls, independent_small_positive_sign_control=extra,
                universal_scope='Analytic component proof; finite controls illustrate dimensions only.',
                no_CP_needed_on_population_boundary=True, no_fixed_five_PD_claim=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=Path, default=ROOT/'experiments/round78_boundary/verification.json')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    expected = json.loads(args.input.read_text())
    result = review(expected)
    result['source_sha256'] = {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest()
                              for p in (Path(__file__).resolve(), Path(__file__).with_name('exact.py'),
                                        args.input, ROOT/'experiments/round78_boundary/proof.md',
                                        Path(__file__).with_name('sg_population_boundary.md'))}
    result['elapsed_seconds'] = time.monotonic()-started
    output = args.output/'boundary_verification.json' if not args.output.suffix else args.output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(encode(result), indent=2, sort_keys=True)+'\n')
    print(json.dumps({k: result[k] for k in ('status', 'presence_patterns', 'nontrivial_unoriented_cuts', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
