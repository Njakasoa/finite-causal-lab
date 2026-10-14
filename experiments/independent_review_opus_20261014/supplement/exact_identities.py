"""Exact identities (Fractions / quadratic fields):
1. FCL-016 (n=m+1, T=mk+1) at m=2,T=3 equals FCL-014 (13 sqrt13 - 41)/18.
2. Main-text Thm mplus1 general system reduces to FCL-016 scalar form (T=mk+1).
3. FCL-034 n=5,m=2,T=2 equals (9-sqrt17)/32 (coincidence with FCL-068 n=3).
4. FCL-022 bracket vs FCL-023 closed form at (n,m,T)=(5,2,3).
5. Appendix M common-type eigenvector: L_B z = lambda z with
   lambda = T - h(m-h)/(T r (m-r)), computed from the four limiting layer degrees only.
6. Appendix M: max_a 2^a C(k,a) for k<=4."""
from fractions import Fraction as F
from math import comb, isqrt
from decimal import Decimal as D, getcontext
getcontext().prec = 60

class Q:  # a + b sqrt(d)
    def __init__(s, a, b, d): s.a, s.b, s.d = F(a), F(b), d
    def __add__(s, o): o = s._c(o); return Q(s.a + o.a, s.b + o.b, s.d)
    def __sub__(s, o): o = s._c(o); return Q(s.a - o.a, s.b - o.b, s.d)
    def __mul__(s, o): o = s._c(o); return Q(s.a * o.a + s.d * s.b * o.b, s.a * o.b + s.b * o.a, s.d)
    def inv(s): n = s.a * s.a - s.d * s.b * s.b; return Q(s.a / n, -s.b / n, s.d)
    def __truediv__(s, o): return s * s._c(o).inv()
    def _c(s, o): return o if isinstance(o, Q) else Q(o, 0, s.d)
    def __eq__(s, o): o = s._c(o); return s.a == o.a and s.b == o.b
    def __repr__(s): return f"{s.a} + {s.b}*sqrt({s.d})"

t = Q(F(1, 6), F(1, 6), 13)                       # root of 3t^2 - t - 1 = 0
assert t * t * 3 - t - 1 == 0
E = Q(F(1, 3), 0, 13) - (Q(1, 0, 13) - t) * (Q(1, 0, 13) - t) * (Q(1, 0, 13) - t) / (t + 1)
print('1. E(m=2,T=3) =', E, '; (13sqrt13-41)/18 =', Q(F(-41, 18), F(13, 18), 13), '; equal:', E == Q(F(-41, 18), F(13, 18), 13))
lam = (Q(1, 0, 13) - t) / (t * t)
print('2. lambda=(1-t)/t^2 =', lam, '; lambda + 2/t =', lam + Q(2, 0, 13) / t, '(should be 3 = 1+l)')
s5 = Q(4, 0, 17) / ((Q(1, 1, 17)) * (Q(1, 1, 17)))
print('3. 4/(1+sqrt17)^2 =', s5, '; (9-sqrt17)/32 =', Q(F(9, 32), F(-1, 32), 17), s5 == Q(F(9, 32), F(-1, 32), 17))
v = (D(21) * D(21).sqrt() - 69) / 50
print('4. (21sqrt21-69)/50 =', v, '; bracket', F(544681, 1000000) < F(str(v)) < F(525509, 964800), 'witness', D(525509) / D(964800))
bad = 0; cnt = 0
for m in range(2, 25):
    for r in range(1, m):
        for T in range(2, 9):
            p = F(r, m); k = (T * r) // m; beta = T * p - k
            if k == T: continue
            dl = [F(m * (T - k)) * (1 - beta) / (T * (m - r)), F(m * (T - k - 1)) * beta / (T * (m - r))]
            dh = [F(m * k) * (1 - beta) / (T * r), F(m * (k + 1)) * beta / (T * r)]
            Lz_low = -m * (k * dl[0] + (k + 1) * dl[1])
            Lz_high = m * ((T - k) * dh[0] + (T - k - 1) * dh[1])
            h = T * r - m * k
            lamb = T - F(h * (m - h), T * r * (m - r))
            cnt += 1
            if not (Lz_low == lamb * (-r) and Lz_high == lamb * (m - r) and lamb > 0): bad += 1
print(f'5. common-type eigenvector checked for {cnt} (m,T,r): failures {bad}')
for k in range(0, 5): print('6. k=%d:' % k, [2 ** a * comb(k, a) for a in range(k + 1)], 'max', max(2 ** a * comb(k, a) for a in range(k + 1)))
