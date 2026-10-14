"""Compare brute-force M(n,m,T) (brute_m2.out, brute_rgs.out) with closed forms:
GH relaxation lambda_q, attainment criterion, FCL-068 four-round formula,
(9-sqrt17)/32, path formula sigma_L.  High precision via decimal (60 digits)."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
import math
getcontext().prec = 60

def lam(n, m, T):
    q, r = divmod(n, m); l = m - r
    k = (T * r * (q + 1)) // n; b = T * r * (q + 1) - n * k; a = n - b
    f = lambda z: (a * z ** k + b * z ** (k + 1)) / (l + r * z ** T)
    # golden-section on log z in [-5,5]
    lo, hi = D(-5), D(5)
    g = lambda u: f(u.exp())
    phi = (D(5).sqrt() - 1) / 2
    for _ in range(300):
        c = hi - phi * (hi - lo); d = lo + phi * (hi - lo)
        if g(c) > g(d): hi = d
        else: lo = c
    z = ((lo + hi) / 2).exp()
    crit = (T * r) and ((k * a) % (T * r) == 0 and ((T - k) * a) % (T * l) == 0)
    return f(z), (k, a, b), crit

def four_round(q):
    if q == 1:
        return (D(9) - D(17).sqrt()) / 32
    h = D(q - 1)
    N = lambda y: h + 2 * y - h * y ** 4
    # rho: N(rho)=0, y>1
    lo, hi = D(1), D(10)
    for _ in range(400):
        mid = (lo + hi) / 2
        if N(mid) > 0: lo = mid
        else: hi = mid
    rho = lo
    G = lambda y: N(y) ** 4 * (h + y) - y ** 8 * (h + 2 * y + y ** 5)
    lo, hi = D(1), rho
    glo = G(lo)
    for _ in range(400):
        mid = (lo + hi) / 2
        if (G(mid) > 0) == (glo > 0): lo = mid
        else: hi = mid
    y = lo; x = N(y) / y ** 4
    return 1 / ((x + h) * (h + y) * (h + 2 * y) * (x + h + y))

def sigma(L):
    return 1 / (4 * math.cos(math.pi / (L + 2)) ** 2)

if __name__ == '__main__':
  brute = {(3,2,2):1.618033988750,(3,2,3):1.587401051968,(3,2,4):1.600485180440,(4,3,2):1.414213562373,
           (5,3,2):1.801937735805,(4,3,3):1.442249570307,(5,2,3):2.557460114308,(7,2,3):3.540146354529,
           (9,2,3):4.530983431533,(11,2,3):5.525619135977,(5,2,4):2.555176087120,(7,2,4):3.538296840992,
           (3,2,5):1.593275830356,(5,2,5):2.550849001252}
  import re, os
  here = os.path.dirname(os.path.abspath(__file__))
  for fn in ('brute_rgs.out',):
      p = os.path.join(here, fn)
      if os.path.exists(p):
          for line in open(p):
              mm = re.match(r'n=(\d+) m=(\d+) T=(\d+).*M~=([\d.]+)', line)
              if mm: brute[tuple(map(int, mm.groups()[:3]))] = float(mm.group(4))
  print(f"{'n,m,T':>9} {'brute M':>16} {'lambda':>16} {'GHcrit':>6} {'M-lam':>12}  extra")
  for (n, m, T), M in sorted(brute.items(), key=lambda t: (t[0][1], t[0][2], t[0][0])):
      q, r = divmod(n, m)
      extra = ''
      if r == 0:
          L = float(q); extra = 'divisible: M=q'
          print(f"{str((n,m,T)):>9} {M:16.12f} {q:16.12f} {'-':>6} {M-q:12.3e}  {extra}"); continue
      lv, kab, crit = lam(n, m, T)
      Dd = T * (n - m)
      if Dd < n:
          L = math.ceil(n / (n - Dd)); s = sigma(L)
          extra += f' path: L={L} sigma_L={s:.12f} vs brute success {M**(-T):.12f} diff={M**(-T)-s:.2e};'
      if m == 2 and T == 4:
          s4 = float(four_round(q)); extra += f' FCL-068 success={s4:.12f} vs brute {M**(-4):.12f} diff={M**(-4)-s4:.2e};'
      print(f"{str((n,m,T)):>9} {M:16.12f} {float(lv):16.12f} {str(crit):>6} {M-float(lv):12.3e}  k,a,b={kab}{extra}")
  print('(9-sqrt17)/32 =', (D(9) - D(17).sqrt()) / 32)
