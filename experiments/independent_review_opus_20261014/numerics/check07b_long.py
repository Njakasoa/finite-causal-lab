"""Check 7 complement: longer LP-BCA dynamic searches for (m,T)=(2,4),(3,3),(3,2) with n=m+1,
and the fixed-latent closed-form candidate (2/(m+1)) * (1/2-(1-2^{-1/T})^T) (our own derivation,
a hypothesis used only for comparison)."""
import math, time
from lp_bca import Model, bca
from check04_06_07_13_c1 import mplus1_formula, bit_formula
lines = []
t0 = time.time()
for (m, T, rst, hops) in [(3, 2, 20, 60), (2, 4, 150, 250), (3, 3, 80, 200)]:
    n = m + 1
    p = [1 / n] * n
    best = 0
    for k, hs in enumerate((0.02, 0.05, 0.1)):
        v = bca(Model(n, m, T, "dynamic"), "overlap", p, restarts=rst, sweeps=300, hops=hops, seed=1000 + k, hop_scale=hs)[0]
        best = max(best, v)
        if time.time() - t0 > 520:
            break
    f = mplus1_formula(m, T)[0]
    fx = 2 / (m + 1) * bit_formula(T)
    lines.append(f"(m,T)=({m},{T}): formula={f:.10f} best dynamic numeric={1 - best:.10f} (diff {1 - best - f:+.2e}); "
                 f"fixed closed-form candidate={fx:.10f}; dynamic numeric < fixed candidate: {1 - best < fx - 1e-9} [{time.time() - t0:.0f}s]")
    print(lines[-1], flush=True)
open("out_check07b.txt", "w").write("\n".join(lines) + "\n")
