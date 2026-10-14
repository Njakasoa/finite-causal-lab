#!/usr/bin/env python3
"""NUMERICAL probe (floating point, NOT a proof) of Proposition prop:PB of
supplement_v0_1.tex: for the D6 class q=7 mod 45, compare min_B F(B,delta)
for the canonical profile (marked-high counts (1,1,2)) with other
{-f,1-f}-valued profiles that have the same norm N0=356/45 (marked-high
counts (0,2,2), (0,1,3), (0,0,4)) and with one block-unbalanced profile.

Reduction used: F is jointly convex in (B,delta) and invariant under
relabellings inside a category, so the minimum over B in the polytope P
is attained at a category-invariant B; we therefore optimise over
category-level couplings beta (one variable per category triple) with the
prescribed layer margins.  F(beta) = h^T Q^+ h with
Q = 3 diag(n) - sum_e beta_e a_e a_e^T, h = n*delta.
Interior log-barrier + damped Newton steps restricted to the affine fibre
(the earlier projected-gradient helper is kept but unused).
A float optimiser gives only an approximate upper estimate of the minimum.
"""
import math, sys
from fractions import Fraction as Fr
from itertools import product

U = {(False, 1): 2 / 9, (False, 2): 7 / 9, (True, 1): 1 / 15, (True, 2): 14 / 15}

def setup(modes):
    # modes: list of 3 lists of (is_high, charge, pop)
    cats = [(t, i) for t in range(3) for i in range(len(modes[t]))]
    cidx = {c: k for k, c in enumerate(cats)}
    triples = []
    for e in product(*[range(len(modes[t])) for t in range(3)]):
        L = sum(modes[t][e[t]][0] for t in range(3))
        if L in (1, 2) and all(modes[t][e[t]][2] > 0 for t in range(3)):
            triples.append((e, L))
    # constraints
    rows, rhs = [], []
    for t in range(3):
        for i, (hi, ch, pop) in enumerate(modes[t]):
            for L in (1, 2):
                r = [1.0 if (e[t] == i and LL == L) else 0.0 for e, LL in triples]
                rows.append(r); rhs.append(pop * U[(hi, L)])
    # start: aggregated uniform labelled B0
    x0 = []
    for e, L in triples:
        cnt = 1
        for t in range(3):
            cnt *= modes[t][e[t]][2]
        x0.append(cnt * (2 / 1080 if L == 1 else 14 / 1800))
    for r, b in zip(rows, rhs):
        assert abs(sum(a * x for a, x in zip(r, x0)) - b) < 1e-12
    # orthonormal basis of row space
    basis = []
    for r in rows:
        v = r[:]
        for bvec in basis:
            d = sum(a * b for a, b in zip(v, bvec))
            v = [a - d * b for a, b in zip(v, bvec)]
        nv = math.sqrt(sum(a * a for a in v))
        if nv > 1e-9:
            basis.append([a / nv for a in v])
    n = [modes[t][i][2] for (t, i) in cats]
    h = [modes[t][i][2] * modes[t][i][1] for (t, i) in cats]
    return cats, cidx, triples, basis, x0, n, h

