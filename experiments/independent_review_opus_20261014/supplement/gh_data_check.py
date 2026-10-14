#!/usr/bin/env python3
"""Exact checks of the GH data and of the elementary constants of
supplement_v0_1.tex, Sections 1-2, for (m,T,r)=(16,3,10), and of their
consistency with main_v0_1.tex (Sections 5-7, Theorem thm:instance).
Standard library only."""
from fractions import Fraction as Fr
from itertools import product
from math import floor, gcd
from decimal import Decimal, getcontext

out = []
def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s); out.append(s)

m, T, r = 16, 3, 10
ell = m - r

def gh(q):
    n = m * q + r
    H = r * (q + 1)
    k = (T * H) // n
    b = T * H - n * k
    a = n - b
    return n, k, a, b

log('=== article (eq:gh-data) and Section C3 parameters ===')
p = Fr(r, m); k_lim = floor(T * p); beta = T * p - k_lim
g = T * p * (1 - p); V = T * T * p * (1 - p) - beta * (1 - beta); c = g / V
log('p, k, beta, g, V, c =', p, k_lim, beta, g, V, c)
log('g^2/(2V) =', g * g / (2 * V))
log('Gamma = c^2/(2m) =', c * c / (2 * m), '== 2025/524288:', c * c / (2 * m) == Fr(2025, 524288))
bad = [q for q in range(1, 2000) if gh(q)[1] != 1]
log('q in [1,2000) with k != 1:', bad)
log('a(q)=2q-10, b(q)=14q+20 for q>=6:', all(gh(q)[2] == 2 * q - 10 and gh(q)[3] == 14 * q + 20 for q in range(6, 5000)))
log('q=5 data (n,k,a,b):', gh(5))
# four layer degrees of Theorem thm:relaxation
def degrees(q):
    n, k, a, b = gh(q)
    return (Fr((T - k) * a, T * ell), Fr((T - k - 1) * b, T * ell), Fr(k * a, T * r), Fr((k + 1) * b, T * r))
log('layer-1 degrees equal (2q-10)/9 and (q-5)/15:', all(degrees(q)[0] == Fr(2 * q - 10, 9) and degrees(q)[2] == Fr(q - 5, 15) for q in range(6, 3000)))
log('total margins q (low) and q+1 (high):', all(degrees(q)[0] + degrees(q)[1] == q and degrees(q)[2] + degrees(q)[3] == q + 1 for q in range(6, 3000)))
lim = (Fr(m * (T - k_lim)) * (1 - beta) / (T * ell), Fr(m * (T - k_lim - 1)) * beta / (T * ell),
       Fr(m * k_lim) * (1 - beta) / (T * r), Fr(m * (k_lim + 1)) * beta / (T * r))
log('limiting fiber degrees (article table):', lim, '== (2/9,7/9,1/15,14/15):', lim == (Fr(2, 9), Fr(7, 9), Fr(1, 15), Fr(14, 15)))
# fractional parts
def frac(x):
    return x - floor(x)
res = [s for s in range(45) if frac(Fr(2 * s - 10, 9)) == Fr(4, 9) and frac(Fr(s - 5, 15)) == Fr(2, 15)]
log('residues mod 45 with f_L=4/9, f_H=2/15:', res)
q0 = 7
fL = frac(Fr((T - k_lim) * gh(97)[2], T * ell)); fH = frac(Fr(k_lim * gh(97)[2], T * r))
log('f_L, f_H at q0=97 (article definition):', fL, fH)
N0 = T * (ell * fL * (1 - fL) + r * fH * (1 - fH))
log('N0 =', N0)
log('K = 6 f_L + 10 f_H =', 6 * fL + 10 * fH, '; J = 30 f_H =', 30 * fH)
log('supplement congruences 4q=28 (18) and 2q=14 (30) <=> q=7 (45):',
    [s for s in range(90) if (4 * s - 28) % 18 == 0 and (2 * s - 14) % 30 == 0] == [7, 52])
# integrality criterion
IC = lambda q: (gh(q)[1] * gh(q)[2]) % (T * r) == 0 and ((T - gh(q)[1]) * gh(q)[2]) % (T * ell) == 0
log('IC(q) false for all q=7 mod 45 up to 10^5:', not any(IC(q) for q in range(7, 100000, 45)))
log('residues mod 45 where IC holds (q>=6):', sorted({q % 45 for q in range(6, 5000) if IC(q)}))
log('2mT =', 2 * m * T, '; seed 97 >= 2mT:', 97 >= 2 * m * T, '; 97 mod 45 =', 97 % 45)
log('a(97), b(97) =', gh(97)[2], gh(97)[3], '; increment of step 45 masses =', 2 * 45, 14 * 45)
log('residues mod 2700 inside 7 mod 45:', len([s for s in range(2700) if s % 45 == 7]))
log('lcm of the denominators of d*_L,d*_H = ', 45, '; supplement uses 90 = lcm(18,30)')

