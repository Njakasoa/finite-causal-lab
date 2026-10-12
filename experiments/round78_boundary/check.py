"""Exact SG78 presence-cut certificate and reduced physical controls.

The finite presence classification supports an analytic theorem. Illustrative
integer profiles do not stand in for all profiles or all transports.
"""
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BLOCKS = ((0, 1), (2, 3), (4, 5), (6, 7))


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), F(0))


def transpose(a):
    return list(map(list, zip(*a)))


def multiply(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def rref(a):
    out = [[F(x) for x in row] for row in a]
    pivots = []; row = 0
    for col in range(len(out[0]) if out else 0):
        pivot = next((j for j in range(row, len(out)) if out[j][col]), None)
        if pivot is None:
            continue
        out[row], out[pivot] = out[pivot], out[row]
        divisor = out[row][col]
        out[row] = [x/divisor for x in out[row]]
        for j in range(len(out)):
            if j != row:
                coefficient = out[j][col]
                out[j] = [x-coefficient*y for x, y in zip(out[j], out[row])]
        pivots.append(col); row += 1
        if row == len(out):
            break
    return out, pivots


def rank(a):
    return len(rref(a)[1])


def nullspace(a):
    reduced, pivots = rref(a); columns = len(a[0]); vectors = []
    for col in range(columns):
        if col in pivots:
            continue
        vector = [F(0)]*columns; vector[col] = F(1)
        for i, pivot in enumerate(pivots):
            vector[pivot] = -reduced[i][col]
        vectors.append(vector)
    return transpose(vectors)


def determinant(a):
    out = [[F(x) for x in row] for row in a]; result = F(1)
    for i in range(len(out)):
        pivot = next((j for j in range(i, len(out)) if out[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            out[i], out[pivot] = out[pivot], out[i]; result = -result
        value = out[i][i]; result *= value
        for j in range(i+1, len(out)):
            coefficient = out[j][i]/value
            for k in range(i+1, len(out)):
                out[j][k] -= coefficient*out[i][k]
    return result


def solve(a, b):
    reduced, pivots = rref([row+[value] for row, value in zip(a, b)])
    assert pivots == list(range(len(a)))
    return [row[-1] for row in reduced]


def presence_certificate():
    records = []; cut_count = 0; histogram = {}
    for choices in product((1, 2, 3), repeat=4):
        vertices = tuple(2*j+k for j, choice in enumerate(choices)
                         for k in (0, 1) if choice & (1 << k))
        if len(vertices) == 8:
            continue
        histogram[len(vertices)] = histogram.get(len(vertices), 0)+1
        cuts = []
        for bits in range(1, 1 << len(vertices)):
            left = tuple(v for j, v in enumerate(vertices) if bits & (1 << j))
            if vertices[0] not in left or len(left) == len(vertices):
                continue
            right = tuple(v for v in vertices if v not in left)
            missing = [(side, j) for side, part in enumerate((left, right))
                       for j, block in enumerate(BLOCKS) if not set(part) & set(block)]
            assert missing, (vertices, left, right)
            cuts.append({'left': left, 'right': right, 'missing_blocks': missing})
        assert len(cuts) == (1 << (len(vertices)-1))-1
        records.append({'vertices': vertices, 'cuts': cuts}); cut_count += len(cuts)
    assert len(records) == 80 and cut_count == 1840
    assert histogram == {4: 16, 5: 32, 6: 24, 7: 8}
    return records, cut_count, histogram


def populations(profile):
    l, r, a, b, s = profile
    return (l-a, a, r-b, b, l-a+s, a-s, r-b-s, b+s)


def vertices(layer, kind, ix):
    if kind == 'cube':
        i, j, k = ix
        return (i, 2+j, 4+k) if layer == 1 else (2+i, j, 6+k)
    n, mark = ix; start = 0 if layer == 1 else 2
    return tuple([start]*(2-n)+[start+1]*n+[6+mark if layer == 1 else 4+mark])


def product_transport(profile):
    l, r, _, _, _ = profile; n = populations(profile)
    out = []
    for layer in (1, 2):
        scale = F(2*l-r if layer == 1 else 2*r-l, 3)
        a_low = [F(v, l) for v in n[:2]]
        a_high = [F(v, r) for v in n[2:4]]
        s_low = [F(v, l) for v in n[4:6]]
        s_high = [F(v, r) for v in n[6:]]
        for i, j, k in product((0, 1), repeat=3):
            probability = (a_low[i]*a_high[j]*s_low[k] if layer == 1
                           else a_high[i]*a_low[j]*s_high[k])
            out.append((layer, 'cube', (i, j, k), 2*scale*probability))
        aa, ss = (a_low, s_high) if layer == 1 else (a_high, s_low)
        binomial = (aa[0]**2, 2*aa[0]*aa[1], aa[1]**2)
        for mark_count, mark in product(range(3), (0, 1)):
            out.append((layer, 'line', (mark_count, mark),
                        scale*binomial[mark_count]*ss[mark]))
    return out


def profile_control(profile):
    l, r, a, b, s = profile; c, h = 2*l-r, 2*r-l
    counts = populations(profile); assert min(counts) == 0
    support = tuple(i for i, n in enumerate(counts) if n)
    transport = product_transport(profile)
    observed = [[F(0)]*8 for _ in (1, 2)]; raw = [[F(0)]*8 for _ in range(8)]
    parent = {i: i for i in support}
    def find(i):
        while parent[i] != i:
            i = parent[i]
        return i
    positive_cells = 0
    for layer, kind, ix, mass in transport:
        assert mass >= 0
        cell = vertices(layer, kind, ix)
        for i in cell:
            observed[layer-1][i] += mass
        if not mass:
            continue
        positive_cells += 1; assert all(counts[i] > 0 for i in cell)
        for i in cell[1:]:
            parent[find(i)] = find(cell[0])
        for j in range(3):
            for k in range(j):
                row = [F(i == cell[j])-F(i == cell[k]) for i in range(8)]
                for v in range(8):
                    for w in range(8):
                        raw[v][w] += mass*row[v]*row[w]
    assert len({find(i) for i in support}) == 1
    for j in (0, 1):
        low, high = ((F(2*c, 3*l), F(c, 3*r)) if j == 0
                     else (F(h, 3*l), F(2*h, 3*r)))
        required = [n*(2 if i < 4 else 1)*(low if i % 4 < 2 else high)
                    for i, n in enumerate(counts)]
        assert observed[j] == required
    matrix = [[raw[i][j] for j in support] for i in support]
    assert rank(matrix) == len(support)-1
    weight = [F(counts[i])*(2 if i < 4 else 1) for i in support]
    xi = [F(-r if i % 4 < 2 else l) for i in support]
    mode_a = [F(i < 4) for i in support]; mode_s = [F(i >= 4) for i in support]
    constraints = [[F(counts[i]) if i < 4 else F(0) for i in support],
                   [F(counts[i]) if i >= 4 else F(0) for i in support],
                   [w*x for w, x in zip(weight, xi)]]
    assert rank(constraints) == 3
    assert dot(weight, [x*x for x in xi]) == 3*l*r*(l+r)
    assert dot(weight, [x*x for x in mode_a]) == 2*(l+r)
    assert dot(weight, [x*x for x in mode_s]) == l+r
    gamma = [F(1 if i < 4 else -2) for i in support]
    eigenvalue = F(2*(l+r)**2, 3*l*r)
    for vector, value in (([F(1)]*len(support), F(0)), (gamma, F(3)), (xi, eigenvalue)):
        assert [dot(row, vector) for row in matrix] == [value*w*x for w, x in zip(weight, vector)]
    f, g = F(3*a-s, 3*l), F(3*b+s, 3*r)
    delta_full = (-f, 1-f, -g, 1-g)*2
    delta = [delta_full[i] for i in support]
    assert all(dot(row, delta) == 0 for row in constraints)
    basis = nullspace(constraints); assert len(basis[0]) == len(support)-3
    physical = multiply(multiply(transpose(basis), matrix), basis)
    minors = [determinant([row[:k] for row in physical[:k]]) for k in range(1, len(physical)+1)]
    assert all(value > 0 for value in minors)
    rhs = [dot(row, [w*d for w, d in zip(weight, delta)]) for row in transpose(basis)]
    coords = solve(physical, rhs); potential = [dot(row, coords) for row in basis]
    assert [dot(row, potential) for row in matrix] == [w*d for w, d in zip(weight, delta)]
    return {'profile': profile, 'populations': counts, 'present_vertices': support,
            'raw_present_rank': len(support)-1, 'full_eight_rank': rank(raw),
            'physical_dimension': len(support)-3, 'positive_cells': positive_cells,
            'sylvester_minors': list(map(str, minors)), 'potential': list(map(str, potential)),
            'CP_realization_asserted': False, 'illustrative_not_universal_profile_search': True}


def main():
    signal.alarm(540); started = time.monotonic()
    parser = argparse.ArgumentParser(); parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    records, cuts, histogram = presence_certificate()
    representatives = {}
    for l, r in product(range(1, 7), repeat=2):
        if not (2*l > r and 2*r > l):
            continue
        for a, b, s in product(range(l+1), range(r+1), (-1, 1)):
            profile = (l, r, a, b, s); n = populations(profile)
            if min(n) != 0:
                continue
            size = sum(v > 0 for v in n)
            representatives.setdefault(size, profile)
    assert set(representatives) == {4, 6, 7}
    controls = [profile_control(representatives[k]) for k in sorted(representatives)]
    result = {'status': 'PASS_EXACT_BOUNDARY_CONNECTIVITY_AND_PHYSICAL_CONTROLS',
              'presence_patterns': records, 'presence_pattern_count': len(records),
              'nontrivial_unoriented_cuts': cuts, 'presence_histogram': histogram,
              'rational_profile_controls': controls,
              'universal_argument': 'Two-layer component balance and a singleton block; no CP on the boundary.',
              'boundary_physical_dimension': 'N-3, not a fixed five',
              'source_sha256': {str(path.relative_to(ROOT)): sha256(path.read_bytes()).hexdigest()
                                for path in (Path(__file__).resolve(), HERE/'proof.md',
                                             ROOT/'proofs/cp_transport_connectivity.md')},
              'elapsed_seconds': time.monotonic()-started}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+'\n')
    print(json.dumps({k: result[k] for k in ('status', 'presence_pattern_count', 'nontrivial_unoriented_cuts', 'elapsed_seconds')}))


if __name__ == '__main__':
    main()
