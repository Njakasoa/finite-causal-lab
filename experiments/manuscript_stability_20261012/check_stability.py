"""Exact identities and integer construction for manuscript version 0.2.

Python standard library. Universal stability and curvature inequalities are
proved analytically in the manuscript; these finite checks are not their proof.
One complete period checks the arithmetic construction, including its exact
translation rule. No spectral optimizer, floating point or external service.
"""
from collections import Counter, deque
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json
import signal
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
M1, M2, PERIOD, START = 1080, 1800, 2700, 7200
N, R, M = 48, 2880, 1800


def scalar_polynomial(q):
    a, b = 2*q-10, 14*q+20
    return [6*a, 12*b, 0, -20*a, -10*b]


def check_identities():
    # S_q(1+h/q): exact binomial expansion and leading coefficients.
    for q in (6, 7, 97, 7200):
        poly = scalar_polynomial(q)
        expanded = [sum(F(poly[k]*comb(k, j), q**j)
                        for k in range(j, 5)) for j in range(5)]
        assert expanded[0] == 180
        assert expanded[1] == -512+F(40, q)
        assert sum(k*poly[k] for k in range(1, 5)) == -512*q+40
    # These are polynomial identities in q, verified by exact coefficients.
    assert [sum(scalar_polynomial(q)) for q in (0, 1)] == [180, 180]
    assert [sum(k*scalar_polynomial(q)[k] for k in range(1, 5))
            for q in (0, 1)] == [40, -472]
    assert F(180, 512) == F(45, 128)
    c = F(45, 128)
    gamma_ig = c*c/32
    assert gamma_ig == F(2025, 524288)
    scale = -3*c/16
    assert -c*scale/3 == 2*gamma_ig
    assert -F(8, 9)*scale**2 == -gamma_ig
    # Single-cell Hessian at p_v=1/16, h_e=1/16.
    assert -F(2, 9)*F(1, 16)/F(1, 16)**2 == -F(32, 9)
    assert F(1, 9)*F(1, 16)/F(1, 16)**2 == F(16, 9)
    # Exact graph/AM-GM normalization used in the global bound.
    local_gap = F(1, 32*9*128)
    assert local_gap == F(1, 16*16**2*3**2)
    curvature = local_gap*F(1, 4*M*N*(N-1))
    assert curvature == F(1, 64*M*16**2*9*N*(N-1))
    gradient_squared_coefficient = F(4*N*R**2, 9)
    c0 = 64*M*16**2*N**2*(N-1)*R**2
    assert gradient_squared_coefficient/(4*curvature) == c0
    # Discrete secant defects, coefficients in ascending powers of t.
    assert [1, -1-1, 1, 0] == [1, -2, 1, 0]
    assert [0, -1+2, -2, 1] == [0, 1, -2, 1]
    return dict(c=str(c), gamma_ig=str(gamma_ig),
                curvature_gamma=str(curvature), upper_C0=str(c0))


