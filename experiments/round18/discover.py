"""Bounded exact orbit enumeration with explicitly floating candidate selection."""

from fractions import Fraction as F
from itertools import combinations, product
import json
from math import sqrt
from pathlib import Path
import signal
import sys
import time


def solve(columns, target):
    n=len(columns)
    matrix=[[columns[j][i] for j in range(n)]+[target[i]] for i in range(3)]
    row=0
    for col in range(n):
        pivot=next((i for i in range(row,3) if matrix[i][col]),None)
        if pivot is None: return None
        matrix[row],matrix[pivot]=matrix[pivot],matrix[row]
        scale=matrix[row][col];matrix[row]=[x/scale for x in matrix[row]]
        for i in range(3):
            if i!=row:
                scale=matrix[i][col];matrix[i]=[x-scale*y for x,y in zip(matrix[i],matrix[row])]
        row+=1
    if any(line[-1] for line in matrix[row:]): return None
    result=tuple(matrix[i][-1] for i in range(n))
    return result if min(result)>=0 else None


def vertices(layer):
    orbits=[(u,v) for u in range(3) if 0<=layer-u<=2 for v in range(3-(layer-u))]
    target=(F(2),F(1),F(3,2)) if layer==1 else (F(1),F(1),F(1,2))
    found=set()
    for size in (1,2,3):
        for support in combinations(range(len(orbits)),size):
            cols=[tuple(map(F,(1,*orbits[i]))) for i in support]
            weights=solve(cols,target)
            if weights is not None:
                full=[F(0)]*len(orbits)
                for i,w in zip(support,weights):full[i]=w
                found.add(tuple(full))
    return orbits,sorted(found)


def cost(layer,orbits,weights):
    result=[F(0)]*3
    for (u,v),w in zip(orbits,weights):
        p=F(1-2*layer)+F(7,2)*u-v
        q=F(layer-u+2*v-2)
        slope=p-q
        for i,value in enumerate((slope*slope,2*slope*q,q*q)): result[i]+=w*value
    return result


def run():
    started=time.perf_counter()
    o1,v1=vertices(1);o2,v2=vertices(2)
    polynomials=[]
    for i,j in product(range(len(v1)),range(len(v2))):
        a,b=cost(1,o1,v1[i]),cost(2,o2,v2[j])
        poly=tuple(x-y-z for x,y,z in zip((F(60),F(-48),F(16)),a,b))
        polynomials.append((i,j,poly))
    candidates=[]
    for _,_,p in polynomials:
        if p[0]>0:candidates.append(float(-p[1]/(2*p[0])))
    for (_,_,p),(_,_,q) in combinations(polynomials,2):
        A,B,C=[float(x-y) for x,y in zip(p,q)]
        if A==0:
            if B:candidates.append(-C/B)
        elif B*B-4*A*C>=0:
            discriminant=sqrt(B*B-4*A*C)
            candidates.extend(((-B-discriminant)/(2*A),(-B+discriminant)/(2*A)))
    def envelope(t):return max(float(p[0])*t*t+float(p[1])*t+float(p[2]) for _,_,p in polynomials)
    t=min(candidates,key=envelope); value=envelope(t)
    return dict(schema=1,scope='exact orbit vertices; floating candidate is discovery only',
                lower_orbits=o1,upper_orbits=o2,
                lower_vertices=[[str(x) for x in v] for v in v1],
                upper_vertices=[[str(x) for x in v] for v in v2],
                polynomials=[dict(lower=i,upper=j,coefficients=list(map(str,p))) for i,j,p in polynomials],
                floating_t=t,floating_Q=value,floating_constant=float(2*F(4,15)**2/3)/value,
                active=[dict(lower=i,upper=j,coefficients=list(map(str,p))) for i,j,p in polynomials
                        if abs(float(p[0])*t*t+float(p[1])*t+float(p[2])-value)<1e-8],
                elapsed_seconds=time.perf_counter()-started,processes=1,time_limit_seconds=590)


if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')))
    signal.alarm(590)
    result=run()
    with Path(sys.argv[1]).open('x') as out:out.write(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:result[k] for k in ('floating_t','floating_Q','floating_constant','active','elapsed_seconds')},indent=2))
