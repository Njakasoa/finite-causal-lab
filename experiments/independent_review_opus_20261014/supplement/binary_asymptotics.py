"""Consistency check of FCL-076 binary constants against the finite-q
classifications FCL-059 (T=3) and FCL-068 (T=4):
  q^3 (M_q - lambda_q) -> 9/320 (T=3, q=0,2 mod 3), 0 (q=1 mod 3); 1/128 (T=4).
T=3: M_q = norm of the FCL-059 calendar (corners 0, balanced singles a_i with
sum q-1, doubles a_i+1), computed by alternating power iteration in Decimal.
T=4: success from the FCL-068 closed form, M = success^(-1/4).
High-precision floating evaluation (Decimal, 50 digits): numerical evidence only."""
from decimal import Decimal as D, getcontext
getcontext().prec = 50
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_formulas import lam, four_round

def norm_dec(cells, m, T, iters=400):
    x = [[D(1) / D(m) ** (D(1) / T)] * m for _ in range(T)]
    val = D(0)
    for it in range(iters):
        for t in range(T):
            g = [D(0)] * m
            for c, a in cells:
                p = D(a)
                for u in range(T):
                    if u != t: p *= x[u][c[u]]
                g[c[t]] += p
            y = [gi ** (D(1) / (T - 1)) for gi in g]
            ny = sum(a ** T for a in y) ** (D(1) / T)
            x[t] = [a / ny for a in y]
            new = sum(gi * xi for gi, xi in zip(g, x[t]))
        if abs(new - val) < D(10) ** -40: return new
        val = new
    return val

def calendar_T3(q):
    base, extra = divmod(q - 1, 3)
    a = [base + (1 if i < extra else 0) for i in range(3)]
    singles = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cells = []
    for i in range(3):
        s = singles[i]; d = tuple(1 - v for v in s)
        if a[i]: cells.append((s, a[i]))
        cells.append((d, a[i] + 1))
    return cells

print("T=3, m=2, r=1: q, q mod 3, q^3(M_q - lambda_q)   [claimed limits 9/320=0.028125 or 0]")
for q in [10, 11, 12, 30, 31, 32, 60, 61, 62, 120, 121, 122]:
    n = 2 * q + 1
    cells = calendar_T3(q)
    assert sum(a for _, a in cells) == n
    M = norm_dec(cells, 2, 3)
    L, _, _ = lam(n, 2, 3)
    print(f"  q={q:4d} mod3={q%3}  {float(q**3*(M-L)):.8f}")
print("T=4, m=2, r=1: q^3(M_q - lambda_q) from FCL-068 formula  [claimed 1/128=0.0078125]")
for q in [10, 30, 100, 300, 1000]:
    s = four_round(q); M = s ** (D(-1) / 4); L, _, _ = lam(2 * q + 1, 2, 4)
    print(f"  q={q:5d}  {float(q**3*(M-L)):.8f}")
