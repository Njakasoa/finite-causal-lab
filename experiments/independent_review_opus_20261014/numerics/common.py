"""Independent numerical library (standard library only).

Written from scratch for the independent review of manuscripts/lab_review/main_v0_1.tex.
No code from the authors is imported or reused.

Contents
--------
* multilinear l_T norm of a nonnegative tensor A in N^{[m]^T}:
    ||A||_T = max sum_c A_c prod_t x_t(c_t),  x_t >= 0, sum_j x_t(j)^T = 1.
  - lower bound: alternating block maximisation (closed-form block update,
    x_t ∝ g^{1/(T-1)}), monotone ascent, multi-start;
  - upper bound: weighted AM-GM certificate
        ||A||_T <= (1/T) sum_t max_j F_{t,j}(y) / y_t(j)^{T-1}
    valid for ANY strictly positive y (proof in REPORT.md);
* exhaustive enumeration of integer tensors of mass n with box pruning;
* relaxed value lambda_q (float and Decimal).
"""
import itertools
import math
import random
from decimal import Decimal, getcontext


# ---------------------------------------------------------------- norm
def _grad_block(cells, x, t, m, T):
    g = [0.0] * m
    for c, w in cells:
        p = w
        for u in range(T):
            if u != t:
                p *= x[u][c[u]]
                if p == 0.0:
                    break
        g[c[t]] += p
    return g


def ascent(cells, m, T, x, tol=1e-15, maxit=20000, stop_above=None):
    """Alternating maximisation from start x (modified in place). Returns value."""
    e = 1.0 / (T - 1)
    val = -1.0
    for it in range(maxit):
        old = val
        for t in range(T):
            g = _grad_block(cells, x, t, m, T)
            s = sum(gj ** (T * e) for gj in g)
            if s <= 0.0:
                return 0.0
            nrm = s ** (1.0 / T)
            x[t] = [gj ** e / nrm for gj in g]
            val = s ** ((T - 1.0) / T)
        if stop_above is not None and val > stop_above:
            return val
        if val - old <= tol * max(1.0, val):
            break
    return val


def upper_cert(cells, m, T, y, floor=0.0):
    """AM-GM certificate: (1/T) sum_t max_j F_{t,j}(y)/y_t(j)^{T-1}, y>0 required.
    Indices with zero marginal in mode t contribute F=0 and are skipped."""
    yy = [[max(v, floor) for v in row] for row in y]
    tot = 0.0
    for t in range(T):
        g = _grad_block(cells, yy, t, m, T)
        best = 0.0
        for j in range(m):
            if g[j] == 0.0:
                continue
            if yy[t][j] <= 0.0:
                return math.inf
            best = max(best, g[j] / yy[t][j] ** (T - 1))
        tot += best
    return tot / T


def norm_bounds(cells, m, T, starts=6, rng=None, stop_above=None, maxit=20000):
    """Return (lo, hi, x_best). lo is a value attained (true lower bound up to
    rounding); hi is an AM-GM certificate (true upper bound up to rounding).
    If stop_above is given and lo exceeds it, return early (hi = inf)."""
    rng = rng or random.Random(12345)
    lo = -1.0
    xbest = None
    starts_list = [[[m ** (-1.0 / T)] * m for _ in range(T)]]
    for _ in range(starts - 1):
        xs = []
        for t in range(T):
            v = [rng.random() + 1e-3 for _ in range(m)]
            s = sum(a ** T for a in v) ** (1.0 / T)
            xs.append([a / s for a in v])
        starts_list.append(xs)
    for x in starts_list:
        v = ascent(cells, m, T, x, maxit=maxit, stop_above=stop_above)
        if v > lo:
            lo, xbest = v, [row[:] for row in x]
        if stop_above is not None and lo > stop_above:
            return lo, math.inf, xbest
    hi = math.inf
    for fl in (0.0, 1e-12, 1e-9, 1e-6, 1e-4):
        hi = min(hi, upper_cert(cells, m, T, xbest, floor=fl))
    return lo, hi, xbest


