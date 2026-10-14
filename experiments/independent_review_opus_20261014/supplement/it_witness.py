"""Exact (Fraction) check of the IT boundary witness, Appendix N lines 4513-4535:
m=3r, T=3, k=1, h=0.  Labeled coupling built from W_ii=r-a_i, W_ij=r-a_k,
uniform within categories; checks unit margins, layer-1 support, mass m,
per-mode centred charges in {-2/3,1/3}, |delta|^2=2r, L_B delta = 3 delta,
energy delta^T L^+ delta = 2r/3 and C = c^2/(2m) E = 1/81 (c=g/V=1/3)."""
from fractions import Fraction as Fr
from itertools import product

def check(r, a):
    m = 3 * r; T = 3; assert sum(a) == 2 * r and all(0 <= x <= r for x in a)
    # categories per mode t: indices 0..m-1; high = first r
    cat = {}
    for t in range(T):
        hu = list(range(0, r - a[t])); hm = list(range(r - a[t], r))
        lu = list(range(r, r + a[t])); lm = list(range(r + a[t], m))
        cat[t] = {'HU': hu, 'HM': hm, 'LU': lu, 'LM': lm}
    delta = {(t, j): (Fr(-2, 3) if (j in cat[t]['HU'] or j in cat[t]['LU']) else Fr(1, 3)) for t in range(T) for j in range(m)}
    W = {}
    for i in range(T):
        for j in range(T):
            kk = 3 - i - j if i != j else None
            W[(i, j)] = Fr(r - a[i]) if i == j else Fr(r - a[kk])
    B = {}
    for (i, j), w in W.items():
        if w == 0: continue
        lists = []
        for t in range(T):
            if t == i: lists.append(cat[t]['HU'] if i == j else cat[t]['HM'])
            elif t == j: lists.append(cat[t]['LU'])
            else: lists.append(cat[t]['LM'])
        cells = list(product(*lists)); assert cells, (i, j)
        for c in cells: B[c] = B.get(c, 0) + w / len(cells)
    deg = {(t, j): Fr(0) for t in range(T) for j in range(m)}
    for c, w in B.items():
        assert sum(1 for t in range(T) if c[t] < r) == 1  # layer 1
        for t in range(T): deg[(t, c[t])] += w
    assert all(v == 1 for v in deg.values()), 'margins'
    assert sum(B.values()) == m
    for t in range(T): assert sum(delta[(t, j)] for j in range(m)) == 0
    for c in B: assert sum(delta[(t, c[t])] for t in range(T)) == 0
    # L_B delta
    Ld = {v: Fr(0) for v in deg}
    for c, w in B.items():
        for u in range(T):
            for v in range(T):
                if u != v: Ld[(u, c[u])] += w * (delta[(u, c[u])] - delta[(v, c[v])])
    assert all(Ld[v] == 3 * delta[v] for v in Ld)
    N = sum(d * d for d in delta.values()); E = N / 3
    p = Fr(r, m); g = T * p * (1 - p); V = T * T * p * (1 - p) - 0
    c = g / V
    return N, E, c * c / (2 * m) * E, len(W)

for r, a in [(1, (1, 1, 0)), (2, (1, 1, 2)), (3, (2, 2, 2)), (4, (3, 3, 2)), (5, (3, 3, 4))]:
    N, E, C, nt = check(r, a)
    print(f"r={r} m={3*r} a={a}: |delta|^2={N} (2r={2*r}), E={E} (2r/3), C={C}")
