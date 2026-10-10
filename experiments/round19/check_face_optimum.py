"""Test a c-optimality dual on all central orbits, not only minimum variance."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from experiments.round19.explore_attainment import compositions,phase_one
from experiments.round19.analyze_obstruction import DELTA

rows=map(json.loads,Path('experiments/round19/expanded_scan.jsonl').read_text().splitlines())
row=next(r for r in rows if (r['m'],r['T'],r['r'],r['q'])==(5,3,2,4))
groups=[(n,a,[(mul,F(v),high) for mul,v,high in cats]) for n,a,cats in row['profile_groups']]
hrow=json.loads(Path('experiments/round19/face_energy.jsonl').read_text().splitlines()[0]);h=list(map(F,hrow['h']))
hgroups=[[h[0],h[2],h[3]],[h[5],h[8],h[9]]]
orbits=[]
for counts in product(*(list(compositions(n,len(cats))) for n,_,cats in groups)):
    layer=sum(x*cat[2] for row,(_,_,cats) in zip(counts,groups) for x,cat in zip(row,cats))
    if layer not in (1,2):continue
    S=sum(x*z for row,hs in zip(counts,hgroups) for x,z in zip(row,hs))
    cost=3*sum(x*z*z for row,hs in zip(counts,hgroups) for x,z in zip(row,hs))-S*S
    orbits.append((layer,counts,cost))
A=[];b=[]
for j in (1,2):
    for g,(n,_,cats) in enumerate(groups):
        for z,(mul,_,high) in enumerate(cats):
            degree=F(2,3) if high else F(8,9)
            if j==2:degree=1-degree
            A.append([F(counts[g][z]) if layer==j else F(0) for layer,counts,cost in orbits]);b.append(degree*n*mul)
value=sum(x*y for x,y in zip(h,sum((list(x) for x in DELTA),[])))
# A^t y >= cost, b^t y=value; free y represented by y+ minus y-.
constraints=[];rhs=[];R=len(b);C=len(orbits)
for e,(_,_,cost) in enumerate(orbits):
    column=[A[i][e] for i in range(R)]
    constraints.append(column+[-x for x in column]+[F(-int(e==j)) for j in range(C)])
    rhs.append(cost)
constraints.append(b+[-x for x in b]+[F(0)]*C);rhs.append(value)
result=phase_one(constraints,rhs)
print(json.dumps(dict(orbits=orbits,A=A,b=b,cost=[o[2] for o in orbits],value=value,result=result),default=str,indent=2))
