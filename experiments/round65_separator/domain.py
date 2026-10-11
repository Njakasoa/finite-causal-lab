"""Parameterised version of the round64 exact pulling triangulation.

This reuses the same algorithm, and is not an independent coverage audit.
"""
from functools import lru_cache
from itertools import combinations
from experiments.round62_pure_cube.profile_domain import solve,rank

def build(rows):
    vertices=set()
    for chosen in combinations(rows,4):
        point=solve([r[1:] for r in chosen],[-r[0] for r in chosen])
        if point is not None and all(row[0]+sum(x*y for x,y in zip(row[1:],point))>=0 for row in rows):vertices.add(point)
    vertices=sorted(vertices)
    if not vertices:return {'inequalities':rows,'vertices':[],'dimension':-1,'facets':[],'simplices':[]}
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
    return {'inequalities':rows,'vertices':vertices,'dimension':dim,'facets':facets,'simplices':triangulate(complete)}
