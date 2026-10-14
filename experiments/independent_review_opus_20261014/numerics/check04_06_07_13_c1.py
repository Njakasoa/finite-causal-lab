"""Checks 4, 6, 7, 13 (contract C1 and capacity), numerical HMM optimisation.
All optimised values are feasible points => lower bounds on the true optimum of the
objective (overlap or max-min mass); errors reported are therefore UPPER bounds on
the true optimal error. Floating evidence only.
usage: python3 check04_06_07_13_c1.py part   (part in: bit, c1n3, mplus1, capacity)
"""
import json
import math
import sys
import time

from hmm_opt import Dynamic, Fixed, optimise
from lp_bca import Model, bca


# ------------------------------------------------------------ formulas
def bit_formula(T):
    return 0.5 - (1 - 2 ** (-1.0 / T)) ** T


def mplus1_formula(m, T):
    N = T - 1
    k, s = divmod(N, m)
    rs = [k + 1] * s + [k] * (m - s)
    ell = min(m, N)
    rs_pos = [r for r in rs if r > 0]
    assert len(rs_pos) == ell

    def t_of(lam, r):
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if lam * mid ** (r + 1) + mid > 1:
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2

    def g(lam):
        return lam + sum(t_of(lam, r) ** (-r) for r in rs_pos) - 1 - ell

    lo, hi = 1e-15, 1.0
    assert g(lo) < 0 < g(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        if g(mid) > 0:
            hi = mid
        else:
            lo = mid
    lam = (lo + hi) / 2
    ts = [t_of(lam, r) for r in rs_pos]
    prod = 1.0
    for t, r in zip(ts, rs_pos):
        prod *= (1 - t) ** r
    err = 1.0 / (m + 1) - lam / (m + 1) * prod
    return err, lam, ts, rs


def run_dyn_fixed(n, m, T, kind, p=None, restarts=40, hops=120, seed=1):
    """LP block-coordinate ascent (lp_bca), best over two hop scales."""
    t0 = time.time()
    d = max(bca(Model(n, m, T, "dynamic"), kind, p, restarts=restarts, sweeps=200, hops=hops,
                seed=seed + k, hop_scale=hs)[0] for k, hs in enumerate((0.05, 0.3)))
    f = max(bca(Model(n, m, T, "fixed"), kind, p, restarts=restarts, sweeps=200, hops=hops,
                seed=seed + 7 + k, hop_scale=hs)[0] for k, hs in enumerate((0.05, 0.3)))
    return d, f, time.time() - t0


def main():
    part = sys.argv[1]
    out = []
    if part == "bit":
        out.append("CHECK 4: uniform bit, memoryless (m=1): min error vs 1/2-(1-2^{-1/T})^T")
        import random
        rng = random.Random(4)
        for T in range(2, 7):
            def ov(ps):
                return min(math.prod(1 - x for x in ps), .5) + min(math.prod(ps), .5)
            best = 0.0
            for rs in range(200):
                lg = [rng.gauss(0, 2) for _ in range(T)]
                ps = [1 / (1 + math.exp(-a)) for a in lg]
                v = ov(ps)
                step = 0.5
                for it in range(4000):
                    k = rng.randrange(T)
                    old = lg[k]
                    lg[k] += rng.gauss(0, step)
                    ps2 = [1 / (1 + math.exp(-a)) for a in lg]
                    v2 = ov(ps2)
                    if v2 >= v:
                        v = v2
                    else:
                        lg[k] = old
                        step = max(1e-9, step * 0.998)
                best = max(best, v)
            # equal-p one-dimensional scan (exhaustive fine grid + golden refinement)
            g = max(ov([i / 100000] * T) for i in range(1, 100000))
            err_num = 1 - best
            f = bit_formula(T)
            e2 = mplus1_formula(1, T)[0]
            out.append(f"  T={T}: random-start search best error={err_num:.12f}  equal-p grid={1 - g:.12f}  "
                       f"formula={f:.12f}  diff={err_num - f:+.2e}  (m+1 theorem at m=1: {e2:.12f})")
        out.append(f"  T=2: sqrt2-1 = {math.sqrt(2) - 1:.10f}")
        # p_t grid check for T=2 (independent of the optimiser)
        best = 0
        N = 2000
        for a in range(1, N):
            for b in range(1, N):
                p1, p2 = a / N, b / N
                v = min(p1 * p2, .5) + min((1 - p1) * (1 - p2), .5)
                best = max(best, v)
        out.append(f"  T=2 grid (step 1/2000) best error = {1 - best:.8f}")
        out.append("  C2 at n=2,m=1,T=2: one state => product law; max_mu min_i mu(i,i) = max min(p1 q1, p2 q2) = 1/4"
                   " => error 1-1/4 = 3/4 = 1-M(2,1,2)^-2 with M=2 (all mass on the unique cell).")
    elif part == "c1n3":
        claim = (13 * math.sqrt(13) - 41) / 18
        out.append(f"CHECK 6: n=3, T=3, m=2 hidden chain (time-dependent joint kernels, free mu0); claim {claim:.10f}")
        p = [1 / 3] * 3
        d, f, sec = run_dyn_fixed(3, 2, 3, "overlap", p, restarts=120, hops=200, seed=6)
        out.append(f"  dynamic (LP block-coordinate ascent): best error found = {1 - d:.10f} (claim {claim:.10f}, diff {1 - d - claim:+.2e})")
        out.append(f"  fixed latent memory: best error found = {1 - f:.10f}; closed form guess 1/3-(2/3)(1-2^(-1/3))^3 = {1/3 - 2/3*(1-2**(-1/3))**3:.10f}")
        out.append(f"  m+1 theorem formula at (m,T)=(2,3): {mplus1_formula(2, 3)[0]:.12f}  vs claim {claim:.12f}")
        out.append("  earlier attempt with the softmax/Adam optimiser (hmm_opt.py) stalled at 0.3285-0.3328 (under-converged; kept as a failed method)")
    elif part == "mplus1":
        out.append("CHECK 7: n=m+1, uniform target; formula (oms) vs numerical optimum")
        res = {}
        for (m, T) in [(1, 2), (1, 3), (2, 2), (2, 3), (2, 4), (3, 3)]:
            err, lam, ts, rs = mplus1_formula(m, T)
            n = m + 1
            p = [1.0 / n] * n
            rst = 60 if m <= 2 else 30
            d, f, sec = run_dyn_fixed(n, m, T, "overlap", p, restarts=rst, hops=120, seed=10 * m + T)
            res[(m, T)] = (err, 1 - d, 1 - f)
            out.append(f"  (m,T)=({m},{T}) r_j={rs} lambda={lam:.10f} t_j={[round(t, 10) for t in ts]}")
            out.append(f"     formula error={err:.10f}  dynamic numeric={1 - d:.10f} (diff {1 - d - err:+.2e})  "
                       f"fixed numeric={1 - f:.10f}  fixed-dynamic={d - f:+.2e}  [{sec:.0f}s]")
    elif part == "capacity":
        out.append("CHECK 13: capacity; C = 1 / max min_i mu(i..i) over the class (T = N+1 emissions)")
        for (K, m, N) in [(3, 2, 1), (3, 2, 2), (3, 2, 3), (3, 2, 4), (3, 2, 6), (5, 2, 2), (5, 3, 2), (4, 3, 3), (2, 1, 3)]:
            qc, rc = divmod(K, m)
            Cstat = (m - rc) * qc ** (N + 1) + rc * (qc + 1) ** (N + 1)
            xlogx = lambda x: 0.0 if x == 0 else x * math.log(x)
            Sc = (m - rc) * xlogx(qc) + rc * xlogx(qc + 1)
            A = K * math.exp(N * Sc / K)
            up = 2 * A / (math.e * math.log(2))
            d, f, sec = run_dyn_fixed(K, m, N + 1, "maxmin", restarts=15, hops=60, seed=K * 100 + m * 10 + N)
            Cd, Cs = 1 / d, 1 / f
            out.append(f"  (K,m,N)=({K},{m},{N}): A={A:.6f}  Cdyn_num={Cd:.6f}  2A/(e log2)={up:.6f}  "
                       f"A<=Cdyn_num:{A <= Cd * (1 + 1e-9)}  Cdyn_num<=upper:{Cd <= up * (1 + 1e-9)}  "
                       f"Cdyn/A={Cd / A:.5f} | Cstat formula={Cstat}  Cstat_num={Cs:.6f}  Cstat/Cdyn={Cs / Cd:.4f} [{sec:.0f}s]")
    txt = "\n".join(out)
    print(txt)
    open(f"out_check_c1_{part}.txt", "w").write(txt + "\n")


if __name__ == "__main__":
    main()
