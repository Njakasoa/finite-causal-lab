#!/usr/bin/env python3
"""Independent exact recomputation of the degree-six certificate
(supplement_v0_1.tex, Sections 3-4 and Appendix A).

Standard library only (fractions).  No code or data from the laboratory
experiments is imported; every object is rebuilt from the formulas printed
in the supplement.

Checks:
  1. f: Sturm count of real roots, exactly one root in I, Rabin
     irreducibility test modulo 53 (as stated) and modulo other primes.
  2. Arithmetic in Q(theta)=Q[X]/(f): v = P(theta)^{-1} b, E = b^T v,
     zu = xw, 0<z,u,w<x<1/2, det P(theta)>0, tau.
  3. D(X)=det P(X), N(X)=b^T adj(P(X)) b versus Appendix A.
  4. Minimal polynomial of E versus P_E; irreducibility; isolation; 3<E<4.
  5. Labelled 48-vertex reconstruction: orbit masses, positivity,
     96 layer margins, 48 stationarity equations L_B p = delta, delta.p = E,
     support size 2136/2880, connectivity, and a cell-by-cell dual
     certificate solved independently (prices per vertex category & layer).
"""
from fractions import Fraction as Fr
from itertools import product
import sys, math

# ---------------------------------------------------------------- polynomials
def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

def padd(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def psub(a, b):
    return padd(a, [-c for c in b])

def pmul(a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)

def pscale(a, c):
    return trim([c * x for x in a])

def pdivmod(a, b):
    a = trim(a); b = trim(b)
    q = [Fr(0)] * max(len(a) - len(b) + 1, 1)
    r = [Fr(x) for x in a]
    lb = Fr(b[-1])
    while len(r) >= len(b) and r:
        c = r[-1] / lb
        d = len(r) - len(b)
        q[d] = c
        for i, y in enumerate(b):
            r[i + d] -= c * y
        r = trim(r)
    return trim(q), r

def pderiv(a):
    return trim([i * a[i] for i in range(1, len(a))])

def peval(a, x):
    r = 0
    for c in reversed(a):
        r = r * x + c
    return r

# ------------------------------------------------------------- Sturm sequence
def sturm(f):
    seq = [trim([Fr(c) for c in f]), pderiv([Fr(c) for c in f])]
    while True:
        _, r = pdivmod(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])
    return seq

def sign_changes(seq, x):
    vals = [peval(p, x) for p in seq]
    vals = [v for v in vals if v != 0]
    return sum(1 for a, b in zip(vals, vals[1:]) if (a > 0) != (b > 0))

def sign_changes_inf(seq, plus=True):
    vals = []
    for p in seq:
        lc = p[-1]
        deg = len(p) - 1
        s = lc if plus else lc * (-1) ** deg
        vals.append(s)
    return sum(1 for a, b in zip(vals, vals[1:]) if (a > 0) != (b > 0))

def count_roots(f, lo, hi):
    """number of distinct real roots in (lo, hi]"""
    s = sturm(f)
    return sign_changes(s, lo) - sign_changes(s, hi)

def count_real_roots(f):
    s = sturm(f)
    return sign_changes_inf(s, False) - sign_changes_inf(s, True)

# ------------------------------------------------------ polynomials over F_p
def fp_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a

def fp_mod(a, m, p):
    a = [x % p for x in a]
    a = fp_trim(a)
    m = fp_trim([x % p for x in m])
    inv = pow(m[-1], p - 2, p)
    while len(a) >= len(m):
        c = a[-1] * inv % p
        d = len(a) - len(m)
        for i, y in enumerate(m):
            a[i + d] = (a[i + d] - c * y) % p
        a = fp_trim(a)
    return a

def fp_mul(a, b, m, p):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return fp_mod(r, m, p)

def fp_pow(a, e, m, p):
    r = [1]
    b = fp_mod(a, m, p)
    while e:
        if e & 1:
            r = fp_mul(r, b, m, p)
        b = fp_mul(b, b, m, p)
        e >>= 1
    return r

def fp_gcd(a, b, p):
    a = fp_trim([x % p for x in a]); b = fp_trim([x % p for x in b])
    while b:
        a, b = b, fp_mod(a, b, p)
    if a:
        inv = pow(a[-1], p - 2, p)
        a = [x * inv % p for x in a]
    return a

