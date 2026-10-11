"""Collision model reconstructed from pair differences, independently of45.

Sparse variables (alpha,rho,p,q,lambda). Mhat=9pq(p+q) M,
bhat=3pq b. The free directions theta,eta,kappa are all retained.
Only frozen sparse rational arithmetic is imported.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round39_central'))
from polynomial_exact import constant, variable, plus, times, scaled, diff

RAW = ((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
       (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))


def build(s):
    assert s in (-1, 1)
    alpha, rho, p, q, lam = [variable(i) for i in range(5)]
    one = constant(1)
    alpha_s, rho_s = plus(alpha, scaled(p,-s)), plus(rho,scaled(q,s))
    total = plus(p,q)
    tau = scaled(times(total,plus(scaled(q,2),scaled(p,-1))),3)
    sigma = scaled(times(total,plus(scaled(p,2),scaled(q,-1))),3)
    cube00 = plus(constant(2),scaled(rho,-2),scaled(alpha_s,-2))
    v0 = plus(scaled(alpha,4),scaled(cube00,-1),rho_s,constant(-1))
    v2 = plus(scaled(rho,4),alpha_s,constant(-3))
    # Entries: labelled category triple, base mass, theta/eta/kappa slope.
    hard = [
        ((1,2,4),cube00,(1,0,0)), ((0,3,4),scaled(rho,2),(-1,0,0)),
        ((0,2,5),scaled(alpha_s,2),(-1,0,0)), ((0,3,5),{},(1,0,0)),
        ((1,0,6),plus(one,scaled(rho_s,-1)),(0,-1,0)),
        ((1,1,6),{},(0,1,0)),
        ((0,0,7),plus(rho_s,scaled(v0,-1)),(1,1,0)),
        ((1,0,7),v0,(-1,-1,0)),
    ]
    soft = [
        ((0,3,6),scaled(plus(one,scaled(alpha,-1),scaled(rho_s,-1)),2),(0,0,0)),
        ((1,3,6),scaled(alpha,2),(0,0,0)),
        ((0,3,7),scaled(rho_s,2),(0,0,0)),
        ((3,2,4),plus(one,scaled(alpha_s,-1)),(0,0,-1)),
        ((3,3,4),{},(0,0,1)),
        ((2,2,5),plus(alpha_s,scaled(v2,-1)),(0,0,1)),
        ((3,2,5),v2,(0,0,-1)),
    ]
    matrices = [[[{} for _ in range(5)] for _ in range(5)] for _ in range(4)]

    def outer(matrix, row, weight):
        for i,j in product(range(5),repeat=2):
            if row[i] and row[j]:
                matrix[i][j] = plus(matrix[i][j],scaled(weight,row[i]*row[j]))

    for cells,factor in ((hard,tau),(soft,sigma)):
        for word,base,slopes in cells:
            for i,j in combinations(word,2):
                row = tuple(RAW[i][k]-RAW[j][k] for k in range(5))
                outer(matrices[0],row,times(factor,base))
                for direction,slope in enumerate(slopes,1):
                    if slope:
                        outer(matrices[direction],row,scaled(factor,slope))
    pq = times(p,q)
    u = [times(alpha,q),p,times(rho,p),scaled(times(alpha_s,q),-1),scaled(times(rho_s,p),-1)]
    v = [scaled(alpha,-2),constant(2),scaled(rho,2),scaled(alpha_s,-1),rho_s]
    for row,factor in ((u,constant(-18)),(v,scaled(times(total,total),-2))):
        for i,j in product(range(5),repeat=2):
            matrices[0][i][j] = plus(matrices[0][i][j],times(factor,row[i],row[j]))
    fa = plus(constant(3),scaled(alpha,-3),scaled(p,s))
    gr = plus(constant(3),scaled(rho,-3),scaled(q,-s))
    linear = [scaled(times(q,alpha,fa),2),scaled(pq,-2*s),
              scaled(times(p,rho,gr),2),times(q,alpha_s,fa),times(p,rho_s,gr)]
    a = [one,plus(one,scaled(times(lam,lam),-1)),lam,lam,one]
    dot = lambda left,right: plus(*(times(x,y) for x,y in zip(left,right)))
    ma = [dot(row,a) for row in matrices[0]]
    aa = dot(a,ma)
    bb = scaled(times(total,dot(linear,a)),3)
    critical = plus(scaled(times(diff(bb),aa),2),scaled(times(bb,diff(aa)),-1))
    qform = plus(scaled(times(plus(scaled(q,2),scaled(p,-1),times(plus(scaled(q,4),p),lam)),bb),2),
                 scaled(times(q,aa),-3))
    jform = plus(scaled(times(q,lam,critical),3),
                 scaled(times(bb,plus(one,scaled(lam,-2),times(lam,lam)),qform),-2))
    return dict(s=s,M=matrices[0],Mt=matrices[1],Me=matrices[2],Mk=matrices[3],
                b=linear,hard=hard,soft=soft,alphaS=alpha_s,rhoS=rho_s,
                tau=tau,sigma=sigma,v0=v0,v2=v2,a=a,A=aa,B=bb,C=critical,Q=qform,J=jform)