def spectral_norm_T2(mat, m, iters=200000, tol=1e-16):
    """T=2: largest singular value of nonnegative m x m matrix by power iteration
    on A^T A from a positive start (Perron); returns (lo, hi) with
    lo = ||A v||/||v||, hi = Collatz-Wielandt bound on sqrt(rho(A^T A))."""
    B = [[sum(mat[k][i] * mat[k][j] for k in range(m)) for j in range(m)] for i in range(m)]
    v = [1.0] * m
    rq = 0.0
    for _ in range(iters):
        w = [sum(B[i][j] * v[j] for j in range(m)) for i in range(m)]
        s = math.sqrt(sum(a * a for a in w))
        if s == 0:
            return 0.0, 0.0
        w = [a / s for a in w]
        num = sum(w[i] * sum(B[i][j] * w[j] for j in range(m)) for i in range(m))
        if abs(num - rq) <= tol * max(1, num):
            rq = num
            v = w
            break
        rq = num
        v = w
    lo = math.sqrt(max(rq, 0.0))
    # Collatz-Wielandt upper bound for rho(B) with positive vector v (+ floor)
    vv = [max(a, 1e-300) for a in v]
    cw = 0.0
    for i in range(m):
        bi = sum(B[i][j] * vv[j] for j in range(m))
        if bi == 0 and all(B[i][j] == 0 for j in range(m)):
            continue
        cw = max(cw, bi / vv[i])
    return lo, math.sqrt(cw)


# ----------------------------------------------------------- relaxation
def gh_data(n, m, T):
    q, r = divmod(n, m)
    k = (T * r * (q + 1)) // n
    b = T * r * (q + 1) - n * k
    a = n - b
    ell = m - r
    return q, r, k, a, b, ell


def lambda_float(n, m, T):
    q, r, k, a, b, ell = gh_data(n, m, T)
    if r == 0:
        return float(q), 1.0

    def h(z):
        return (a * k + b * (k + 1) * z) * (ell + r * z ** T) - r * T * z ** T * (a + b * z)

    lo, hi = 1e-12, 1.0
    while h(hi) > 0:
        hi *= 2
    for _ in range(300):
        mid = (lo + hi) / 2
        if h(mid) > 0:
            lo = mid
        else:
            hi = mid
    z = (lo + hi) / 2
    f = lambda z: (a * z ** k + b * z ** (k + 1)) / (ell + r * z ** T)
    # safety: also scan a grid to make sure the root is the global max
    best = f(z)
    for i in range(1, 4000):
        zz = i / 400.0
        if f(zz) > best + 1e-12:
            raise RuntimeError("lambda: stationary root is not the global max")
    return best, z


def criterion(n, m, T):
    q, r, k, a, b, ell = gh_data(n, m, T)
    return (k * a) % (T * r) == 0 and ((T - k) * a) % (T * (m - r)) == 0


# ---------------------------------------------------------- enumeration
def all_subsets_containing(m, j, maxsize):
    out = []
    others = [i for i in range(m) if i != j]
    for s in range(0, maxsize):
        for comb in itertools.combinations(others, s):
            out.append(tuple(sorted((j,) + comb)))
    return out


class Enumerator:
    """Enumerate multisets of n words in [m]^T containing the all-zero word
    (valid symmetry break: relabel symbols per mode), pruning with box lower
    bounds  count(S_1 x...x S_T) / prod |S_t|^{1/T} <= ||A||_T."""

    def __init__(self, n, m, T, maxsub=None):
        self.n, self.m, self.T = n, m, T
        self.words = list(itertools.product(range(m), repeat=T))
        self.W = len(self.words)
        maxsub = maxsub or m
        subs = {}
        box_index = {}
        self.box_norm = []
        self.word_boxes = []
        for w in self.words:
            per_mode = [all_subsets_containing(m, w[t], maxsub) for t in range(T)]
            lst = []
            for combo in itertools.product(*per_mode):
                if combo not in box_index:
                    box_index[combo] = len(self.box_norm)
                    nrm = 1.0
                    for S in combo:
                        nrm *= len(S) ** (1.0 / T)
                    self.box_norm.append(nrm)
                lst.append(box_index[combo])
            self.word_boxes.append(lst)
        self.nb = len(self.box_norm)

    def run(self, U_init, process, report_every=None):
        """process(counts_multiset_as_list_of_word_indices) -> new U or None."""
        n, W = self.n, self.W
        box_cnt = [0] * self.nb
        self.U = U_init
        self.caps = [math.floor(self.U * nb * (1 + 1e-12)) for nb in self.box_norm]
        seq = []
        self.nodes = 0
        self.leaves = 0

        def set_U(U):
            self.U = U
            self.caps = [math.floor(U * nb * (1 + 1e-12)) for nb in self.box_norm]

        def rec(start):
            self.nodes += 1
            if len(seq) == n:
                self.leaves += 1
                newU = process(seq)
                if newU is not None and newU < self.U:
                    set_U(newU)
                return
            for w in range(start, W if seq else 1):
                boxes = self.word_boxes[w]
                ok = True
                caps = self.caps
                for bi in boxes:
                    box_cnt[bi] += 1
                    if box_cnt[bi] > caps[bi]:
                        ok = False
                if ok:
                    seq.append(w)
                    rec(w)
                    seq.pop()
                for bi in boxes:
                    box_cnt[bi] -= 1

        rec(0)
        return self.U


