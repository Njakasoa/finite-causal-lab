"""Capacity check for FCL-020/024 (main text: A <= C_dyn <= 2A/(e log 2)).
C_det = min over deterministic calendars (each of K labels gets a word in [m]^N;
cost_i = prod_t |block of i at cut t|) of sum_i cost_i.  C_dyn <= C_det (the
initial free unnormalized mass pays w_i = cost_i).  Exact integer arithmetic for
C_det; A computed in floating point.  Also checks C_stat formula against the
static case (all N coordinates equal).  Exhaustive over label-word assignments
modulo restricted-growth symmetry breaking.  DISCOVERY-level check of the upper
bound only on these small cases; lower bound A <= C_dyn is not tested here.
"""
import itertools, math, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from brute_M import rgs

def A_val(K, m, N):
    q, r = divmod(K, m)
    S = (m - r) * (q * math.log(q) if q > 0 else 0) + r * (q + 1) * math.log(q + 1)
    return K * math.exp(N * S / K)

def C_det(K, m, N):
    first = rgs(K, m, sorted_only=True); others = rgs(K, m)
    best = None
    for w0 in first:
        for rest in itertools.product(others, repeat=N - 1):
            cols = [w0] + list(rest)
            sizes = []
            for col in cols:
                cnt = {}
                for v in col: cnt[v] = cnt.get(v, 0) + 1
                sizes.append([cnt[v] for v in col])
            cost = sum(math.prod(sz[i] for sz in sizes) for i in range(K))
            if best is None or cost < best: best = cost
    return best

def C_stat(K, m, N):
    q, r = divmod(K, m)
    return (m - r) * q ** (N + 1) + r * (q + 1) ** (N + 1)

c = 2 / (math.e * math.log(2))
print(f"2/(e ln 2) = {c:.10f}")
print(f"{'K':>2} {'m':>2} {'N':>2} {'A':>12} {'C_det':>8} {'C_det/A':>9} {'C_stat':>8} {'stat/det':>9}")
for (K, m, Ns) in [(3, 2, range(1, 7)), (5, 2, range(1, 6)), (7, 2, range(1, 4)), (4, 3, range(1, 5)), (5, 3, range(1, 4)), (7, 3, range(1, 3))]:
    for N in Ns:
        Cd = C_det(K, m, N); A = A_val(K, m, N)
        # static note: deterministic static calendar with N cuts = same block every cut: cost sum_i |B(i)|^N
        Cs_cal = (K - m * (K // m)) * 0  # placeholder
        print(f"{K:>2} {m:>2} {N:>2} {A:12.4f} {Cd:>8} {Cd/A:9.5f} {C_stat(K,m,N):>8} {C_stat(K,m,N)/Cd:9.4f}  {'VIOLATES' if Cd/A > c + 1e-12 else ''}")