def check_reference_graph():
    layer_counts = Counter()
    degrees = [[[F(0) for _ in range(16)] for _ in range(3)]
               for _ in range(2)]
    graph = [set() for _ in range(N)]
    laplacian = [[F(0) for _ in range(N)] for _ in range(N)]
    for edge in product(range(16), repeat=3):
        layer = sum(i >= 6 for i in edge)
        if layer not in (1, 2):
            continue
        layer_counts[layer] += 1
        weight = F(2, M1) if layer == 1 else F(14, M2)
        assert PERIOD*weight == (5 if layer == 1 else 21)
        vertices = [16*t+i for t, i in enumerate(edge)]
        for t, i in enumerate(edge):
            degrees[layer-1][t][i] += weight
        for a in range(3):
            for b in range(a+1, 3):
                u, v = vertices[a], vertices[b]
                graph[u].add(v)
                graph[v].add(u)
                laplacian[u][u] += weight
                laplacian[v][v] += weight
                laplacian[u][v] -= weight
                laplacian[v][u] -= weight
    assert layer_counts == {1: M1, 2: M2}
    for t in range(3):
        for i in range(16):
            expected = F(2, 9) if i < 6 else F(1, 15)
            assert degrees[0][t][i] == expected
            assert degrees[1][t][i] == 1-expected
    # The incidence graph is precisely the complete tripartite graph.
    for v in range(N):
        assert graph[v] == {w for w in range(N) if w//16 != v//16}
        assert laplacian[v][v] == 2
        assert sum(laplacian[v]) == 0
    visited, queue, tree = {0}, deque([0]), []
    while queue:
        u = queue.popleft()
        for v in sorted(graph[u]):
            if v not in visited:
                visited.add(v)
                queue.append(v)
                tree.append([u, v])
    assert len(visited) == N and len(tree) == N-1
    # L preserves U: check an exact basis e_(t,i)-e_(t,15).
    for t in range(3):
        for i in range(15):
            image = [row[16*t+i]-row[16*t+15] for row in laplacian]
            assert all(sum(image[16*s:16*s+16]) == 0 for s in range(3))
    return dict(layer_sizes=dict(layer_counts), margins_checked=96,
                tangent_basis_checked=45, connected_vertices=N,
                spanning_tree=tree, integer_increment_cells=[5, 21])


def residual_tensor(q):
    a, b = 2*q-10, 14*q+20
    c1, r1 = divmod(a, M1)
    c2, r2 = divmod(b, M2)
    d_l, d_h = q-120*c1-100*c2, q+1-36*c1-120*c2
    assert min(d_l, d_h) >= 0
    assert r1+2*r2 == 30*d_h and r1+r2-10*d_h == 6*d_l
    low_count, high_count = [0]*3, [0]*3
    cells, position = Counter(), 0
    for layer, count in ((1, r1), (2, r2)):
        for _ in range(count):
            high_modes = {(position+j) % 3 for j in range(layer)}
            assert len(high_modes) == layer
            position += layer
            edge = []
            for t in range(3):
                if t in high_modes:
                    edge.append(6+high_count[t] % 10)
                    high_count[t] += 1
                else:
                    edge.append(low_count[t] % 6)
                    low_count[t] += 1
            cells[tuple(edge)] += 1
    assert position == 30*d_h
    return c1, c2, r1, r2, d_l, d_h, cells


def check_integer_period():
    trace = []
    max_residual, max_delta, repaired_rows = 0, F(0), 0
    for q in range(START, START+PERIOD):
        c1, c2, r1, r2, d_l, d_h, cells = residual_tensor(q)
        # Independent reconstruction from the resulting cells.
        residual_degrees = [[[0]*16 for _ in range(3)] for _ in range(2)]
        residual_masses = Counter()
        for edge, count in cells.items():
            layer = sum(i >= 6 for i in edge)
            assert layer in (1, 2) and count > 0
            residual_masses[layer] += count
            for t, i in enumerate(edge):
                residual_degrees[layer-1][t][i] += count
        assert residual_masses[1] == r1 and residual_masses[2] == r2
        assert r1+r2 < R
        assert 7200*c1 >= q and 7200*c2 >= q
        for t in range(3):
            deltas = []
            for i in range(16):
                low = i < 6
                lower = (120 if low else 36)*c1+residual_degrees[0][t][i]
                upper = (100 if low else 120)*c2+residual_degrees[1][t][i]
                assert lower+upper == q+(not low)
                reference = F(2*q-10, 9) if low else F(q-5, 15)
                delta = lower-reference
                assert abs(delta) <= r1+r2
                max_delta = max(max_delta, abs(delta))
                deltas.append(delta)
            assert sum(deltas) == 0
        # q -> q+2700 increases the floors by exactly H0=(5,21).
        assert divmod(2*(q+PERIOD)-10, M1) == (c1+5, r1)
        assert divmod(14*(q+PERIOD)+20, M2) == (c2+21, r2)
        assert 120*5+100*21 == PERIOD
        assert 36*5+120*21 == PERIOD
        payload = [[list(edge), count] for edge, count in sorted(cells.items())]
        digest = sha256(json.dumps(payload, separators=(',', ':')).encode()).hexdigest()
        trace.append(dict(q=q, residue=q % PERIOD, floors=[c1, c2],
                          residual_masses=[r1, r2], deficits=[d_l, d_h],
                          residual_tensor_sha256=digest))
        max_residual = max(max_residual, r1+r2)
        repaired_rows += r1+r2
    assert len({item['residue'] for item in trace}) == PERIOD
    (HERE/'construction_period.json').write_text(
        json.dumps(trace, indent=2, ensure_ascii=False)+'\n')
    return dict(start=START, end=START+PERIOD-1, residues_checked=PERIOD,
                repaired_rows=repaired_rows, max_residual_mass=max_residual,
                max_abs_centered_degree=str(max_delta),
                exact_period_translation=True,
                trace_sha256=sha256((HERE/'construction_period.json').read_bytes()).hexdigest())


def main():
    signal.alarm(540)
    started = time.monotonic()
    report = dict(status='PASS_EXACT_IDENTITIES_AND_INTEGER_CONSTRUCTION',
                  arithmetic='Python integers and fractions.Fraction',
                  constants=check_identities(), graph=check_reference_graph(),
                  integer_construction=check_integer_period(),
                  universal_inequalities='Analytical proofs in main.tex; not proved by this finite check.',
                  formal_proof_compilation=False)
    report['elapsed_seconds'] = time.monotonic()-started
    report['checker_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
    (HERE/'stability_verification.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: value for key, value in report.items() if key != 'graph'}, indent=2))


if __name__ == '__main__':
    main()
