"""Polynomial reconstruction with positive denominator clearing.

Variables (l,r,a,b,lambda), s fixed. dM=9(l+r)l^2r^2,
db=3lr; the original energy is (l+r) Ntilde/Dtilde.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from phase_tables import supports,solve_affine
from stationarity import RAW,orbit


from polynomial_exact import ZERO,constant,variable,plus,times,scaled,diff,evaluate,divide_linear


def mass_numerator(row,l,r,a,b,s):
    # lr times an affine expression in (1,alpha,rho,alpha_s,rho_s).
    q0,qa,qb,qas,qbs=row
    return plus(scaled(times(l,r),q0),scaled(times(r,a),qa+qas),scaled(times(l,b),qb+qbs),scaled(l,s*qbs),scaled(r,-s*qas))


def cleared(motif,ordering,triangle,phase,s):
    l,r,a,b,lam=[variable(i) for i in range(5)];one=constant(1);m=plus(l,r)
    _,cells=supports(motif,ordering,triangle,phase);_,weights,kernel,residual=solve_affine(cells)
    dM=scaled(times(m,l,l,r,r),9);M=[[{} for _ in range(5)] for _ in range(5)]
    def outer(row,weight):
        for i,j in product(range(5),repeat=2):
            if row[i] and row[j]:M[i][j]=plus(M[i][j],scaled(weight,F(row[i])*row[j]))
    pop=[plus(l,scaled(a,-1)),a,plus(r,scaled(b,-1)),b,plus(l,scaled(a,-1),constant(s)),plus(a,constant(-s)),plus(r,scaled(b,-1),constant(-s)),plus(b,constant(s))]
    for i,p in enumerate(pop):outer(RAW[i],scaled(times(dM,p),3*(2 if i<4 else 1)))
    hard_cube=[([1,0,0],[2,0,-2,-2,0]),([0,1,0],[0,0,2,0,0]),([0,0,1],[0,0,0,2,0]),([0,1,1],[0,0,0,0,0])]
    if motif=='1110':hard_cube[0][0][0]=1;hard_cube[1][0][0]=1;hard_cube[2][0][0]=1
    # theta=0; the fourth hard cube word has I=0 for both motifs.
    qI=[F(0)]*5
    for indices,row in hard_cube:
        I,J,K=indices
        if I:qI=[x+y for x,y in zip(qI,row)]
        cell=orbit(1,'cube',indices,F(0));qn=mass_numerator(row,l,r,a,b,s)
        outer(cell['row'],scaled(times(m,l,r,plus(scaled(l,2),scaled(r,-1)),qn),-3))
    line_n=[-v for v in qI];line_n[1]+=4
    v=list(line_n);v[0]-=1;v[4]+=1
    rows=[([1,0],[1,0,0,0,-1]),([2,0],[0]*5),([0,1],[F(0),0,0,0,1]),([1,1],v)]
    rows[2]=(rows[2][0],[x-y for x,y in zip(rows[2][1],v)])
    for indices,row in rows:
        cell=orbit(1,'line',indices,F(0));qn=mass_numerator(row,l,r,a,b,s)
        outer(cell['row'],scaled(times(m,l,r,plus(scaled(l,2),scaled(r,-1)),qn),-3))
    for (kind,indices),row in zip(cells,weights):
        cell=orbit(2,kind,indices,F(0));qn=mass_numerator(row,l,r,a,b,s)
        outer(cell['row'],scaled(times(m,l,r,plus(scaled(r,2),scaled(l,-1)),qn),-3))
    U=[a,r,b,plus(scaled(a,-1),constant(s)),plus(scaled(b,-1),constant(-s))]
    V=[scaled(times(r,a),-2),scaled(times(r,l),2),scaled(times(l,b),2),scaled(times(r,plus(a,constant(-s))),-1),times(l,plus(b,constant(s)))]
    for row,weight in [(U,scaled(times(l,l,r,r),-18)),(V,scaled(times(m,m),-2))]:
        for i,j in product(range(5),repeat=2):M[i][j]=plus(M[i][j],times(weight,row[i],row[j]))
    al=plus(scaled(l,3),scaled(a,-3),constant(s));br=plus(scaled(r,3),scaled(b,-3),constant(-s))
    b5=[scaled(times(r,a,al),2),scaled(times(l,r),-2*s),scaled(times(l,b,br),2),times(r,plus(a,constant(-s)),al),times(l,plus(b,constant(s)),br)]
    P=[(one,{}),(one,scaled(lam,-1)),(lam,{}),({},one),(one,{})] if motif=='1000' else [(one,{}),(plus(one,scaled(lam,-1)),plus(constant(-1),lam)),(lam,{}),({},one),(one,{})]
    K=[[plus(*[times(M[i][j],P[i][u],P[j][v]) for i,j in product(range(5),repeat=2)]) for v in range(2)] for u in range(2)]
    d=[plus(*[times(b5[i],P[i][u]) for i in range(5)]) for u in range(2)]
    D=plus(times(K[0][0],K[1][1]),scaled(times(K[0][1],K[0][1]),-1))
    NX=plus(times(K[1][1],d[0]),scaled(times(K[0][1],d[1]),-1))
    NU=plus(times(K[0][0],d[1]),scaled(times(K[0][1],d[0]),-1))
    N=plus(times(d[0],NX),times(d[1],NU))
    critical=plus(times(diff(N),D),scaled(times(N,diff(D)),-1))
    return {'K':K,'d':d,'D':D,'N':N,'NX':NX,'NU':NU,'critical':critical,'dM':dM,'soft_consistency':residual}


def strip_monomial(p):
    minima=tuple(min(k[i] for k in p) for i in range(5))
    return {tuple(k[i]-minima[i] for i in range(5)):v for k,v in p.items()},minima


def bernstein_lambda(p,degree=6):
    out=[]
    for i in range(degree+1):
        q={}
        for k,v in p.items():
            j=k[4]
            if j<=i:
                key=k[:4]+(0,);q[key]=q.get(key,0)+v*F(comb(i,j),comb(degree,j))
        out.append({k:v for k,v in q.items() if v})
    return out


def simplify_energy(N,D):
    common=tuple(min(min(k[i] for k in N),min(k[i] for k in D)) for i in range(5))
    N={tuple(k[i]-common[i] for i in range(5)):v for k,v in N.items()}
    D={tuple(k[i]-common[i] for i in range(5)):v for k,v in D.items()}
    factors=[]
    for ci,cj in [(F(1),F(1)),(F(2),F(-1)),(F(-1),F(2))]:
        while True:
            qn,rn=divide_linear(N,0,1,ci,cj);qd,rd=divide_linear(D,0,1,ci,cj)
            if rn or rd:break
            N,D=qn,qd;factors.append([str(ci),str(cj)])
    return N,D,common,factors


def inverse_size_coordinates(p,clearing_l,clearing_r):
    """Substitute l=1/p,r=1/q,a=alpha/p,b=rho/q and clear powers.

    Returned variables are (alpha,rho,p,q,lambda).
    """
    out={}
    for (l,r,a,b,lam),value in p.items():
        key=(a,b,clearing_l-l-a,clearing_r-r-b,lam)
        if min(key)<0:raise ValueError('insufficient positive denominator clearing')
        out[key]=out.get(key,0)+value
    return {k:v for k,v in out.items() if v}


def inverse_reduction(doc):
    K=[[inverse_size_coordinates(p,4,4) for p in row] for row in doc['K']]
    d=[inverse_size_coordinates(p,2,2) for p in doc['d']]
    D=plus(times(K[0][0],K[1][1]),scaled(times(K[0][1],K[0][1]),-1))
    NX=plus(times(K[1][1],d[0]),scaled(times(K[0][1],d[1]),-1))
    NU=plus(times(K[0][0],d[1]),scaled(times(K[0][1],d[0]),-1))
    N=plus(times(d[0],NX),times(d[1],NU))
    critical=plus(times(diff(N),D),scaled(times(N,diff(D)),-1))
    return {'K':K,'d':d,'D':D,'N':N,'NX':NX,'NU':NU,'critical':critical}