log('=== canonical profile (supplement eq:populations) ===')
nA = (3, 3, 9, 1); nS = (4, 2, 8, 2); dl = (Fr(-4, 9), Fr(5, 9), Fr(-2, 15), Fr(13, 15))
for name, pop in (('A', nA), ('S', nS)):
    log(' mode', name, 'charge sum', sum(x * y for x, y in zip(pop, dl)), 'low,high counts', pop[0] + pop[1], pop[2] + pop[3])
log(' global high charge', 2 * (nA[2] * dl[2] + nA[3] * dl[3]) + nS[2] * dl[2] + nS[3] * dl[3])
nrm = 2 * sum(x * y * y for x, y in zip(nA, dl)) + sum(x * y * y for x, y in zip(nS, dl))
log(' ||delta||^2 =', nrm, '== N0:', nrm == N0)

log('=== seed at q=97 by the Gale column construction (CP sufficiency) ===')
def build_seed(q, popA, popS, dlt):
    n, k, a, b = gh(q)
    dL = Fr(2 * q - 10, 9); dH = Fr(q - 5, 15)
    modes = []
    for pop in (popA, popA, popS):
        degs1, high = [], []
        for cat, cnt in enumerate(pop):
            base = dL if cat < 2 else dH
            for _ in range(cnt):
                d = base + dlt[cat]
                assert d.denominator == 1
                degs1.append(int(d)); high.append(cat >= 2)
        modes.append((degs1, high))
    A = {}
    for j, mass in ((1, a), (2, b)):
        # layer-j degrees
        layer_deg = []
        for degs1, high in modes:
            ld = [d if j == 1 else ((q + 1 if h else q) - d) for d, h in zip(degs1, high)]
            layer_deg.append(ld)
        Ht = [sum(d for d, h in zip(layer_deg[t], modes[t][1]) if h) for t in range(3)]
        assert sum(Ht) == j * mass and all(0 <= x <= mass for x in Ht)
        res = list(Ht); cols = []
        for N in range(mass, 0, -1):
            order = sorted(range(3), key=lambda t: -res[t])[:j]
            for t in order:
                res[t] -= 1
            cols.append(tuple(t in order for t in range(3)))
        assert all(x == 0 for x in res)
        # assign vertices to slots per mode
        slots = []
        for t in range(3):
            hi_list, lo_list = [], []
            for v, (d, h) in enumerate(zip(layer_deg[t], modes[t][1])):
                (hi_list if h else lo_list).extend([v] * d)
            hi_it, lo_it = iter(hi_list), iter(lo_list)
            slots.append([next(hi_it) if col[t] else next(lo_it) for col in cols])
        for idx in range(mass):
            cell = (slots[0][idx], slots[1][idx], slots[2][idx])
            A[cell] = A.get(cell, 0) + 1
    return A, modes
A97, modes = build_seed(97, nA, nS, dl)
mass = sum(A97.values())
ok = True
layer_masses = [0, 0, 0, 0]
for cell, v in A97.items():
    L = sum(modes[t][1][cell[t]] for t in range(3)); layer_masses[L] += v
for t in range(3):
    for i in range(16):
        tot = sum(v for cell, v in A97.items() if cell[t] == i)
        if tot != (98 if modes[t][1][i] else 97):
            ok = False
log('seed q=97: mass', mass, '== 16*97+10:', mass == 16 * 97 + 10, '; margins 97/98:', ok, '; layer masses', layer_masses)

log('=== Lemma scalar ===')
def S(q, t):
    a, b = 2 * q - 10, 14 * q + 20
    return 6 * a + 12 * b * t - 20 * a * t ** 3 - 10 * b * t ** 4
log('S_q(1) == 180 for q in 6..999:', all(S(q, 1) == 180 for q in range(6, 1000)))
def Sp1(q):
    a, b = 2 * q - 10, 14 * q + 20
    return 12 * b - 60 * a - 40 * b
log("S'_q(1) == -512q+40:", all(Sp1(q) == -512 * q + 40 for q in range(6, 1000)))
def root(q, steps=200):
    lo, hi = Fr(1), Fr(1) + Fr(1, q)
    assert S(q, lo) > 0 and S(q, hi) < 0, q
    for _ in range(steps):
        mid = (lo + hi) / 2
        if S(q, mid) > 0: lo = mid
        else: hi = mid
    return lo
