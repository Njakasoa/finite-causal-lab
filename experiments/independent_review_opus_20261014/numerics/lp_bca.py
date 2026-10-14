"""Block-coordinate ascent with exact LP block updates (own dense simplex, floats).

Diagonal masses mu_i of an m-state emitter are multilinear in the blocks
  mu0 (initial law), M_1..M_{T-1} (M_t^i[s,s'] = K_t(i,s'|s)), e (e^i[s] = K_T(i|s)),
and for the fixed-latent class in the blocks w, p_1..p_T (p_t^i[j]).
Rows are allowed to be SUB-stochastic: missing mass is emitted as an off-diagonal
symbol (or one outside every constant word), which never helps the diagonal, so the
optimum is unchanged. With all other blocks fixed, maximising
  sum_i min(mu_i, p_i)   or   min_i mu_i
over one block is an LP. Floating evidence; returned points are feasible.
"""
import math
import random


def simplex_max(c, A, b, eps=1e-12, maxit=5000):
    """max c.x s.t. A x <= b, x >= 0, with b >= 0 (slack basis feasible). Bland's rule."""
    mrows, ncols = len(A), len(c)
    # tableau rows: [A | I | b]
    tab = [A[i][:] + [1.0 if j == i else 0.0 for j in range(mrows)] + [b[i]] for i in range(mrows)]
    obj = [-x for x in c] + [0.0] * mrows + [0.0]
    basis = [ncols + i for i in range(mrows)]
    W = ncols + mrows
    for _ in range(maxit):
        piv_col = -1
        for j in range(W):
            if obj[j] < -eps:
                piv_col = j
                break
        if piv_col < 0:
            break
        piv_row, best = -1, math.inf
        for i in range(mrows):
            a = tab[i][piv_col]
            if a > eps:
                ratio = tab[i][W] / a
                if ratio < best - 1e-15 or (abs(ratio - best) <= 1e-15 and basis[i] < basis[piv_row]):
                    best, piv_row = ratio, i
        if piv_row < 0:
            raise RuntimeError("unbounded LP")
        pv = tab[piv_row][piv_col]
        rowp = [x / pv for x in tab[piv_row]]
        tab[piv_row] = rowp
        for i in range(mrows):
            if i != piv_row:
                f = tab[i][piv_col]
                if f != 0.0:
                    tab[i] = [x - f * y for x, y in zip(tab[i], rowp)]
        f = obj[piv_col]
        obj = [x - f * y for x, y in zip(obj, rowp)]
        basis[piv_row] = piv_col
    x = [0.0] * W
    for i in range(mrows):
        x[basis[i]] = max(0.0, tab[i][W])
    return x[:ncols], obj[W]


class Model:
    """kind_class: 'dynamic' or 'fixed'."""

    def __init__(self, n, m, T, cls):
        self.n, self.m, self.T, self.cls = n, m, T, cls

    def random_point(self, rng):
        n, m, T = self.n, self.m, self.T
        def rnd(k):
            w = [rng.random() ** 2 for _ in range(k)]
            s = sum(w)
            return [a / s for a in w]
        if self.cls == "dynamic":
            mu0 = rnd(m)
            Ms = []
            for t in range(T - 1):
                M = [[[0.0] * m for _ in range(m)] for _ in range(n)]
                for s in range(m):
                    r = rnd(n * m)
                    for i in range(n):
                        for s2 in range(m):
                            M[i][s][s2] = r[i * m + s2]
                Ms.append(M)
            e = [[0.0] * m for _ in range(n)]
            for s in range(m):
                r = rnd(n)
                for i in range(n):
                    e[i][s] = r[i]
            return {"mu0": mu0, "M": Ms, "e": e}
        else:
            w = rnd(m)
            P = []
            for t in range(T):
                Pt = [[0.0] * m for _ in range(n)]
                for j in range(m):
                    r = rnd(n)
                    for i in range(n):
                        Pt[i][j] = r[i]
                P.append(Pt)
            return {"w": w, "P": P}

    def mus(self, X):
        n, m, T = self.n, self.m, self.T
        out = []
        if self.cls == "dynamic":
            for i in range(n):
                a = X["mu0"][:]
                for t in range(T - 1):
                    M = X["M"][t][i]
                    a = [sum(a[s] * M[s][s2] for s in range(m)) for s2 in range(m)]
                out.append(sum(a[s] * X["e"][i][s] for s in range(m)))
        else:
            for i in range(n):
                out.append(sum(X["w"][j] * math.prod(X["P"][t][i][j] for t in range(T)) for j in range(m)))
        return out

    def blocks(self):
        if self.cls == "dynamic":
            return ["mu0"] + [("M", t) for t in range(self.T - 1)] + ["e"]
        return ["w"] + [("P", t) for t in range(self.T)]

    def block_lp(self, X, blk):
        """returns (vars list of (setter), coef[i][k], groups list of var-index lists)."""
        n, m, T = self.n, self.m, self.T
        coef = [[] for _ in range(n)]
        setters = []
        groups = []
        if self.cls == "dynamic":
            # forward and backward vectors per label
            fw = []  # fw[i][t] = mu0 M_1..M_t  (t=0..T-1)
            bw = []  # bw[i][t] = M_{t+1}..M_{T-1} e  (vector), t=0..T-1
            for i in range(n):
                a = X["mu0"][:]
                f = [a]
                for t in range(T - 1):
                    M = X["M"][t][i]
                    a = [sum(a[s] * M[s][s2] for s in range(m)) for s2 in range(m)]
                    f.append(a)
                fw.append(f)
                bb = [X["e"][i][s] for s in range(m)]
                bl = [None] * T
                bl[T - 1] = bb
                for t in range(T - 2, -1, -1):
                    M = X["M"][t][i]
                    bb = [sum(M[s][s2] * bb[s2] for s2 in range(m)) for s in range(m)]
                    bl[t] = bb
                bw.append(bl)
            if blk == "mu0":
                for s in range(m):
                    setters.append(("mu0", s))
                    for i in range(n):
                        coef[i].append(bw[i][0][s])
                groups.append(list(range(m)))
            elif blk == "e":
                for s in range(m):
                    g = []
                    for i in range(n):
                        g.append(len(setters))
                        setters.append(("e", i, s))
                        for i2 in range(n):
                            coef[i2].append(fw[i][T - 1][s] if i2 == i else 0.0)
                    groups.append(g)
            else:
                t = blk[1]
                for s in range(m):
                    g = []
                    for i in range(n):
                        for s2 in range(m):
                            g.append(len(setters))
                            setters.append(("M", t, i, s, s2))
                            val = fw[i][t][s] * bw[i][t + 1][s2]
                            for i2 in range(n):
                                coef[i2].append(val if i2 == i else 0.0)
                    groups.append(g)
        else:
            if blk == "w":
                for j in range(m):
                    setters.append(("w", j))
                    for i in range(n):
                        coef[i].append(math.prod(X["P"][t][i][j] for t in range(T)))
                groups.append(list(range(m)))
            else:
                t = blk[1]
                for j in range(m):
                    g = []
                    for i in range(n):
                        g.append(len(setters))
                        setters.append(("P", t, i, j))
                        val = X["w"][j] * math.prod(X["P"][u][i][j] for u in range(T) if u != t)
                        for i2 in range(n):
                            coef[i2].append(val if i2 == i else 0.0)
                    groups.append(g)
        return setters, coef, groups

    def set_block(self, X, setters, x):
        for st, v in zip(setters, x):
            if st[0] == "mu0":
                X["mu0"][st[1]] = v
            elif st[0] == "e":
                X["e"][st[1]][st[2]] = v
            elif st[0] == "M":
                X["M"][st[1]][st[2]][st[3]][st[4]] = v
            elif st[0] == "w":
                X["w"][st[1]] = v
            else:
                X["P"][st[1]][st[2]][st[3]] = v


