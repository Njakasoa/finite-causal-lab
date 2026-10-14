"""Check 4 (complement): uniform bit, m=1. On the ridge prod(1-p_t)=1/2 the overlap is
1/2 + prod p_t; we sample the ridge (u_t=-log(1-p_t) >= 0, sum u_t = log 2) and also the
two other regimes (both diagonal masses < 1/2; and the symmetric ridge prod p_t = 1/2),
checking that no product law beats 1/2 + (1-2^{-1/T})^T. Floating evidence."""
import math, random
rng = random.Random(44)
lines = []
for T in range(2, 7):
    target = 0.5 + (1 - 2 ** (-1 / T)) ** T
    best = 0.0
    for _ in range(300000):
        w = [rng.expovariate(1) for _ in range(T)]
        s = sum(w)
        u = [math.log(2) * a / s for a in w]
        ps = [1 - math.exp(-a) for a in u]
        best = max(best, 0.5 + math.prod(ps))
    # interior: both masses <= 1/2
    best_in = 0.0
    for _ in range(300000):
        ps = [rng.random() for _ in range(T)]
        a, b = math.prod(1 - x for x in ps), math.prod(ps)
        best_in = max(best_in, min(a, .5) + min(b, .5))
    lines.append(f"T={T}: formula overlap={target:.12f}  ridge-sampled max={best:.12f}  "
                 f"uniform-cube max={best_in:.12f}  never exceeded: {max(best, best_in) <= target + 1e-12}")
out = "\n".join(lines)
print(out)
open("out_check04b.txt", "w").write(out + "\n")
