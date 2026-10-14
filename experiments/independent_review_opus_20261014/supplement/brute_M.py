"""Independent numerical brute force of M(n,m,T) = min over integer tensors
(schedules) of the multilinear l_T norm.  Floating-point DISCOVERY only (not a
proof): the inner max uses alternating power iteration with several starts.
Symmetry breaking: label order is free, so mode-0 word is a non-decreasing
restricted-growth string; other modes are restricted-growth strings (state
relabelling per mode).  Every orbit has a representative in this family.
Usage: python3 brute_M.py n m T
"""
import sys, math, random, itertools
from collections import Counter

def rgs(n, m, sorted_only=False):
    out = []
    def rec(prefix, mx):
        if len(prefix) == n:
            out.append(tuple(prefix)); return
        choices = range(0, min(mx + 2, m)) if not sorted_only else (
            [prefix[-1]] + ([prefix[-1] + 1] if prefix[-1] + 1 < m else []) if prefix else [0])
        for v in choices:
            rec(prefix + [v], max(mx, v))
    rec([], -1)
    return out

def norm(cells, m, T, starts=4, iters=3000, tol=1e-15, seed=1):
    rnd = random.Random(seed)
    best = 0.0; bestx = None
    for s in range(starts):
        if s == 0:
            x = [[m ** (-1.0 / T)] * m for _ in range(T)]
        else:
            x = []
            for t in range(T):
                v = [rnd.random() + 1e-3 for _ in range(m)]
                nv = sum(a ** T for a in v) ** (1.0 / T)
                x.append([a / nv for a in v])
        val = -1.0
        for it in range(iters):
            for t in range(T):
                g = [0.0] * m
                for c, a in cells:
                    p = a
                    for u in range(T):
                        if u != t:
                            p *= x[u][c[u]]
                    g[c[t]] += p
                y = [gi ** (1.0 / (T - 1)) for gi in g]
                ny = sum(a ** T for a in y) ** (1.0 / T)
                if ny == 0:
                    break
                x[t] = [a / ny for a in y]
                newval = sum(gi * xi for gi, xi in zip(g, x[t]))
            if abs(newval - val) < tol:
                val = newval; break
            val = newval
        if val > best:
            best = val; bestx = [list(v) for v in x]
    return best, bestx

def brute(n, m, T):
    first = rgs(n, m, sorted_only=True)
    others = rgs(n, m)
    seen = {}
    best = None; arg = []
    for w0 in first:
        for rest in itertools.product(others, repeat=T - 1):
            words = [tuple([w0[i]] + [r[i] for r in rest]) for i in range(n)]
            key = tuple(sorted(words))
            if key in seen:
                continue
            cells = list(Counter(words).items())
            v, _ = norm(cells, m, T)
            seen[key] = v
            if best is None or v < best - 1e-10:
                best = v; arg = [key]
            elif abs(v - best) <= 1e-10:
                arg.append(key)
    return best, arg, len(seen)

if __name__ == '__main__':
    n, m, T = map(int, sys.argv[1:4])
    best, arg, cnt = brute(n, m, T)
    print(f"n={n} m={m} T={T} distinct_tensors={cnt} M~={best:.12f} success~={best**(-T):.12f}")
    print("one minimizer (sorted words):", arg[0], " #ties(raw keys):", len(arg))
