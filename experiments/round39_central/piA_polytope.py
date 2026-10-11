"""Closed rational margin domain for the soft cube event pi=lambda.

Coordinates are alpha,rho,p=1/l,q=1/r. Vertices and pulling triangulation
are exact. This module alone certifies no stationary exclusion.
"""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache


def solve(rows,rhs):
    n=len(rhs);a=[list(map(F,row))+[F(v)] for row,v in zip(rows,rhs)]
    for j in range(n):
        i=next((i for i in range(j,n) if a[i][j]),None)
        if i is None:return None
        a[j],a[i]=a[i],a[j];scale=a[j][j];a[j]=[x/scale for x in a[j]]
        for i in range(n):
            if i!=j:
                scale=a[i][j]
                if scale:a[i]=[x-scale*y for x,y in zip(a[i],a[j])]
    return tuple(row[-1] for row in a)


def rank(rows):
    a=[list(map(F,row)) for row in rows];k=0
    if not a:return 0
    for j in range(len(a[0])):
        i=next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k];v=a[k][j];a[k]=[x/v for x in a[k]]
        for i in range(k+1,len(a)):
            v=a[i][j]
            if v:a[i]=[x-v*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k


def inequalities(s,triangle):
    # Each row denotes c0+c1 alpha+c2 rho+c3 p+c4 q >=0.
    rows=[('p',0,0,0,1,0),('q',0,0,0,0,1),('ratio_low',0,0,0,2,-1),('ratio_high',0,0,0,-1,2)]
    low_a,high_a,low_b,high_b=(2,1,1,2) if s==1 else (1,2,2,1)
    rows += [('A1',0,1,0,-low_a,0),('A0',1,-1,0,-high_a,0),('H1',0,0,1,0,-low_b),('H0',1,0,-1,0,-high_b)]
    mu1=[F(0),F(2),F(1),F(-2*s,3),F(s,3)]
    mu2=[F(0),F(1),F(2),F(-s,3),F(2*s,3)]
    for name,mu in [('mu1',mu1),('mu2',mu2)]:
        low=list(mu);low[0]-=1;high=[-v for v in mu];high[0]+=2
        rows.extend([(name+'_low',*low),(name+'_high',*high)])
    rows += [('hard0',-1,4,1,0,s),('hard1',4,-6,-1,2*s,-s),('hard2',4,-4,-3,0,-s)]
    if triangle=='low':rows += [('triangle',1,-1,-1,0,-s),('soft_I_upper',3,-1,-4,s,0)]
    else:
        row=[-v for v in mu2];row[0]+=F(5,3)
        rows += [('triangle',-1,1,1,0,s),('soft_I_lower',-1,1,4,-s,0),('soft_I_upper',*row)]
    return [(name,tuple(map(F,row))) for name,*row in rows]


def domain(s,triangle):
    rows=inequalities(s,triangle);vertices=set()
    for selected in combinations(rows,4):
        point=solve([row[1][1:] for row in selected],[-row[1][0] for row in selected])
        if point is not None and all(row[0]+sum(x*y for x,y in zip(row[1:],point))>=0 for _,row in rows):vertices.add(point)
    vertices=sorted(vertices)
    @lru_cache(None)
    def dimension(face):
        first=vertices[face[0]]
        return rank([[x-y for x,y in zip(vertices[i],first)] for i in face[1:]])
    facets=[]
    for name,row in rows:
        face=tuple(i for i,point in enumerate(vertices) if row[0]+sum(x*y for x,y in zip(row[1:],point))==0)
        if face and dimension(face)==3 and face not in [x[1] for x in facets]:facets.append((name,face))
    @lru_cache(None)
    def triangulate(face):
        d=dimension(face)
        if d==0:return (face,)
        apex=face[0];boundaries=set()
        for _,facet in facets:
            common=tuple(sorted(set(face)&set(facet)))
            if common and dimension(common)==d-1:boundaries.add(common)
        out=[]
        for boundary in sorted(boundaries):
            if apex not in boundary:
                for simplex in triangulate(boundary):out.append(tuple(sorted((apex,)+simplex)))
        assert out and all(len(simplex)==d+1 and dimension(simplex)==d for simplex in out)
        return tuple(sorted(set(out)))
    simplices=triangulate(tuple(range(len(vertices))))
    return {'s':s,'triangle':triangle,'inequalities':rows,'vertices':vertices,'facets':facets,'simplices':simplices}