def value(mus, kind, p):
    if kind == "overlap":
        return sum(min(a, b) for a, b in zip(mus, p))
    return min(mus)


def solve_block(model, X, blk, kind, p):
    n = model.n
    setters, coef, groups = model.block_lp(X, blk)
    K = len(setters)
    # scale coefficients to avoid tiny numbers
    sc = max(max(abs(v) for v in row) if row else 0 for row in coef) or 1.0
    A, b = [], []
    if kind == "overlap":
        # vars: x (K), w_i (n); max sum w; w_i - coef_i.x <= 0; w_i <= p_i; groups <= 1
        c = [0.0] * K + [1.0] * n
        for i in range(n):
            A.append([-coef[i][k] / sc for k in range(K)] + [1.0 / sc if j == i else 0.0 for j in range(n)])
            b.append(0.0)
            A.append([0.0] * K + [1.0 if j == i else 0.0 for j in range(n)])
            b.append(p[i])
    else:
        c = [0.0] * K + [1.0]
        for i in range(n):
            A.append([-coef[i][k] / sc for k in range(K)] + [1.0 / sc])
            b.append(0.0)
        n_ = 1
    for g in groups:
        A.append([1.0 if k in g else 0.0 for k in range(K)] + [0.0] * (n if kind == "overlap" else 1))
        b.append(1.0)
    x, _ = simplex_max(c, A, b)
    old = [None]
    return setters, x[:K]


def bca(model, kind, p=None, restarts=20, sweeps=60, hops=40, seed=0, hop_scale=0.15):
    rng = random.Random(seed)
    best_val, best_X = -1.0, None
    import copy
    for rs in range(restarts):
        X = model.random_point(rng)
        cur = value(model.mus(X), kind, p)

        def sweep(X, cur):
            for _ in range(sweeps):
                improved = False
                blks = model.blocks()
                rng.shuffle(blks)
                for blk in blks:
                    Y = copy.deepcopy(X)
                    try:
                        setters, x = solve_block(model, Y, blk, kind, p)
                    except RuntimeError:
                        continue  # numerically degenerate LP: skip this block update
                    model.set_block(Y, setters, x)
                    v = value(model.mus(Y), kind, p)
                    if v > cur + 1e-13:
                        X, cur, improved = Y, v, True
                if not improved:
                    break
            return X, cur

        X, cur = sweep(X, cur)
        for h in range(hops):
            # perturb: mix with a random point
            R = model.random_point(rng)
            lam = hop_scale * rng.random()
            Y = copy.deepcopy(X)
            def mixl(a, b):
                if isinstance(a, list):
                    return [mixl(u, v) for u, v in zip(a, b)]
                return (1 - lam) * a + lam * b
            Y = {k: mixl(X[k], R[k]) for k in X}
            Y, v = sweep(Y, value(model.mus(Y), kind, p))
            if v > cur + 1e-13:
                X, cur = Y, v
        if cur > best_val:
            best_val, best_X = cur, X
    return best_val, best_X
