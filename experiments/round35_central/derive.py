"""Exact central P10/P10 matrices; no numerical optimization or IG class scan."""
from fractions import Fraction as F
from pathlib import Path
import json
import signal
import sys
import time


def outer(v):
    return [[a*b for b in v] for a in v]


def add(matrix, row, scale):
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            matrix[i][j] += scale*row[i]*row[j]


def matrices(l, r, f, g, s, theta=F(0), eta=F(0), kappa=F(0)):
    l, r, f, g, s, theta, eta, kappa = map(F, (l, r, f, g, s, theta, eta, kappa))
    a = l*f+s/3; b = r*g-s/3
    al = (a-s)/l; rh = (b+s)/r
    alpha = a/l; rho = b/r
    t1 = (2*l-r)/3; t2 = (2*r-l)/3
    nu1 = 4*alpha-2+2*rho+2*al-theta
    nu2 = 4*rho-4+2*alpha+2*rh
    v1 = nu1+rh-1; v2 = nu2+al-1
    populations = (l-a, a, r-b, b, l-a+s, a-s, r-b-s, b+s)
    raw = ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0),
           (0, 1, 1, 0, 0), (0, 0, 0, 0, 0), (0, 0, 0, 1, 0),
           (0, 0, 0, 0, 0), (0, 0, 0, 0, 1))
    orbits = []
    def column(layer, A, S, weight):
        counts = [F(0)]*8
        for i in A:
            counts[i] += 1
        counts[4+S] += 1
        orbits.append(dict(layer=layer, counts=counts, weight=weight))
    # Hard cube 1000, normalized by t1.
    q = {(0, 0): 2-2*rho-2*al+theta, (1, 0): 2*rho-theta,
         (0, 1): 2*al-theta, (1, 1): theta}
    for (J, K), weight in q.items():
        I = int(J == K == 0)
        column(1, (I, 2+J), K, t1*weight)
    # P10 lines, S high.
    for n, L, weight in ((1, 0, 1-rh-eta), (2, 0, eta),
                         (0, 1, rh-v1+eta), (1, 1, v1-eta)):
        column(1, tuple([1]*n+[0]*(2-n)), 2+L, t1*weight)
    # Soft cube, all marked count two, triangle 110,101,011.
    for I, J, K, weight in ((1, 1, 0, 2-2*rh), (1, 0, 1, 2-2*alpha),
                            (0, 1, 1, 2*alpha+2*rh-2)):
        column(2, (J, 2+I), 2+K, t2*weight)
    # Soft P10 lines, S low.
    for n, L, weight in ((1, 0, 1-al-kappa), (2, 0, kappa),
                         (0, 1, al-v2+kappa), (1, 1, v2-kappa)):
        column(2, tuple([3]*n+[2]*(2-n)), L, t2*weight)
    matrix = [[F(0)]*5 for _ in range(5)]
    for i, (n, row) in enumerate(zip(populations, raw)):
        add(matrix, row, 3*n*(2 if i < 4 else 1))
    for orbit in orbits:
        row = [sum(c*v[j] for c, v in zip(orbit['counts'], raw)) for j in range(5)]
        add(matrix, row, -orbit['weight'])
    m = l+r
    U = (a, r, b, -(a-s), -(b+s))
    V = (-2*r*a, 2*r*l, 2*l*b, -r*(a-s), l*(b+s))
    lam = 2*m*m/(3*l*r)
    add(matrix, U, -2/m)
    add(matrix, V, -lam/(3*m*r*l))
    linear = (2*a*(1-f), -2*s/3, 2*b*(1-g), (a-s)*(1-f), (b+s)*(1-g))
    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 1), (1, 0, 0))
    projected = [[sum(basis[a][i]*matrix[a][b]*basis[b][j] for a in range(5) for b in range(5))
                  for j in range(3)] for i in range(3)]
    bprojected = [sum(basis[a][i]*linear[a] for a in range(5)) for i in range(3)]
    return dict(matrix=matrix, linear=linear, projected=projected, projected_linear=bprojected,
                orbits=orbits, populations=populations, nu1=nu1, nu2=nu2)


def padd(a, b):
    out = [F(0)]*max(len(a), len(b))
    for i, x in enumerate(a): out[i] += x
    for i, x in enumerate(b): out[i] += x
    return out


def pmul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i+j] += x*y
    return out


def pscale(a, scale):
    return [x*scale for x in a]


def diff(a):
    return [i*x for i, x in enumerate(a)][1:]


def stratum(l, r, f, g, s):
    doc = matrices(l, r, f, g, s)
    vector = ((F(1),), (F(1), F(0), F(-1)), (F(0), F(1)))
    A = [F(0)]*5; B = [F(0)]*3
    for i in range(3):
        B = padd(B, pscale(vector[i], doc['projected_linear'][i]))
        for j in range(3):
            A = padd(A, pscale(pmul(vector[i], vector[j]), doc['projected'][i][j]))
    C = padd(pscale(pmul(diff(B), A), F(2)), pscale(pmul(B, diff(A)), F(-1)))
    return dict(A=A, B=B, critical=C)


def build():
    # Algebraic interpolation only: coefficients have Laurent support n,1,1/n.
    # These fractional populations are NOT claimed as IG instances.
    f = F(1, 9); g = F(14, 15)
    docs = {n: stratum(3*n, 5*n, f, g, 1) for n in (1, 2, 3)}
    result = dict(schema='finite-causal/central-hard-derivation/v1',
                  branch='1000 / all-M2 soft triangle / P10 P10 / u=z,w=x',
                  fractions=[f, g], ratio=[3, 5], coefficients={})
    for key in ('A', 'B'):
        family = []
        for j in range(len(docs[1][key])):
            v1, v2, v3 = (docs[n][key][j] for n in (1, 2, 3))
            lead = (3*v3-4*v2+v1)/2
            pole = 2*(v2-v1-lead)*(-1)
            constant = v1-lead-pole
            family.append([lead, constant, pole])
        result['coefficients'][key] = family
    # A fourth evaluation verifies the recovered Laurent identity numerically
    # in exact rationals, separately from the universal derivation in the proof.
    extra = stratum(12, 20, f, g, 1)
    for key, family in result['coefficients'].items():
        assert [4*a+b+c/4 for a, b, c in family] == extra[key]
    result['interpolation_checks'] = 8
    return result


if __name__ == '__main__':
    signal.alarm(580)
    start = time.monotonic()
    Path(sys.argv[1]).write_text(json.dumps(build(), default=str, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(status='constructed', seconds=time.monotonic()-start)))
