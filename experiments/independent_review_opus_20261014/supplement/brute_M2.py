"""Brute force of M(n,m,T) with early pruning (floating-point DISCOVERY, not proof).
mode 'comp': enumerate ALL nonnegative integer tensors of mass n on [m]^T
(compositions), feasible for small m^T.  mode 'rgs': label-schedule enumeration
with symmetry breaking (see brute_M.py).  Any iterate x of the alternating
power method gives a valid LOWER bound of the norm, so a tensor is pruned as
soon as an iterate exceeds the incumbent + 1e-9.
Usage: python3 brute_M2.py n m T [comp|rgs]
"""
import sys, itertools, random
from collections import Counter

def compositions(n, k):
    # all k-tuples of nonnegative ints summing to n
    for bars in itertools.combinations(range(n + k - 1), k - 1):
        prev = -1; out = []
        for b in bars:
            out.append(b - prev - 1); prev = b
        out.append(n + k - 1 - prev - 1)
        yield out

def norm_lb(cells, m, T, bound=None, iters=4000, tol=1e-14, starts=3, seed=7):
    rnd = random.Random(seed); best = 0.0
    for s in range(starts):
        if s == 0:
            x = [[m ** (-1.0 / T)] * m for _ in range(T)]
        else:
            x = []
            for t in range(T):
                v = [rnd.random() + 1e-3 for _ in range(m)]
                nv = sum(a ** T for a in v) ** (1.0 / T); x.append([a / nv for a in v])
        val = -1.0
        for it in range(iters):
            for t in range(T):
                g = [0.0] * m
                for c, a in cells:
                    p = a
                    for u in range(T):
                        if u != t: p *= x[u][c[u]]
                    g[c[t]] += p
                y = [gi ** (1.0 / (T - 1)) for gi in g]
                ny = sum(a ** T for a in y) ** (1.0 / T)
                x[t] = [a / ny for a in y]
                newval = sum(gi * xi for gi, xi in zip(g, x[t]))
                if bound is not None and newval > bound:
                    return newval, True
            if abs(newval - val) < tol:
                val = newval; break
            val = newval
        best = max(best, val)
    return best, False

def run(n, m, T, mode):
    allcells = list(itertools.product(range(m), repeat=T))
    best = None; arg = None; ev = 0
    if mode == 'comp':
        gen = (([(c, a) for c, a in zip(allcells, comp) if a]) for comp in compositions(n, len(allcells)))
    else:
        from brute_M import rgs
        first = rgs(n, m, sorted_only=True); others = rgs(n, m); seen = set()
        def g():
            for w0 in first:
                for rest in itertools.product(others, repeat=T - 1):
                    words = [tuple([w0[i]] + [r[i] for r in rest]) for i in range(n)]
                    key = tuple(sorted(words))
                    if key in seen: continue
                    seen.add(key)
                    yield list(Counter(words).items())
        gen = g()
    ties = 0
    for cells in gen:
        ev += 1
        v, pruned = norm_lb(cells, m, T, None if best is None else best + 1e-9)
        if pruned: continue
        if best is None or v < best - 1e-9:
            best, arg, ties = v, cells, 1
        else:
            ties += 1
    return best, arg, ev, ties

if __name__ == '__main__':
    n, m, T = map(int, sys.argv[1:4]); mode = sys.argv[4] if len(sys.argv) > 4 else 'comp'
    best, arg, ev, ties = run(n, m, T, mode)
    print(f"n={n} m={m} T={T} mode={mode} tensors={ev} M~={best:.12f} success~={best**(-T):.12f} ties~{ties}")
    print("  minimizer:", sorted(arg))