def seq_to_cells(seq, words):
    cnt = {}
    for w in seq:
        cnt[w] = cnt.get(w, 0) + 1
    return [(words[w], float(c)) for w, c in cnt.items()]


def min_norm(n, m, T, U_init=None, starts=6, verbose=False, maxsub=None, keep_top=5):
    """Exhaustive (pruned) computation of M(n,m,T).
    Returns dict with bracket [M_lo, M_hi], best tensor, counts."""
    en = Enumerator(n, m, T, maxsub=maxsub)
    words = en.words
    rng = random.Random(2026)
    state = {"best_hi": math.inf, "best": None, "min_lo_remaining": math.inf,
             "evaluated": 0, "discarded": 0, "cands": []}
    if U_init is None:
        U_init = float(n)  # trivial: ||A|| <= n (all mass in one cell gives n)

    def process(seq):
        cells = seq_to_cells(seq, words)
        state["evaluated"] += 1
        stop = state["best_hi"] * (1 + 1e-12) if state["best_hi"] < math.inf else None
        lo, hi, _ = norm_bounds(cells, m, T, starts=starts, rng=rng, stop_above=stop)
        if stop is not None and lo > stop:
            state["discarded"] += 1
            return None
        # candidate not excluded: record
        state["min_lo_remaining"] = min(state["min_lo_remaining"], lo)
        state["cands"].append((lo, hi, tuple(sorted(seq))))
        if hi < state["best_hi"]:
            state["best_hi"] = hi
            state["best"] = (lo, hi, tuple(sorted(seq)))
            return hi * (1 + 1e-9)
        return None

    en.run(U_init, process)
    # everything excluded either by box pruning (lower bound > U >= best_hi at that
    # time... U only decreases, and U >= final best_hi) or by ascent lo > best_hi.
    # Remaining candidates whose lo > final best_hi are also excluded.
    bh = state["best_hi"]
    rem = [c for c in state["cands"] if c[0] <= bh * (1 + 1e-12)]
    M_lo = min(c[0] for c in rem)
    rem.sort()
    return {
        "n": n, "m": m, "T": T,
        "M_lo": M_lo, "M_hi": bh,
        "best_seq": state["best"][2],
        "best_cells": sorted((words[w], c) for w, c in
                             {w: state["best"][2].count(w) for w in set(state["best"][2])}.items()),
        "nodes": en.nodes, "leaves": en.leaves, "evaluated": state["evaluated"],
        "near_optimal": [(c[0], c[1], [words[w] for w in c[2]]) for c in rem[:keep_top]],
    }


# ------------------------------------------------------------- Decimal
def dec_lambda(q, m, T, r, prec=80):
    """High-precision lambda_q and z_q with Decimal (n = m q + r)."""
    getcontext().prec = prec
    n = m * q + r
    k = (T * r * (q + 1)) // n
    b = T * r * (q + 1) - n * k
    a = n - b
    ell = m - r
    A, B, L, R = Decimal(a), Decimal(b), Decimal(ell), Decimal(r)

    def h(z):
        zT = z ** T
        return (A * k + B * (k + 1) * z) * (L + R * zT) - R * T * zT * (A + B * z)

    lo, hi = Decimal("1e-30"), Decimal(1)
    while h(hi) > 0:
        hi *= 2
    for _ in range(prec * 4):
        mid = (lo + hi) / 2
        if h(mid) > 0:
            lo = mid
        else:
            hi = mid
    z = (lo + hi) / 2
    lam = (A * z ** k + B * z ** (k + 1)) / (L + R * z ** T)
    return lam, z, k