def solve(A, b):
    n = len(A)
    M = [A[i][:] + [b[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        pv = M[c][c]
        for r in range(n):
            if r != c:
                f = M[r][c] / pv
                if f:
                    M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def energy(beta, cats, cidx, triples, n, h):
    k = len(cats)
    Q = [[0.0] * k for _ in range(k)]
    for i in range(k):
        Q[i][i] = 3 * n[i]
    for (e, L), be in zip(triples, beta):
        ids = [cidx[(t, e[t])] for t in range(3)]
        for a in ids:
            for b in ids:
                Q[a][b] -= be
    # add J to remove the global-constant kernel (h sums to 0)
    Qj = [[Q[i][j] + 1.0 for j in range(k)] for i in range(k)]
    y = solve(Qj, h)
    F = sum(a * b for a, b in zip(h, y))
    s2 = []
    for (e, L) in triples:
        s = sum(y[cidx[(t, e[t])]] for t in range(3))
        s2.append(s * s)
    return F, s2

def project(g, basis):
    for bvec in basis:
        d = sum(a * b for a, b in zip(g, bvec))
        g = [a - d * b for a, b in zip(g, bvec)]
    return g

def inv_matrix(A):
    n = len(A)
    cols = []
    for j in range(n):
        e = [0.0] * n; e[j] = 1.0
        cols.append(solve(A, e))
    return [[cols[j][i] for j in range(n)] for i in range(n)]

def null_basis(basis, dim):
    Z = []
    for j in range(dim):
        v = [0.0] * dim; v[j] = 1.0
        for b in basis + Z:
            d = sum(a * c for a, c in zip(v, b))
            v = [a - d * c for a, c in zip(v, b)]
        nv = math.sqrt(sum(a * a for a in v))
        if nv > 1e-8:
            Z.append([a / nv for a in v])
    return Z

def full_state(beta, cats, cidx, triples, n, h):
    k = len(cats)
    Q = [[0.0] * k for _ in range(k)]
    for i in range(k):
        Q[i][i] = 3 * n[i]
    for (e, L), be in zip(triples, beta):
        ids = [cidx[(t, e[t])] for t in range(3)]
        for a in ids:
            for b in ids:
                Q[a][b] -= be
    Qi = inv_matrix([[Q[i][j] + 1.0 for j in range(k)] for i in range(k)])
    y = [sum(Qi[i][j] * h[j] for j in range(k)) for i in range(k)]
    F = sum(a * b for a, b in zip(h, y))
    s = [sum(y[cidx[(t, e[t])]] for t in range(3)) for (e, L) in triples]
    ids = [[cidx[(t, e[t])] for t in range(3)] for (e, L) in triples]
    m = len(triples)
    H = [[0.0] * m for _ in range(m)]
    for a in range(m):
        for b in range(a, m):
            v = sum(Qi[i][j] for i in ids[a] for j in ids[b])
            H[a][b] = H[b][a] = 2 * s[a] * s[b] * v
    return F, [x * x for x in s], H

def minimise(modes, iters=None):
    cats, cidx, triples, basis, beta, n, h = setup(modes)
    Z = null_basis(basis, len(triples))
    mu = 1e-2
    while mu > 1e-13:
        for _ in range(60):
            F, s2, H = full_state(beta, cats, cidx, triples, n, h)
            g = [a - mu / b for a, b in zip(s2, beta)]
            Hb = [[H[i][j] + (mu / beta[i] ** 2 if i == j else 0.0) for j in range(len(beta))] for i in range(len(beta))]
            zg = [sum(z[i] * g[i] for i in range(len(g))) for z in Z]
            ZHZ = [[sum(Z[a][i] * sum(Hb[i][j] * Z[b][j] for j in range(len(g))) for i in range(len(g))) for b in range(len(Z))] for a in range(len(Z))]
            for a in range(len(ZHZ)):
                ZHZ[a][a] += 1e-13
            try:
                dz = solve(ZHZ, [-x for x in zg])
            except ZeroDivisionError:
                break
            d = [sum(dz[a] * Z[a][i] for a in range(len(Z))) for i in range(len(g))]
            dec = -sum(a * b for a, b in zip(g, d))
            if dec < 1e-16:
                break
            st = 1.0
            obj = F - mu * sum(math.log(b) for b in beta)
            while True:
                nb = [b + st * a for a, b in zip(d, beta)]
                if min(nb) > 0:
                    F2 = full_state(nb, cats, cidx, triples, n, h)[0]
                    if F2 - mu * sum(math.log(b) for b in nb) <= obj - 0.25 * st * dec:
                        break
                st *= 0.5
                if st < 1e-12:
                    break
            if st < 1e-12:
                break
            beta = nb
        mu *= 0.2
    F = full_state(beta, cats, cidx, triples, n, h)[0]
    return F, mu

def profile(mh_counts):
    fL, fH = 4 / 9, 2 / 15
    modes = []
    for mh in mh_counts:
        ml = 4 - mh
        modes.append([c for c in [(False, -fL, 6 - ml), (False, 1 - fL, ml), (True, -fH, 10 - mh), (True, 1 - fH, mh)] if c[2] > 0])
    return modes

if __name__ == '__main__':
    out = []
    E_exact = 3.008137596435652
    cases = [('canonical (1,1,2)', profile((1, 1, 2))),
             ('(0,2,2)', profile((0, 2, 2))),
             ('(0,1,3)', profile((0, 1, 3))),
             ('(0,0,4)', profile((0, 0, 4)))]
    # block-unbalanced variant of the canonical profile: in the first A mode two
    # marked lows (5/9,5/9) replaced by (14/9,-4/9): same sums, norm N0+2
    unb = profile((1, 1, 2))
    unb[0] = [(False, -4 / 9, 4), (False, 5 / 9, 1), (False, 14 / 9, 1), (True, -2 / 15, 9), (True, 13 / 15, 1)]
    cases.append(('canonical with one block unbalanced', unb))
    for name, modes in cases:
        F, mu = minimise(modes)
        s = '%-40s  approx min_B F = %.7f   (E* = %.7f, final barrier mu=%.1e)' % (name, F, E_exact, mu)
        print(s); out.append(s)
    out.append('Floating-point interior-point estimates; they are upper estimates of the true minima, not certificates.')
    with open(__file__.replace('.py', '.out'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')