def frob_iter(m, p, k):
    """X^(p^k) mod m over F_p"""
    h = [0, 1]
    for _ in range(k):
        h = fp_pow(h, p, m, p)
    return h

def int_poly(f):
    den = 1
    for c in f:
        den = den * Fr(c).denominator // math.gcd(den, Fr(c).denominator)
    g = [int(Fr(c) * den) for c in f]
    cont = 0
    for c in g:
        cont = math.gcd(cont, c)
    return [c // cont for c in g], cont, den

def rabin_irreducible(f_int, p):
    n = len(f_int) - 1
    if f_int[-1] % p == 0:
        return None, 'leading coefficient vanishes mod p'
    info = {}
    xpn = frob_iter(f_int, p, n)
    info['X^(p^n)-X == 0 mod f'] = fp_trim(fp_mod(padd_int(xpn, [0, -1]), f_int, p)) == []
    primes = [l for l in range(2, n + 1) if n % l == 0 and all(l % d for d in range(2, l))]
    ok = info['X^(p^n)-X == 0 mod f']
    for l in primes:
        h = frob_iter(f_int, p, n // l)
        g = fp_gcd(f_int, padd_int(h, [0, -1]), p)
        info['gcd(f, X^(p^%d)-X)' % (n // l)] = g
        ok = ok and len(g) == 1
    return ok, info

def padd_int(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

# --------------------------------------------------------- the data (Sec. 3)
f_coeffs_desc = [10530000000, -331003800000, 183178800000, 14100771603000,
                 -9071355500975, -158980023885500, 4221657305331]
F = [Fr(c) for c in reversed(f_coeffs_desc)]          # ascending
I_LO = Fr(2651617505, 10 ** 11)
I_HI = Fr(2651617507, 10 ** 11)

# ------------------------------------------------------------ field Q(theta)
FMON = [c / F[-1] for c in F]   # monic
DEG = 6

class K:
    __slots__ = ('c',)
    def __init__(self, c):
        c = [Fr(x) for x in c]
        if len(c) > DEG:
            _, c = pdivmod(c, FMON)
        c = c + [Fr(0)] * (DEG - len(c))
        self.c = c
    @staticmethod
    def const(a):
        return K([Fr(a)])
    def __add__(s, o):
        o = o if isinstance(o, K) else K.const(o)
        return K([a + b for a, b in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s):
        return K([-a for a in s.c])
    def __sub__(s, o):
        o = o if isinstance(o, K) else K.const(o)
        return K([a - b for a, b in zip(s.c, o.c)])
    def __rsub__(s, o):
        return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, K):
            o = Fr(o)
            return K([a * o for a in s.c])
        return K(pmul(trim(s.c), trim(o.c)) or [0])
    __rmul__ = __mul__
    def is_zero(s):
        return all(a == 0 for a in s.c)
    def inv(s):
        # extended Euclid on polynomials over Q
        a, b = trim(s.c), trim(FMON)
        if not a:
            raise ZeroDivisionError
        x0, x1 = [Fr(1)], []
        while len(b) > 0:
            q, r = pdivmod(a, b)
            a, b = b, r
            x0, x1 = x1, psub(x0, pmul(q, x1))
        # a is a nonzero constant (gcd), x0 * s == a  mod f
        return K(pscale(x0, 1 / a[0]))
    def __truediv__(s, o):
        o = o if isinstance(o, K) else K.const(o)
        return s * o.inv()
    def __eq__(s, o):
        o = o if isinstance(o, K) else K.const(o)
        return all(a == b for a, b in zip(s.c, o.c))
    def __hash__(s):
        return hash(tuple(s.c))

THETA = K([0, 1])

# interval refinement of theta
def refine_theta(lo, hi, steps):
    flo = peval(F, lo)
    for _ in range(steps):
        mid = (lo + hi) / 2
        fm = peval(F, mid)
        if fm == 0:
            return mid, mid
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return lo, hi

def interval_eval(coeffs, lo, hi):
    """interval enclosure of sum c_i X^i for X in [lo,hi], 0<lo"""
    L = U = Fr(0)
    for c in reversed(coeffs):
        cands = [L * lo, L * hi, U * lo, U * hi]
        L, U = min(cands) + c, max(cands) + c
    return L, U

TH_LO, TH_HI = None, None

def sign(k):
    if k.is_zero():
        return 0
    L, U = interval_eval(k.c, TH_LO, TH_HI)
    if L > 0:
        return 1
    if U < 0:
        return -1
    raise RuntimeError('sign undetermined, refine theta')

def approx(k):
    L, U = interval_eval(k.c, TH_LO, TH_HI)
    return (L + U) / 2, (U - L)

out = []
def log(*a):
    s = ' '.join(str(x) for x in a)
    print(s)
    out.append(s)

def main():
    global TH_LO, TH_HI
    log('=== 1. polynomial f and its root theta ===')
    fi, cont, den = int_poly(F)
    log('content of f (gcd of integer coefficients):', cont)
    log('primitive f (descending):', list(reversed(fi)))
    log('number of distinct real roots of f:', count_real_roots(F))
    log('roots of f in (I_LO, I_HI]:', count_roots(F, I_LO, I_HI))
    log('f(I_LO), f(I_HI) signs:', peval(F, I_LO) > 0, peval(F, I_HI) > 0)
    log('gcd(f, f\') degree (squarefree iff 0):', len(trim(sturm(F)[-1])) - 1)
    for p in [53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103]:
        ok, info = rabin_irreducible(list(F_int_for(p, fi)), p)
        if p == 53:
            log('Rabin test mod 53: leading coeff mod 53 =', f_coeffs_desc[0] % 53, '->', ok, info)
        else:
            log('Rabin test mod %d: irreducible=%s' % (p, ok))
    TH_LO, TH_HI = refine_theta(I_LO, I_HI, 400)
    log('theta in [%s ...] width %.3e' % (float(TH_LO), float(TH_HI - TH_LO)))

    log('=== 2. pencil, v = P(theta)^-1 b, E = b.v ===')
    X = THETA
    q = Fr
    P = [[K.const(q(527, 72)), K.const(q(121, 360)), K.const(q(-47, 108)), q(17, 12) + X * q(2, 3)],
         [K.const(q(121, 360)), K.const(q(6719, 1800)), q(263, 540) - X * q(2, 3), K.const(q(97, 900))],
         [K.const(q(-47, 108)), q(263, 540) - X * q(2, 3), K.const(q(503, 162)), K.const(q(-71, 270))],
         [q(17, 12) + X * q(2, 3), K.const(q(97, 900)), K.const(q(-71, 270)), K.const(q(1511, 450))]]
    bvec = [K.const(q(10, 3)), K.const(q(26, 15)), K.const(q(10, 9)), K.const(q(26, 15))]
    v = solve(P, bvec)
    x, z, u, w = v
    E = sum((bi * vi for bi, vi in zip(bvec, v)), K.const(0))
    log('E approx:', float(approx(E)[0]))
    log('zu - xw == 0 exactly:', (z * u - x * w).is_zero())
    for name, val in [('x', x), ('z', z), ('u', u), ('w', w)]:
        log('  %s ~ %.15f' % (name, float(approx(val)[0])))
    log('orders 0<z,u,w<x<1/2:', all(sign(t) > 0 for t in (z, u, w)) and all(sign(x - t) > 0 for t in (z, u, w)) and sign(K.const(q(1, 2)) - x) > 0)
    detP = det4(P)
    log('det P(theta) > 0:', sign(detP) > 0, float(approx(detP)[0]))
    tau = ((q(-371, 180) - X * q(2, 3)) * x + z * q(239, 180) + u * q(71, 54) - w * q(71, 90) + q(2, 3)) / (z * q(14, 3))
    log('tau approx:', float(approx(tau)[0]))
    alpha = x * q(1, 3) - z * q(1, 15) + u * q(1, 9) - w * q(1, 15)
    log('alpha approx:', float(approx(alpha)[0]))

    log('=== 3. D(X), N(X) versus Appendix A ===')
    PX = [[[q(527, 72)], [q(121, 360)], [q(-47, 108)], [q(17, 12), q(2, 3)]],
          [[q(121, 360)], [q(6719, 1800)], [q(263, 540), q(-2, 3)], [q(97, 900)]],
          [[q(-47, 108)], [q(263, 540), q(-2, 3)], [q(503, 162)], [q(-71, 270)]],
          [[q(17, 12), q(2, 3)], [q(97, 900)], [q(-71, 270)], [q(1511, 450)]]]
    bX = [[q(10, 3)], [q(26, 15)], [q(10, 9)], [q(26, 15)]]
    DX = pdet(PX)
    bord = [row + [bX[i]] for i, row in enumerate(PX)] + [bX + [[]]]
    NX = pscale(pdet(bord), -1)
    D_app = [q(1031582362, 4100625), q(-174008, 32805), q(-897968, 54675), q(2008, 3645), q(16, 81)]
    N_app = [q(3103180786, 4100625), q(-13675472, 820125), q(-1961504, 54675), q(1664, 729)]
    log('D(X) computed:', DX)
    log('D(X) == Appendix A:', DX == D_app)
    log('N(X) computed:', NX)
    log('N(X) == Appendix A:', NX == N_app)
    E2 = K(N_app) / K(D_app)
    log('E == N(theta)/D(theta):', E == E2)

    log('=== 4. minimal polynomial of E ===')
    pows = [K.const(1)]
    for _ in range(6):
        pows.append(pows[-1] * E)
    rank, null = nullspace_cols([pw.c for pw in pows])
    log('rank of [1,E,...,E^5] (6 columns):', rank_of([pw.c for pw in pows[:6]]))
    mp = null
    mp_int, _, _ = int_poly(mp)
    if mp_int[-1] < 0:
        mp_int = [-c for c in mp_int]
    PE = [73821674313221642562491608268800, -471818937572760788107900984344576,
          418574427939738130337171260945920, -147840623414847073728108325193408,
          24231561261935204053996864502853, -1774771675370671945918090770162,
          47397302270585949821003906173]
    log('computed primitive minimal polynomial (ascending):', mp_int)
    log('equals P_E of Appendix A:', mp_int == PE)
    pe_eval = sum((pows[i] * PE[i] for i in range(7)), K.const(0))
    log('P_E(E) == 0 in Q(theta):', pe_eval.is_zero())
    g = 0
    for c in PE:
        g = math.gcd(g, c)
    log('content of P_E:', g)
    for p in [53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]:
        ok, _ = rabin_irreducible(F_int_for(p, PE), p)
        if ok:
            log('P_E irreducible mod', p, '(certifies irreducibility over Q)')
            break
        else:
            log('P_E not irreducible mod', p, '(', ok, ')')
    PEq = [Fr(c) for c in PE]
    log('real roots of P_E:', count_real_roots(PEq), '; in (3,4]:', count_roots(PEq, Fr(3), Fr(4)))
    e_lo = Fr(3008137596435651957, 10 ** 18)
    e_hi = Fr(1504068798217825979, 5 * 10 ** 17)
    log('Appendix interval upper endpoint as /10^18:', e_hi * 10 ** 18)
    log('roots of P_E in Appendix interval:', count_roots(PEq, e_lo, e_hi))
    EL, EU = interval_eval(E.c, TH_LO, TH_HI)
    log('E enclosure from theta inside Appendix interval:', e_lo < EL and EU < e_hi)
    log('E ~', '%.25f' % float(EL))
    from decimal import Decimal, getcontext
    getcontext().prec = 40
    Ed = Decimal(EL.numerator) / Decimal(EL.denominator)
    Gam = Fr(2025, 524288)
    log('E (40 digits) =', Ed)
    log('C = Gamma*E =', Decimal(2025) / Decimal(524288) * Ed)
    log('Gamma == c^2/32 with c=45/128:', Fr(45, 128) ** 2 / 32 == Gam)
    M = sum(i * abs(PE[i]) * 5 ** (i - 1) for i in range(1, 7))
    log('Theorem height constant M = sum i|p_i|5^(i-1) ~ %.4e' % M)
    log('deg [Q(theta):Q]=6 and E generates: [Q(E):Q] =', 6 if mp_int == PE and len(PE) == 7 else '??')

    log('=== 5. labelled 48-vertex reconstruction ===')
    labelled_checks(x, z, u, w, tau, alpha, E, X)
    with open(__file__.replace('.py', '.out'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')

def F_int_for(p, fi):
    return [c % p for c in fi]

# ----------------------------------------------------------- linear algebra
def solve(A, b):
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if not M[r][col].is_zero())
        M[col], M[piv] = M[piv], M[col]
        inv = M[col][col].inv()
        M[col] = [e * inv for e in M[col]]
        for r in range(n):
            if r != col and not M[r][col].is_zero():
                fct = M[r][col]
                M[r] = [a - fct * c for a, c in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]

def det4(A):
    n = len(A)
    if n == 1:
        return A[0][0]
    tot = K.const(0)
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in A[1:]]
        term = A[0][j] * det4(minor)
        tot = tot + term if j % 2 == 0 else tot - term
    return tot

def pdet(A):
    n = len(A)
    if n == 1:
        return A[0][0]
    tot = []
    for j in range(n):
        if not A[0][j]:
            continue
        minor = [row[:j] + row[j + 1:] for row in A[1:]]
        term = pmul(A[0][j], pdet(minor))
        tot = padd(tot, term) if j % 2 == 0 else psub(tot, term)
    return tot

def rank_of(cols):
    rows = [[cols[j][i] for j in range(len(cols))] for i in range(len(cols[0]))]
    return rref(rows)[1]

def rref(rows):
    rows = [list(r) for r in rows]
    nr, nc = len(rows), len(rows[0])
    piv_cols = []
    r = 0
    for c in range(nc):
        p = next((i for i in range(r, nr) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]
        rows[r] = [e / pv for e in rows[r]]
        for i in range(nr):
            if i != r and rows[i][c] != 0:
                fct = rows[i][c]
                rows[i] = [a - fct * b for a, b in zip(rows[i], rows[r])]
        piv_cols.append(c)
        r += 1
        if r == nr:
            break
    return rows, len(piv_cols), piv_cols

def nullspace_cols(cols):
    rows = [[cols[j][i] for j in range(len(cols))] for i in range(len(cols[0]))]
    R, rank, pc = rref(rows)
    free = [c for c in range(len(cols)) if c not in pc]
    fc = free[0]
    vec = [Fr(0)] * len(cols)
    vec[fc] = Fr(1)
    for i, c in enumerate(pc):
        vec[c] = -R[i][fc]
    return rank, vec

# ------------------------------------------------- labelled reconstruction
def labelled_checks(x, z, u, w, tau, alpha, E, X):
    q = Fr
    popA = [3, 3, 9, 1]
    popS = [4, 2, 8, 2]
    cats = []
    for mode in range(3):
        pop = popA if mode < 2 else popS
        lab = []
        for c, n in enumerate(pop):
            lab += [c] * n
        cats.append(lab)
    charge = [q(-4, 9), q(5, 9), q(-2, 15), q(13, 15)]
    high = lambda c: c >= 2
    rawA = [K.const(0), x, K.const(0), z]
    rawS = [K.const(0), u, K.const(0), w]
    pot = []   # pot[mode][cat]
    for mode in range(3):
        raw = rawA if mode < 2 else rawS
        pop = popA if mode < 2 else popS
        mean = sum((raw[c] * pop[c] for c in range(4)), K.const(0)) * q(1, 16)
        pot.append([raw[c] - mean + alpha * ((1 if high(c) else 0) - q(5, 8)) for c in range(4)])
    # potential in U ?
    for mode in range(3):
        pop = popA if mode < 2 else popS
        s = sum((pot[mode][c] * pop[c] for c in range(4)), K.const(0))
        assert s.is_zero(), 'potential not centred'
    log('physical potential centred in every mode: True')
    # delta centred and global high sum
    for mode in range(3):
        pop = popA if mode < 2 else popS
        assert sum(charge[c] * pop[c] for c in range(4)) == 0
    assert sum(charge[c] * (popA[c] * 2 + popS[c]) for c in (2, 3)) == 0
    nrm = sum(charge[c] ** 2 * (2 * popA[c] + popS[c]) for c in range(4))
    log('delta: centred by mode, zero global high sum; ||delta||^2 =', nrm)

    def orbit(cell):
        ca, cb, cs = cell
        hA = [high(ca), high(cb)]
        hs = high(cs)
        layer = hA[0] + hA[1] + hs
        if layer == 1:
            if hs:
                n = (ca == 1) + (cb == 1)
                return ('D1', n, int(cs == 3))
            lowc, highc = (cb, ca) if hA[0] else (ca, cb)
            return ('C1', int(lowc == 1), int(highc == 3), int(cs == 1))
        if layer == 2:
            if hs:
                lowc, highc = (cb, ca) if hA[0] else (ca, cb)
                return ('C2', int(highc == 3), int(lowc == 1), int(cs == 3))
            n = (ca == 3) + (cb == 3)
            return ('D2', n, int(cs == 1))
        return None

    T1 = {('C1', 1, 0, 0): q(17, 15) + X, ('C1', 0, 1, 0): q(1, 5) - X, ('C1', 0, 0, 1): q(2, 3) - X,
          ('C1', 0, 1, 1): X, ('D1', 1, 0): K.const(q(4, 5)), ('D1', 0, 1): q(2, 15) + X,
          ('D1', 1, 1): q(1, 15) - X}
    T2 = {('C2', 0, 0, 0): tau + q(1, 5), ('C2', 0, 0, 1): K.const(q(2, 5)), ('C2', 0, 1, 0): K.const(1),
          ('C2', 1, 0, 0): q(2, 5) - tau, ('D2', 0, 0): q(2, 3) - tau, ('D2', 0, 1): K.const(q(1, 3)),
          ('D2', 1, 0): tau}
    vals = {}
    for k, v in T1.items():
        vals[k] = v * q(2, 3)
    for k, v in T2.items():
        vals[k] = v * q(14, 3)
    pos = all(sign(v) > 0 for v in vals.values())
    log('all 14 orbit masses strictly positive:', pos)
    tot1 = sum((vals[k] for k in T1), K.const(0)); tot2 = sum((vals[k] for k in T2), K.const(0))
    log('layer masses:', tot1 == 2, tot2 == 14)
    # enumerate labelled cells
    cells = list(product(range(16), repeat=3))
    orb_count = {}
    permitted = 0
    for c in cells:
        cc = (cats[0][c[0]], cats[1][c[1]], cats[2][c[2]])
        o = orbit(cc)
        if o is None:
            continue
        permitted += 1
        orb_count[o] = orb_count.get(o, 0) + 1
    log('permitted cells (layers 1,2):', permitted, '; number of orbits:', len(orb_count))
    cellmass = {o: vals[o] * q(1, orb_count[o]) for o in vals}
    support = [c for c in cells if orbit((cats[0][c[0]], cats[1][c[1]], cats[2][c[2]])) in cellmass]
    log('support size:', len(support))
    log('orbit cell counts:', {str(k): v for k, v in sorted(orb_count.items())})
    # margins by (mode,label,layer): accumulate integer counts per orbit then multiply
    from collections import defaultdict
    deg = defaultdict(lambda: defaultdict(int))
    for c in support:
        cc = (cats[0][c[0]], cats[1][c[1]], cats[2][c[2]])
        o = orbit(cc)
        layer = 1 if o[0] in ('C1', 'D1') else 2
        for mode in range(3):
            deg[(mode, c[mode], layer)][o] += 1
    ok = True
    for mode in range(3):
        for i in range(16):
            cat = cats[mode][i]
            u1 = q(1, 15) if high(cat) else q(2, 9)
            for layer, target in ((1, u1), (2, 1 - u1)):
                d = sum((cellmass[o] * n for o, n in deg[(mode, i, layer)].items()), K.const(0))
                if not d == target:
                    ok = False
    log('96 labelled layer margins exact:', ok)
    # stationarity (L_B p)_v = sum_e B_e sum_{w in e, w!=v} (p_v - p_w)
    acc = defaultdict(lambda: defaultdict(int))
    for c in support:
        cc = (cats[0][c[0]], cats[1][c[1]], cats[2][c[2]])
        o = orbit(cc)
        for mode in range(3):
            others = tuple((m2, cc[m2]) for m2 in range(3) if m2 != mode)
            acc[(mode, c[mode])][(o, others)] += 1
    ok = True
    for mode in range(3):
        for i in range(16):
            cat = cats[mode][i]
            pv = pot[mode][cat]
            s = K.const(0)
            for (o, others), n in acc[(mode, i)].items():
                diff = pv * 2 - pot[others[0][0]][others[0][1]] - pot[others[1][0]][others[1][1]]
                s = s + cellmass[o] * diff * n
            if not s == charge[cat]:
                ok = False
    log('48 stationarity equations L_B* p = delta exact:', ok)
    dp = K.const(0)
    for mode in range(3):
        for i in range(16):
            dp = dp + pot[mode][cats[mode][i]] * charge[cats[mode][i]]
    log('delta.p == E exactly:', dp == E)
    # connectivity of support graph
    parent = list(range(48))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for c in support:
        vs = [16 * m + c[m] for m in range(3)]
        for a in vs[1:]:
            ra, rb = find(vs[0]), find(a)
            parent[ra] = rb
    log('support connects the 48 vertices:', len({find(a) for a in range(48)}) == 1)
    # dual certificate: prices pi[layer][mode][cat], equality on support, >= off support
    unknowns = [(layer, mode, cat) for layer in (1, 2) for mode in range(3) for cat in range(4)]
    idx = {k: i for i, k in enumerate(unknowns)}
    patt = {}
    for cc in product(range(4), repeat=3):
        o = orbit(cc)
        if o is None:
            continue
        s = pot[0][cc[0]] + pot[1][cc[1]] + pot[2][cc[2]]
        layer = 1 if o[0] in ('C1', 'D1') else 2
        patt[cc] = (o, layer, s * s)
    rows = []
    rhs = []
    for cc, (o, layer, s2) in patt.items():
        if o in cellmass:
            r = [K.const(0)] * len(unknowns)
            for mode in range(3):
                r[idx[(layer, mode, cc[mode])]] = K.const(1)
            rows.append(r)
            rhs.append(s2)
    sol, nullvecs = solve_general(rows, rhs, len(unknowns))
    log('dual system: %d equations, %d unknowns, nullity %d' % (len(rows), len(unknowns), len(nullvecs)))
    # the off-support slack must be invariant under null directions
    inv_ok = True
    for nv in nullvecs:
        for cc, (o, layer, s2) in patt.items():
            if o in cellmass:
                continue
            ch = sum(nv[idx[(layer, mode, cc[mode])]] for mode in range(3))
            if ch != 0:
                inv_ok = False
    log('off-support slacks invariant under the null space (gauge only):', inv_ok)
    slacks = {}
    for cc, (o, layer, s2) in patt.items():
        lin = sum((sol[idx[(layer, mode, cc[mode])]] for mode in range(3)), K.const(0))
        sl = s2 - lin
        if o in cellmass:
            assert sl.is_zero(), ('support equality fails', cc)
        else:
            if o in slacks:
                assert slacks[o] == sl, 'slack not orbit-invariant'
            slacks[o] = sl
    log('equality on all support patterns: True; off-support orbits:', len(slacks))
    text = {('C1', 0, 0, 0): z * u, ('C1', 1, 1, 0): z * (x - u), ('C1', 1, 0, 1): u * (x - z),
            ('C1', 1, 1, 1): x * (z + u) - z * u, ('D1', 0, 0): z * u, ('D1', 2, 0): x * (x - w),
            ('D1', 2, 1): x * x,
            ('C2', 1, 1, 0): z * x, ('C2', 1, 0, 1): z * w, ('C2', 0, 1, 1): x * w,
            ('C2', 1, 1, 1): z * (x + w) + x * w, ('D2', 1, 1): z * u, ('D2', 2, 0): z * z,
            ('D2', 2, 1): z * z + z * u * 2}
    allpos = True
    for o, sl in sorted(slacks.items()):
        ratio_ok = (sl == text[o] * 2) if o in text else None
        sg = sign(sl)
        allpos = allpos and sg > 0
        log('  slack %-16s ~ %.6e  positive=%s  equals 2*(text slack)=%s' % (str(o), float(approx(sl)[0]), sg > 0, ratio_ok))
    log('all 14 off-support slacks strictly positive:', allpos)

def solve_general(rows, rhs, n):
    """rows: list of list of K, return particular solution (free vars = 0) and null basis (rational)"""
    # coefficients are 0/1 rationals: do rref with K entries
    M = [list(r) + [b] for r, b in zip(rows, rhs)]
    nr = len(M)
    pc = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, nr) if not M[i][c].is_zero()), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = M[r][c].inv()
        M[r] = [e * inv for e in M[r]]
        for i in range(nr):
            if i != r and not M[i][c].is_zero():
                fct = M[i][c]
                M[i] = [a - fct * b for a, b in zip(M[i], M[r])]
        pc.append(c)
        r += 1
    for i in range(r, nr):
        assert M[i][n].is_zero(), 'inconsistent dual system'
    sol = [K.const(0)] * n
    for i, c in enumerate(pc):
        sol[c] = M[i][n]
    free = [c for c in range(n) if c not in pc]
    nulls = []
    for fc in free:
        vec = [Fr(0)] * n
        vec[fc] = Fr(1)
        for i, c in enumerate(pc):
            e = M[i][fc]
            assert all(t == 0 for t in e.c[1:])
            vec[c] = -e.c[0]
        nulls.append(vec)
    return sol, nulls

if __name__ == '__main__':
    main()
