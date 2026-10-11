"""Independent exact vertex enumeration and recursive boundary-chain audit.

No triangulation constructor is imported. Positive oriented simplex chains
with recursively complete convex boundaries cover each face with degree1;
this excludes holes and multiple covering in the relative interior.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from collections import defaultdict
import json,sys,signal,copy
from check_phase_tables import rank

def determinant(rows):
    a=[list(map(F,row)) for row in rows];n=len(a);ans=F(1)
    for j in range(n):
        i=next((i for i in range(j,n) if a[i][j]),None)
        if i is None:return F(0)
        if i!=j:a[i],a[j]=a[j],a[i];ans=-ans
        v=a[j][j];ans*=v
        for k in range(j+1,n):
            q=a[k][j]/v
            for h in range(j+1,n):a[k][h]-=q*a[j][h]
    return ans

def intersection(rows):
    a=[list(map(F,row[1:]))+[-F(row[0])] for row in rows]
    for j in range(4):
        i=next((i for i in range(j,4) if a[i][j]),None)
        if i is None:return None
        a[i],a[j]=a[j],a[i];v=a[j][j];a[j]=[x/v for x in a[j]]
        for k in range(4):
            if k!=j:
                q=a[k][j];a[k]=[x-q*y for x,y in zip(a[k],a[j])]
    return tuple(row[-1] for row in a)

def verify(domain):
    inequalities=[tuple(map(F,row)) for name,row in domain['inequalities']]
    vertices=[tuple(map(F,row)) for row in domain['vertices']];assert len(set(vertices))==len(vertices)
    assert domain['s'] in (-1,1);s=domain['s'];named={name:tuple(map(F,row)) for name,row in domain['inequalities']}
    amin,amax,bmin,bmax=(2,1,1,2) if s==1 else (1,2,2,1)
    # These inequalities explicitly bound alpha,rho in[0,1], p,q in[0,1/3].
    required={'p':(0,0,0,1,0),'q':(0,0,0,0,1),'A1':(0,1,0,-amin,0),'A0':(1,-1,0,-amax,0),'H1':(0,0,1,0,-bmin),'H0':(1,0,-1,0,-bmax)}
    assert all(named[k]==tuple(map(F,v)) for k,v in required.items())
    def value(row,point):return row[0]+sum(x*y for x,y in zip(row[1:],point))
    found=set()
    for four in combinations(inequalities,4):
        point=intersection(four)
        if point is not None and all(value(row,point)>=0 for row in inequalities):found.add(point)
    assert found==set(vertices),'complete vertex enumeration differs'
    stats={'faces_checked':0,'simplex_chains_checked':0}
    def dimension(face):
        base=vertices[face[0]];return rank([[x-y for x,y in zip(vertices[i],base)] for i in face[1:]])
    cache=set()
    def face_check(face,simplices):
        face=tuple(sorted(face));simplices=tuple(sorted(tuple(sorted(cell)) for cell in simplices));key=(face,simplices)
        if key in cache:return
        cache.add(key);stats['faces_checked']+=1;stats['simplex_chains_checked']+=len(simplices)
        d=dimension(face);assert simplices and len(set(simplices))==len(simplices)
        assert all(len(cell)==d+1 and set(cell)<=set(face) and dimension(cell)==d for cell in simplices)
        if d==0:assert simplices==(face,);return
        axes=next(ax for ax in combinations(range(4),d) if rank([[vertices[i][j]-vertices[face[0]][j] for j in ax] for i in face[1:]])==d)
        boundary=defaultdict(int)
        for cell in simplices:
            det=determinant([[vertices[i][j]-vertices[cell[0]][j] for j in axes] for i in cell[1:]]);assert det
            orientation=1 if det>0 else -1
            for omitted in range(d+1):boundary[cell[:omitted]+cell[omitted+1:]]+=orientation*(-1)**omitted
        boundary={cell:weight for cell,weight in boundary.items() if weight};assert all(abs(w)==1 for w in boundary.values())
        facets=set()
        for row in inequalities:
            sub=tuple(i for i in face if value(row,vertices[i])==0)
            if sub and dimension(sub)==d-1:facets.add(sub)
        groups={facet:[] for facet in facets}
        for cell in boundary:
            containing=[facet for facet in facets if set(cell)<=set(facet)]
            assert len(containing)==1,'uncancelled internal simplex or ambiguous boundary'
            groups[containing[0]].append(cell)
        assert groups and all(groups.values()),'a convex boundary facet is missing'
        for facet,cells in groups.items():face_check(facet,cells)
    assert dimension(tuple(range(len(vertices))))==4
    face_check(tuple(range(len(vertices))),domain['simplices'])
    return {'s':s,'triangle':domain['triangle'],'vertices':len(vertices),'four_simplexes':len(domain['simplices']),**stats}

def main():
    doc=json.loads(Path(sys.argv[1]).read_text());rows=[verify(domain) for domain in doc['domains']]
    rejected=[]
    bad=copy.deepcopy(doc['domains'][0]);bad['simplices'].pop()
    try:verify(bad)
    except AssertionError:rejected.append('missing simplex')
    else:raise AssertionError('missing simplex mutation survived')
    bad=copy.deepcopy(doc['domains'][0]);bad['simplices'].append(bad['simplices'][0])
    try:verify(bad)
    except AssertionError:rejected.append('duplicate simplex')
    else:raise AssertionError('duplicate simplex mutation survived')
    bad=copy.deepcopy(doc['domains'][0]);bad['vertices'][0][0]=str(F(bad['vertices'][0][0])+F(1,997))
    try:verify(bad)
    except AssertionError:rejected.append('shifted vertex')
    else:raise AssertionError('shifted vertex mutation survived')
    result={'status':'PASS','scope':'complete vertices of bounded rational polytopes and recursive oriented boundary-chain coverage; no polynomial sign is tested here','domains':rows,'mutations_rejected':rejected};Path(sys.argv[2]).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':signal.alarm(470);main()