log('1 < t_q <= 1+1/q (sign change of S on [1,1+1/q]) for q in 6..400:', all(S(q, 1) > 0 and S(q, Fr(1) + Fr(1, q)) < 0 for q in range(6, 401)))
getcontext().prec = 50
for q in (10 ** 3, 10 ** 5, 10 ** 7):
    t = root(q, 120)
    a, b = 2 * q - 10, 14 * q + 20
    lam = (a * t + b * t * t) / (6 + 10 * t ** 3)
    mu = q + Fr(5, 8)
    stat = t * (Fr(a, 9) + t * (q - Fr(a, 9)))
    log(' q=%d: q(t-1)=%.10f (c=%.10f); q(lam-mu)=%.10f (g^2/2V=%.10f); |lam - t(a/9+t(q-a/9))|=%.2e'
        % (q, float(q * (t - 1)), float(c), float(q * (lam - mu)), float(g * g / (2 * V)), float(abs(lam - stat))))
log("quotient derivative at 1 == 45/64:", Fr(180, 256) == Fr(45, 64))
log('(7/6)^3 < 2:', Fr(7, 6) ** 3 < 2, '; p*_L >= 1/26 > 1/32 at t^3<2')

log('=== Lemma curvature constant ===')
log('1/(32*9*128) == 1/(16 m^2 T^2):', Fr(1, 32 * 9 * 128) == Fr(1, 16 * m * m * T * T))

log('=== Hessian / Taylor constants (proof of Prop. IG) ===')
h = Fr(1, 16)
log('diag -2h/(9p^2) at p=1/16:', -2 * h / (9 * h * h), '; cross h/(9p^2):', h / (9 * h * h))
log('c/3 == 45/384:', c / 3 == Fr(45, 384), '; (1/2)(16/9) == 8/9')
lin = -c / 3 * (-3 * c / 16); quad = Fr(8, 9) * (3 * c / 16) ** 2
log('after x=-(3c/16)p: linear coeff', lin, '(should be 2*Gamma =', 2 * Fr(2025, 524288), '), quadratic coeff', quad, '(Gamma)')
log('article Phi weights: c/T =', c / T, ', m/(2T^2) =', Fr(m, 2 * T * T))

log('=== Prop. upper: uniform integer construction ===')
M1, M2 = 3 * 10 * 6 * 6, 3 * 10 * 10 * 6
log('M1, M2 =', M1, M2)
def construct(q):
    n, k, a, b = gh(q)
    c1, c2 = a // M1, b // M2
    dLd = q - (120 * c1 + 100 * c2); dHd = q + 1 - (36 * c1 + 120 * c2)
    R1, R2 = a - c1 * M1, b - c2 * M2
    n0 = R1 + R2
    assert R1 + 2 * R2 == 30 * dHd and n0 - 10 * dHd == 6 * dLd, q
    # rows
    pos = 0; rows = []
    for L, cnt in ((1, R1), (2, R2)):
        for _ in range(cnt):
            hm = tuple((pos + i) % 3 for i in range(L)); pos += L
            rows.append(hm)
    hi_ctr = [0, 0, 0]; lo_ctr = [0, 0, 0]
    Dq = {}
    for hm in rows:
        cell = []
        for t in range(3):
            if t in hm:
                cell.append(6 + hi_ctr[t] % 10); hi_ctr[t] += 1
            else:
                cell.append(lo_ctr[t] % 6); lo_ctr[t] += 1
        cell = tuple(cell)
        Dq[cell] = Dq.get(cell, 0) + 1
    # full tensor
    ok = True
    margins = [[0] * 16 for _ in range(3)]
    maxdev = Fr(0)
    for cell in product(range(16), repeat=3):
        L = sum(1 for i in cell if i >= 6)
        base = c1 if L == 1 else (c2 if L == 2 else 0)
        val = base + Dq.get(cell, 0)
        if L not in (1, 2) and val:
            ok = False
        C = Fr(a, M1) if L == 1 else (Fr(b, M2) if L == 2 else Fr(0))
        maxdev = max(maxdev, abs(val - C))
        for t in range(3):
            margins[t][cell[t]] += val
    ok = ok and all(margins[t][i] == (q + 1 if i >= 6 else q) for t in range(3) for i in range(16))
    return ok, c1, c2, n0, maxdev
for q in (7200, 7201, 7207, 7252, 9999, 123457):
    ok, c1, c2, n0, md = construct(q)
    log(' q=%d: central balanced=%s, c1=%d c2=%d >= q/7200=%.2f, n0=%d < 2880, max|A-C|=%.2f' % (q, ok, c1, c2, q / 7200, n0, float(md)))
B0_1, B0_2 = Fr(2, 1080), Fr(14, 1800)
log('B0 layer-1 margins low,high:', 120 * B0_1, 36 * B0_1, '; layer-2:', 100 * B0_2, 120 * B0_2, '; mass', M1 * B0_1 + M2 * B0_2)
log('2700*B0 cells:', 2700 * B0_1, 2700 * B0_2)
log('smallest P with P*B0 integral:', min(P for P in range(1, 3000) if (P * B0_1).denominator == 1 and (P * B0_2).denominator == 1))

with open(__file__.replace('.py', '.out'), 'w') as fh:
    fh.write('\n'.join(out) + '\n')
