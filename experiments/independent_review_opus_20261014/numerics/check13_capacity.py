"""Check 13 (capacity), second method. Interpretation (ours, stated in REPORT.md):
an N-cut transducer emits N+1 symbols; C = min total initial mass such that every one
of the K constant words gets mass >= 1, i.e. C = 1 / max_{normalised machine} min_i mu(i..i).
max-min is found by bisection on a cap c: c is achievable iff
max sum_i min(mu_i, c) = K c (LP block-coordinate ascent, seeded with the balanced
static construction + random points). Feasible points only => numeric C is an UPPER
estimate of the true C. Floating evidence."""
import copy
import math
import random
import sys
import time

from lp_bca import Model, solve_block, value


def static_seed(model, K, m):
    """balanced partition, uniform proposals, state never changes."""
    n, T = model.n, model.T
    qc, rc = divmod(K, m)
    sizes = [qc + 1] * rc + [qc] * (m - rc)
    blocks, i = [], 0
    for s in sizes:
        blocks.append(list(range(i, i + s)))
        i += s
    tot = sum(s ** T for s in sizes)
    w = [s ** T / tot for s in sizes]
    if model.cls == "fixed":
        P = [[[1.0 / sizes[j] if i in blocks[j] else 0.0 for j in range(m)] for i in range(n)] for t in range(T)]
        return {"w": w, "P": P}
    Ms = []
    for t in range(T - 1):
        M = [[[0.0] * m for _ in range(m)] for _ in range(n)]
        for j in range(m):
            for i in blocks[j]:
                M[i][j][j] = 1.0 / sizes[j]
        Ms.append(M)
    e = [[1.0 / sizes[j] if i in blocks[j] else 0.0 for j in range(m)] for i in range(n)]
    return {"mu0": w, "M": Ms, "e": e}


def climb(model, X, p, rng, sweeps=200, hops=40, hop_scale=0.1):
    def sweep(X, cur):
        for _ in range(sweeps):
            improved = False
            blks = model.blocks()
            rng.shuffle(blks)
            for blk in blks:
                Y = copy.deepcopy(X)
                try:
                    setters, x = solve_block(model, Y, blk, "overlap", p)
                except RuntimeError:
                    continue
                model.set_block(Y, setters, x)
                v = value(model.mus(Y), "overlap", p)
                if v > cur + 1e-14:
                    X, cur, improved = Y, v, True
            if not improved:
                break
        return X, cur
    X, cur = sweep(X, value(model.mus(X), "overlap", p))
    for h in range(hops):
        R = model.random_point(rng)
        lam = hop_scale * rng.random()

        def mixl(a, b):
            if isinstance(a, list):
                return [mixl(u, v) for u, v in zip(a, b)]
            return (1 - lam) * a + lam * b
        Y = {k: mixl(X[k], R[k]) for k in X}
        Y, v = sweep(Y, value(model.mus(Y), "overlap", p))
        if v > cur + 1e-14:
            X, cur = Y, v
    return X, cur


def best_maxmin(K, m, T, cls, rng, budget):
    model = Model(K, m, T, cls)
    t0 = time.time()
    X0 = static_seed(model, K, m)
    lo = min(model.mus(X0))       # achievable
    hi = 1.0 / K                  # trivial upper bound on min_i mu_i
    bestX = X0
    for it in range(25):
        if time.time() - t0 > budget:
            break
        c = (lo + hi) / 2
        p = [c] * K
        ok = False
        starts = [copy.deepcopy(bestX)] + [model.random_point(rng) for _ in range(6)]
        for X in starts:
            X, v = climb(model, X, p, rng)
            if v >= K * c * (1 - 1e-10):
                ok = True
                bestX = X
                lo = max(lo, min(model.mus(X)))
                break
        if not ok:
            hi = c   # NOT a proof: only "not found"
    return lo, hi


def main():
    rng = random.Random(13)
    lines = ["CHECK 13 (bisection method). C_num = 1/(best achieved min mass) is an upper estimate of C."]
    for (K, m, N) in [(3, 2, 1), (3, 2, 2), (3, 2, 3), (3, 2, 4), (3, 2, 6), (5, 2, 2), (5, 3, 2), (4, 3, 3), (2, 1, 3)]:
        T = N + 1
        qc, rc = divmod(K, m)
        Cstat = (m - rc) * qc ** T + rc * (qc + 1) ** T
        xlogx = lambda x: 0.0 if x == 0 else x * math.log(x)
        Sc = (m - rc) * xlogx(qc) + rc * xlogx(qc + 1)
        A = K * math.exp(N * Sc / K)
        up = 2 * A / (math.e * math.log(2))
        t0 = time.time()
        dlo, dhi = best_maxmin(K, m, T, "dynamic", rng, budget=25)
        flo, fhi = best_maxmin(K, m, T, "fixed", rng, budget=15)
        Cd, Cs = 1 / dlo, 1 / flo
        lines.append(f"  (K,m,N)=({K},{m},{N}): A={A:.5f}  Cdyn_num={Cd:.5f} (search bracket for 1/C: "
                     f"[{dlo:.6g},{dhi:.6g}])  2A/(e log2)={up:.5f}  A<=Cdyn_num:{A <= Cd * (1 + 1e-9)}  "
                     f"Cdyn_num<=upper:{Cd <= up * (1 + 1e-9)}  Cdyn_num/A={Cd / A:.5f} | Cstat formula={Cstat} "
                     f"Cstat_num={Cs:.5f}  Cstat_num/Cdyn_num={Cs / Cd:.4f} [{time.time() - t0:.0f}s]")
        print(lines[-1], flush=True)
    open("out_check13.txt", "w").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
