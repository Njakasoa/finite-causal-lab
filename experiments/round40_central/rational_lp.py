"""Small exact two-phase simplex used only to discover sign multipliers.

Every successful witness is subsequently substituted in every inequality.
An unsuccessful search is not a mathematical claim about stationary points.
"""
from fractions import Fraction as F


def feasible(A,b):
    """Return nonnegative x with Ax<=b, or no witness (exact pivots)."""
    m=len(A);n=len(A[0]) if A else 0
    if not m:return [F(0)]*n
    assert all(len(row)==n for row in A) and len(b)==m
    B=[n+i for i in range(m)];N=list(range(n))+[-1]
    D=[[F(0)]*(n+2) for _ in range(m+2)]
    for i in range(m):
        for j in range(n):D[i][j]=F(A[i][j])
        D[i][n]=F(-1);D[i][n+1]=F(b[i])
    D[m+1][n]=F(1)
    def pivot(r,s):
        inv=1/D[r][s]
        for i in range(m+2):
            if i==r:continue
            for j in range(n+2):
                if j!=s:D[i][j]-=D[r][j]*D[i][s]*inv
        for j in range(n+2):
            if j!=s:D[r][j]*=inv
        for i in range(m+2):
            if i!=r:D[i][s]*=-inv
        D[r][s]=inv;B[r],N[s]=N[s],B[r]
    def simplex(phase):
        row=m+1 if phase==1 else m
        for _ in range(10000):
            choices=[j for j in range(n+1) if not (phase==2 and N[j]==-1)]
            s=min(choices,key=lambda j:(D[row][j],N[j]))
            if D[row][s]>=0:return True
            candidates=[i for i in range(m) if D[i][s]>0]
            if not candidates:return False
            r=min(candidates,key=lambda i:(D[i][n+1]/D[i][s],B[i]));pivot(r,s)
        raise RuntimeError('simplex pivot bound')
    r=min(range(m),key=lambda i:D[i][n+1])
    if D[r][n+1]<0:
        pivot(r,n)
        if not simplex(1) or D[m+1][n+1]!=0:return None
        if -1 in B:
            r=B.index(-1);choices=[j for j in range(n+1) if D[r][j]]
            if choices:pivot(r,min(choices,key=lambda j:N[j]))
    if not simplex(2):return None
    x=[F(0)]*n
    for i in range(m):
        if 0<=B[i]<n:x[B[i]]=D[i][n+1]
    assert all(v>=0 for v in x)
    assert all(sum(F(a)*v for a,v in zip(row,x))<=F(c) for row,c in zip(A,b))
    return x
