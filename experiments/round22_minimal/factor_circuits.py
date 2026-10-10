"""Exact quadratic factorization for transport-face circuits; read-only discovery."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import rref


def nullspace(A):
    rows,_,piv=rref(A,[F(0)]*len(A));n=len(A[0]);out=[]
    for j in range(n):
        if j in piv:continue
        v=[F(0)]*n;v[j]=1
        for i,p in enumerate(piv):v[p]=-rows[i][j]
        out.append(v)
    return out


def sqrt_fraction(x):
    if x<0:return None
    a=isqrt(x.numerator);b=isqrt(x.denominator)
    return F(a,b) if a*a==x.numerator and b*b==x.denominator else None


def factor(Q):
    n=len(Q);diag=next((i for i in range(n) if Q[i][i]),None)
    if diag is not None:
        i=diag;a=Q[i][i];u=[Q[i][j]/a for j in range(n)]
        R=[[Q[j][k]-a*u[j]*u[k] for k in range(n)] for j in range(n)]
        j=next((j for j in range(n) if R[j][j]),None)
        if j is None:
            if any(any(row) for row in R):return None
            return u,u,a
        b=R[j][j];v=[R[j][k]/b for k in range(n)]
        if any(R[z][k]!=b*v[z]*v[k] for z in range(n) for k in range(n)):return None
        s=sqrt_fraction(-b/a)
        if s is None:return None
        return [x+s*y for x,y in zip(u,v)],[x-s*y for x,y in zip(u,v)],a
    ij=next(((i,j) for i in range(n) for j in range(i+1,n) if Q[i][j]),None)
    if ij is None:return [F(0)]*n,[F(0)]*n,F(0)
    i,j=ij;a=Q[i][j];u=[Q[j][k]/a for k in range(n)];v=[Q[i][k]/a for k in range(n)]
    if any(Q[z][k]!=a*(u[z]*v[k]+v[z]*u[k]) for z in range(n) for k in range(n)):return None
    return u,v,2*a


def analyze(row):
    d=row['instance'];o=row['optimization'];ids=o['face_ids'];h=list(map(F,o['face']['h']));A=[[F(r[i]) for i in ids] for r in d['A']];circuits=nullspace(A);n=len(d['K']);branches=[]
    for z,v in enumerate(circuits):
        Q=[[sum(weight*F(d['orbits'][i]['counts'][j])*F(d['orbits'][i]['counts'][k]) for weight,i in zip(v,ids)) for k in range(n)] for j in range(n)]
        factors=factor(Q)
        if factors is None:
            print('circuit',z,'rank',len(rref(Q,[F(0)]*n)[1]),'irreducible over Q');continue
        u,v,a=factors;uv=sum(x*y for x,y in zip(u,h));vv=sum(x*y for x,y in zip(v,h));
        normu=sum(abs(x) for x in u);normv=sum(abs(x) for x in v)
        print('circuit',z,'factor_values',float(uv),float(vv),'factor_u',list(map(str,u)),'factor_v',list(map(str,v)))
        branches.append(u if abs(uv)/(normu or 1)<=abs(vv)/(normv or 1) else v)
    return branches

if __name__=='__main__':
    rows=[json.loads(x) for x in open(sys.argv[1])]
    row=next(x for x in rows if 'optimization' in x);print([row['instance'][k] for k in ('m','T','r','q')]);analyze(row)
