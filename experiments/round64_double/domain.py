"""Exact Fourier–Motzkin margin projections and profile triangulations."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import gcd,lcm
from .model import normalized_data
from experiments.round62_pure_cube.profile_domain import solve,rank


def normalize(row):
    den=lcm(*(v.denominator for v in row));ints=tuple(int(v*den) for v in row);g=gcd(*ints)
    return tuple(F(v,g) for v in ints) if g else tuple(map(F,ints))


def eliminate(rows,free):
    rows=set(map(normalize,rows))
    for _ in range(free):
        positive=[r for r in rows if r[-1]>0];negative=[r for r in rows if r[-1]<0]
        reduced={r[:-1] for r in rows if r[-1]==0}
        for a in positive:
            for b in negative:
                reduced.add(normalize(tuple(x/a[-1]-y/b[-1] for x,y in zip(a[:-1],b[:-1]))))
        rows=reduced
    return sorted(r for r in rows if any(r[1:]) or r[0]<0)


def mass_row(poly):
    result=[F(0)]*5
    for key,value in poly.terms.items():
        assert sum(key)<=1 and not any(key[4:])
        axis=next((i+1 for i in range(4) if key[i]),0);result[axis]+=value
    return tuple(result)


def inequalities(index,sign):
    _,hard,soft=normalized_data(index,sign)
    hard_rows=eliminate([mass_row(m)+(d,) for _,_,m,d in hard],1)
    soft_rows=eliminate([mass_row(m)+d for _,_,m,d in soft],2)
    la,ha,lb,hb=(2,1,1,2) if sign==1 else (1,2,2,1)
    base=[(0,0,0,1,0),(0,0,0,0,1),(0,0,0,2,-1),(0,0,0,-1,2),
          (0,1,0,-la,0),(1,-1,0,-ha,0),(0,0,1,0,-lb),(1,0,-1,0,-hb)]
    return sorted(set(tuple(map(F,r)) for r in base+hard_rows+soft_rows))


def domain(index,sign):
    rows=inequalities(index,sign);vertices=set()
    for chosen in combinations(rows,4):
        point=solve([r[1:] for r in chosen],[-r[0] for r in chosen])
        if point is not None and all(row[0]+sum(x*y for x,y in zip(row[1:],point))>=0 for row in rows):vertices.add(point)
    vertices=sorted(vertices)
    if not vertices:return {'index':index,'sign':sign,'inequalities':rows,'vertices':[],'dimension':-1,'facets':[],'simplices':[]}
    @lru_cache(None)
    def dimension(face):
        v=vertices[face[0]];return rank([[x-y for x,y in zip(vertices[i],v)] for i in face[1:]])
    complete=tuple(range(len(vertices)));dim=dimension(complete);facets=[]
    for row in rows:
        face=tuple(i for i,v in enumerate(vertices) if row[0]+sum(x*y for x,y in zip(row[1:],v))==0)
        if face and dimension(face)==dim-1 and face not in facets:facets.append(face)
    @lru_cache(None)
    def triangulate(face):
        d=dimension(face)
        if d==0:return(face,)
        apex=face[0];boundaries=set()
        for facet in facets:
            common=tuple(sorted(set(face)&set(facet)))
            if common and dimension(common)==d-1:boundaries.add(common)
        cells=[]
        for boundary in sorted(boundaries):
            if apex not in boundary:cells.extend(tuple(sorted((apex,)+s)) for s in triangulate(boundary))
        assert cells and all(len(s)==d+1 and dimension(s)==d for s in cells)
        return tuple(sorted(set(cells)))
    return {'index':index,'sign':sign,'inequalities':rows,'vertices':vertices,'dimension':dim,'facets':facets,'simplices':triangulate(complete)}
