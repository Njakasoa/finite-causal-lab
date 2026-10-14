"""Checks 8 and 9 (high-precision Decimal, floating evidence, not proofs).

Check 8: lambda_q = q + r/m + g^2/(2 V q) + O(q^-2)  and  q (z_q - 1) -> c = g/V,
with p=r/m, k=floor(Tp), beta=Tp-k, g=Tp(1-p), V=T^2 p(1-p) - beta(1-beta).
We print R2(q) = q^2 * (lambda_q - q - r/m - g^2/(2Vq)) which must stay bounded,
and q(z_q-1) - c which must tend to 0 (we also print q*(q(z_q-1)-c) to show the rate).

Check 9: if M_q - lambda_q = C q^-3 (1+o(1)), then with sigma = M^-T:
q^4 (1 - sigma lambda^T) -> T C  and  q^{T+4} (lambda^-T - sigma) -> T C.
Tested with synthetic M = lambda + C q^-3 (and + a q^-4 perturbation).
"""
from decimal import Decimal, getcontext
from fractions import Fraction

from common import dec_lambda

getcontext().prec = 80

CASES = [(2, 3, 1), (3, 3, 1), (3, 3, 2), (16, 3, 10), (2, 4, 1), (3, 4, 1), (5, 4, 2),
         (4, 5, 3), (2, 2, 1), (3, 2, 1), (7, 3, 3), (5, 6, 2)]
QS = [10, 100, 1000, 10000, 100000, 1000000]


def params(m, T, r):
    p = Fraction(r, m)
    k = (T * p.numerator) // p.denominator
    beta = T * p - k
    g = T * p * (1 - p)
    V = T * T * p * (1 - p) - beta * (1 - beta)
    return p, k, beta, g, V


def D(fr):
    return Decimal(fr.numerator) / Decimal(fr.denominator)


def main():
    lines = []
    ok8 = True
    for (m, T, r) in CASES:
        p, k, beta, g, V = params(m, T, r)
        c = g / V
        lines.append(f"\n(m,T,r)=({m},{T},{r}) p={p} k={k} beta={beta} g={g} V={V} c=g/V={c} V>0:{V > 0}")
        lines.append("   q        k_q  R2=q^2(lam-q-r/m-g^2/(2Vq))     q(z-1)-c            q*(q(z-1)-c)")
        R2s = []
        for q in QS:
            lam, z, kq = dec_lambda(q, m, T, r)
            Q = Decimal(q)
            approx = Q + D(Fraction(r, m)) + D(g * g / (2 * V)) / Q
            R2 = Q * Q * (lam - approx)
            dz = Q * (z - 1) - D(c)
            R2s.append(R2)
            lines.append(f"  {q:>8} {kq:>4}  {float(R2):+.12e}   {float(dz):+.6e}   {float(Q * dz):+.6e}")
            if kq != k:
                lines.append("     (k_q differs from floor(Tp) at this q)")
        # boundedness: R2 at the two largest q close to each other, |dz| decreasing
        if abs(R2s[-1] - R2s[-2]) > Decimal("1e-3") * (1 + abs(R2s[-1])):
            ok8 = False
            lines.append("  ** R2 not stabilised")
    lines.append(f"\nCHECK 8 overall stabilisation: {ok8}")

    # ---------------- check 9
    lines.append("\nCHECK 9: synthetic M = lambda + C q^-3 (+ 5 q^-4)")
    ok9 = True
    for (m, T, r) in [(2, 3, 1), (16, 3, 10), (3, 4, 1), (4, 5, 3)]:
        C = Decimal("0.37")
        for q in [100, 1000, 10000, 100000]:
            lam, z, _ = dec_lambda(q, m, T, r)
            Q = Decimal(q)
            M = lam + C / Q ** 3 + Decimal(5) / Q ** 4
            sigma = 1 / M ** T
            e1 = Q ** 4 * (1 - sigma * lam ** T)
            e2 = Q ** (T + 4) * (1 / lam ** T - sigma)
            lines.append(f"  (m,T,r)=({m},{T},{r}) q={q:>6}  q^4(1-s l^T)={float(e1):.10f}  "
                         f"q^(T+4)(l^-T - s)={float(e2):.10f}  TC={float(T * C):.10f}")
            if q == 100000 and (abs(e1 - T * C) > Decimal("1e-3") or abs(e2 - T * C) > Decimal("1e-3")):
                ok9 = False
    lines.append(f"CHECK 9 overall: {ok9}")
    out = "\n".join(lines)
    print(out)
    open("out_check08_09.txt", "w").write(out + "\n")


if __name__ == "__main__":
    main()
