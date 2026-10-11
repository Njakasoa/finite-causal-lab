"""Profile domain with an extra r>=4 halfspace; exact construction only."""
from functools import lru_cache
from itertools import combinations
from fractions import Fraction as F
from experiments.round62_pure_cube.profile_domain import inequalities,solve,rank


def domain():
    rows=inequalities(78,-1)+[('r_ge_four',(F(1),F(0),F(0),F(0),F(-4)))]
    vertices=set()
    for chosen in combinations(rows,4):
        point=solve([r[1][1:] for r in chosen],[-r[1][0] for r in chosen])
        if point is not None and all(row[0]+sum(x*y for x,y in zip(row[1:],point))>=0 for _,row in rows):vertices.add(point)
    vertices=sorted(vertices)
    @lru_cache(None)
    def dimension(face):
        v=vertices[face[0]]
        return rank([[x-y for x,y in zip(vertices[i],v)] for i in face[1:]])
    facets=[]
    for name,row in rows:
        face=tuple(i for i,v in enumerate(vertices) if row[0]+sum(x*y for x,y in zip(row[1:],v))==0)
        if face and dimension(face)==3 and face not in [f for _,f in facets]:facets.append((name,face))
    @lru_cache(None)
    def triangulate(face):
        dim=dimension(face)
        if dim==0:return (face,)
        apex=face[0];boundaries=set()
        for _,facet in facets:
            common=tuple(sorted(set(face)&set(facet)))
            if common and dimension(common)==dim-1:boundaries.add(common)
        cells=[]
        for boundary in sorted(boundaries):
            if apex not in boundary:cells.extend(tuple(sorted((apex,)+s)) for s in triangulate(boundary))
        assert cells and all(len(s)==dim+1 and dimension(s)==dim for s in cells)
        return tuple(sorted(set(cells)))
    return {'index':78,'sign':-1,'inequalities':rows,'vertices':vertices,'facets':facets,'simplices':triangulate(tuple(range(len(vertices))))}
