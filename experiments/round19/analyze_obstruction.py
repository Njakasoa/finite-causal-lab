"""Exact analysis of the fixed minimal profile m5,T3,r2,q=4."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

DELTA=((F(-1,9),F(-1,9),F(8,9),F(-1,3),F(-1,3)),
       (F(-1,9),)*3+(F(-1,3),F(2,3)),
       (F(-1,9),)*3+(F(-1,3),F(2,3)))


def category(t,i):
    if t==0:return 0 if i<2 else (1 if i==2 else 2)
    return 0 if i<3 else (1 if i==3 else 2)


def expand(row,weights):
    buckets=[[] for _ in row['orbits']]
    lookup={(o['layer'],tuple(tuple(c) for c in o['counts'])):i for i,o in enumerate(row['orbits'])}
    for e in product(range(5),repeat=3):
        counts=[[0]*3,[0]*3]
        for t,i in enumerate(e):counts[int(t>0)][category(t,i)]+=1
        key=(sum(i>=3 for i in e),tuple(map(tuple,counts)))
        if key in lookup:buckets[lookup[key]].append(e)
    return {e:w/len(bucket) for bucket,w in zip(buckets,weights) if w for e in bucket}


def lap(B):
    L=[[F(0) for _ in range(15)] for _ in range(15)]
    for e,w in B.items():
        vertices=[5*t+i for t,i in enumerate(e)]
        for a in vertices:
            for b in vertices:
                if a!=b:L[a][a]+=w;L[a][b]-=w
    return L


def solve(A,b):
    a=[row[:]+[value] for row,value in zip(A,b)];pivots=[];p=0
    for j in range(len(A[0])):
        pivot=next((i for i in range(p,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[p],a[pivot]=a[pivot],a[p];value=a[p][j];a[p]=[x/value for x in a[p]]
        for i in range(len(a)):
            if i!=p and a[i][j]:
                value=a[i][j];a[i]=[x-value*y for x,y in zip(a[i],a[p])]
        pivots.append(j);p+=1
        if p==len(a):break
    assert all(any(row[:-1]) or not row[-1] for row in a)
    x=[F(0)]*len(A[0])
    for i,j in enumerate(pivots):x[j]=a[i][-1]
    return x


def run():
    rows=map(json.loads,Path('experiments/round19/expanded_scan.jsonl').read_text().splitlines())
    row=next(r for r in rows if (r['m'],r['T'],r['r'],r['q'])==(5,3,2,4))
    delta=sum((list(r) for r in DELTA),[])
    for s in (F(0),F(1,18),F(1,9),F(1,6),F(2,9)):
        weights=[F(2,3)-s,s,F(4,3),F(1,9),F(8,9),s,F(2,9)-s,F(4,3),F(4,9)]
        B=expand(row,weights);L=lap(B)
        h=solve(L+[[F(1)]*15],delta+[F(0)])
        value=sum(x*y for x,y in zip(delta,h))
        direction=expand(row,[F(-1),F(1),F(0),F(0),F(0),F(1),F(-1),F(0),F(0)])
        derivative=-sum(w*sum((h[5*t+e[t]]-h[5*u+e[u]])**2 for t in range(3) for u in range(t)) for e,w in direction.items())
        print(json.dumps(dict(s=str(s),phi=str(F(9,25)**2*value/10),derivative=str(derivative),h=list(map(str,h)))))

if __name__=='__main__':run()
