"""Independent exact (Fraction) re-derivation of the Appendix N / FD circuit
classification from the stated data only (supplement lines 4551-4618, FD.2):
 cube columns (I,J,K) in {0,1}^3 with margin function c_l + pi*I + kappa*J + rho*K,
 line columns (n,L) in {0,1,2}x{0,1} with margin function c_h + pi*n + theta*L.
 costs f(I,J,K)=xz IJ + xu IK + zu JK ;  g(n,L)= x^2[n=2] - xy n + xw nL.
Checks: rank 6; number of circuits per family (claimed 12,8,11,24,60 = 115);
circuit quadratic forms; the 60 tetrahedron-line forms are nonzero rational
multiples of Phi = beta + x(y - wL - eps x); the 5-point forms; 10 of 16
patterns have D != 0; tightness/exposability for x,z,u>0 (only 1000, 1110).
"""
from fractions import Fraction as Fr
from itertools import combinations, product
import random

cube = [('c', I, J, K) for I in (0, 1) for J in (0, 1) for K in (0, 1)]
line = [('l', n, L) for n in (0, 1, 2) for L in (0, 1)]
cols = cube + line
def vec(c):
    if c[0] == 'c': return [1, 0, c[1], c[2], c[3], 0]
    return [0, 1, c[1], 0, 0, c[2]]

def rank(rows):
    M = [[Fr(v) for v in r] for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for j in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][j] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][j] != 0:
                f = M[i][j] / M[rk][j]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def kernel_vec(S):
    # columns S (list of col), return a kernel vector of the 6 x |S| matrix (circuit => 1-dim)
    A = [[Fr(vec(c)[i]) for c in S] for i in range(6)]
    nS = len(S); M = [r[:] for r in A]; pivcols = []; rk = 0
    for j in range(nS):
        piv = next((i for i in range(rk, 6) if M[i][j] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        M[rk] = [a / M[rk][j] for a in M[rk]]
        for i in range(6):
            if i != rk and M[i][j] != 0:
                f = M[i][j]; M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        pivcols.append(j); rk += 1
    free = [j for j in range(nS) if j not in pivcols]
    assert len(free) == 1
    fj = free[0]; v = [Fr(0)] * nS; v[fj] = Fr(1)
    for r, pc in enumerate(pivcols): v[pc] = -M[r][fj]
    return v

print('rank of all 14 columns:', rank([vec(c) for c in cols]))
circuits = []
for size in range(2, 8):
    for S in combinations(cols, size):
        if rank([vec(c) for c in S]) != size - 1: continue
        if all(rank([vec(c) for c in S if c != d]) == size - 1 for d in S):
            circuits.append(S)
print('total circuits:', len(circuits))

# polynomial arithmetic: dict monomial(tuple exps over x,y,z,u,w) -> Fraction
VARS = 'xyzuw'
def mono(**e): return tuple(e.get(v, 0) for v in VARS)
def cost(c):
    p = {}
    def add(m, a):
        p[m] = p.get(m, 0) + Fr(a)
    if c[0] == 'c':
        I, J, K = c[1:]
        if I * J: add(mono(x=1, z=1), 1)
        if I * K: add(mono(x=1, u=1), 1)
        if J * K: add(mono(z=1, u=1), 1)
    else:
        n, L = c[1:]
        if n == 2: add(mono(x=2), 1)
        if n: add(mono(x=1, y=1), -n)
        if n * L: add(mono(x=1, w=1), n)
    return p
def form(S):
    v = kernel_vec(list(S)); p = {}
    for c, a in zip(S, v):
        for m, b in cost(c).items(): p[m] = p.get(m, 0) + a * b
    return {m: a for m, a in p.items() if a != 0}

def family(S):
    nc = sum(1 for c in S if c[0] == 'c'); nl = len(S) - nc
    if nl == 0: return 'cube4' if nc == 4 else ('cube5' if nc == 5 else f'cube{nc}')
    if nc == 0: return 'lines'
    cubes = [c for c in S if c[0] == 'c']
    if nc == 2: return 'mixed_fibre'
    if nc == 4: return 'mixed_tetra'
    return f'mixed_{nc}'
from collections import Counter
fam = Counter(family(S) for S in circuits)
print('families:', dict(fam))

def proportional(p, q):
    keys = set(p) | set(q)
    ratio = None
    for k in keys:
        a, b = p.get(k, 0), q.get(k, 0)
        if (a == 0) != (b == 0): return None
        if a == 0: continue
        r = a / b
        if ratio is None: ratio = r
        elif r != ratio: return None
    return ratio

bad = 0; ok = 0
for S in circuits:
    if family(S) != 'mixed_tetra': continue
    cubes = {(c[2], c[3]): c[1] for c in S if c[0] == 'c'}
    I00, I10, I01, I11 = cubes[(0, 0)], cubes[(1, 0)], cubes[(0, 1)], cubes[(1, 1)]
    D = I00 - I10 - I01 + I11; a = I11 - I10; b = I11 - I01
    lines_ = sorted((c[1], c[2]) for c in S if c[0] == 'l')
    (n0, L0), (n1, L1) = lines_; assert L0 == L1
    eps = Fr((1 if n1 == 2 else 0) - (1 if n0 == 2 else 0), n1 - n0)
    # Phi*D = zu + a xz + b xu + D x(y - wL - eps x)
    Phi = {}
    def add(m, v):
        Phi[m] = Phi.get(m, 0) + Fr(v)
    add(mono(z=1, u=1), 1); add(mono(x=1, z=1), a); add(mono(x=1, u=1), b)
    add(mono(x=1, y=1), D); add(mono(x=1, w=1), -D * L0); add(mono(x=2), -D * eps)
    Phi = {k: v for k, v in Phi.items() if v != 0}
    r = proportional(form(S), Phi)
    if r is None: bad += 1
    else: ok += 1
print(f'tetra-line forms proportional to D*Phi: {ok} ok, {bad} not')
print('patterns with D!=0:', sum(1 for p in product((0, 1), repeat=4) if p[0] - p[1] - p[2] + p[3] != 0))
print('5-point cube forms (up to scaling):')
for S in circuits:
    if family(S) == 'cube5':
        f = form(S); mx = max(abs(v) for v in f.values())
        print('   ', [c[1:] for c in S], {''.join(f'{VARS[i]}^{e}' if e > 1 else VARS[i] for i, e in enumerate(k) if e): v / mx for k, v in f.items()})
# exposability: for x,z,u>0 and pi real, a cube column (I,J,K) tight requires
# I=1 -> t<=pi, I=0 -> t>=pi with t=xzJ+xuK.  Which D!=0 patterns admit some pi?
rnd = random.Random(3); feas = Counter()
for trial in range(4000):
    x, z, u = (Fr(rnd.randint(1, 50), rnd.randint(1, 50)) for _ in range(3))
    for p in product((0, 1), repeat=4):
        I = dict(zip([(0, 0), (1, 0), (0, 1), (1, 1)], p))
        if p[0] - p[1] - p[2] + p[3] == 0: continue
        lo, hi = None, None
        for (J, K), Iv in I.items():
            t = x * z * J + x * u * K
            if Iv == 1: lo = t if lo is None else max(lo, t)
            else: hi = t if hi is None else min(hi, t)
        if lo is None or hi is None or lo <= hi: feas[''.join(map(str, p))] += 1
print('D!=0 patterns (I00 I10 I01 I11) admitting a tight face for some x,z,u>0:', dict(feas))
