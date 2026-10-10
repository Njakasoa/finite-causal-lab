"""Bounded exact exploration of the forced-covariance family's variance face."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round19.explore_attainment import compositions,phase_one
from experiments.round19.analyze_obstruction import solve


def affine(A,b):
    a=[list(row)+[v] for row,v in zip(A,b)];p=0;piv=[];n=len(A[0])
    for j in range(n):
        pivot=next((i for i in range(p,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[p],a[pivot]=a[pivot],a[p];scale=a[p][j];a[p]=[v/scale for v in a[p]]
        for i in range(len(a)):
            if i!=p:
                scale=a[i][j];a[i]=[x-scale*y for x,y in zip(a[i],a[p])]
        piv.append(j);p+=1
        if p==len(a):break
    assert all(any(row[:-1]) or not row[-1] for row in a)
    x=[F(0)]*n
    for i,j in enumerate(piv):x[j]=a[i][-1]
    null=[]
    for j in range(n):
        if j in piv:continue
        y=[F(0)]*n;y[j]=1
        for i,k in enumerate(piv):y[k]=-a[i][j]
        null.append(y)
    return x,null


def instance(r):
    m=2*r+1;l=r+1;fl=F(1,3*l);fh=F(2,3*r)
    delta=[-fl,1-fl,-fh,-fl,-fh,1-fh];K=[r,1,r,2*l,2*(r-1),2]
    high=[0,0,1,0,1,1];orbits=[]
    for left,right in product(compositions(1,3),compositions(2,3)):
        counts=left+right;j=sum(n*h for n,h in zip(counts,high))
        if j not in (1,2):continue
        S=sum(n*d for n,d in zip(counts,delta));theta=(3-j)*fl+j*fh
        orbits.append(dict(layer=j,counts=counts,sum=S,face=S in (-theta,1-theta)))
    A=[];b=[];uL=F(2*(r+2),3*l);uH=F(r+2,3*r)
    for j in (1,2):
        for i in range(6):
            A.append([F(o['counts'][i]) if o['layer']==j else F(0) for o in orbits])
            d=uH if high[i] else uL;b.append(K[i]*(d if j==1 else 1-d))
    return dict(r=r,m=m,delta=delta,K=K,orbits=orbits,A=A,b=b)


def energy(doc,w):
    K=doc['K'];delta=doc['delta'];orbits=doc['orbits']
    L=[[F(3*int(i==j))-sum(x*o['counts'][i]*o['counts'][j]/K[i] for x,o in zip(w,orbits)) for j in range(6)] for i in range(6)]
    h=solve(L+[list(map(F,K))],delta+[F(0)])
    costs=[]
    for o in orbits:
        c=o['counts'];costs.append(3*sum(n*z*z for n,z in zip(c,h))-sum(n*z for n,z in zip(c,h))**2)
    value=sum(k*d*x for k,d,x in zip(K,delta,h))
    return value,h,costs


def run(r):
    doc=instance(r);ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
    x,null=affine([[row[i] for i in ids] for row in doc['A']],doc['b']);assert len(null)==1
    v=null[0];low=max(-a/d for a,d in zip(x,v) if d>0);high=min(-a/d for a,d in zip(x,v) if d<0)
    records=[]
    for parameter in (low,(low+high)/2,high):
        w=[F(0)]*len(doc['orbits']);direction=w[:]
        for i,a,d in zip(ids,x,v):w[i]=a+parameter*d;direction[i]=d
        assert all(a>=0 for a in w)
        try:value,h,cost=energy(doc,w)
        except AssertionError:
            records.append(dict(parameter=parameter,status='inverse_not_solvable'));continue
        derivative=-sum(d*z for d,z in zip(direction,cost))
        A=doc['A'];b=doc['b'];R=len(b);C=len(cost)
        equations=[[A[i][e] for i in range(R)]+[-A[i][e] for i in range(R)]+[F(-int(e==j)) for j in range(C)] for e in range(C)]
        equations.append(b+[-z for z in b]+[F(0)]*C)
        dual=phase_one(equations,cost+[value])
        c=F(3*r*(r+1),2*(2*r+1)**2)
        records.append(dict(parameter=parameter,weights=w,h=h,cost=cost,value=value,phi=c*c*value/(2*(2*r+1)),derivative=derivative,dual=dual))
    return dict(**doc,face_ids=ids,affine_base=x,affine_direction=v,interval=[low,high],records=records)


if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590)
    start=time.monotonic()
    with Path(sys.argv[1]).open('x') as out:
        for r in (2,4,6,8,10,20,50,100):
            doc=run(r);out.write(json.dumps(doc,default=str,sort_keys=True)+'\n');out.flush()
            print(json.dumps(dict(r=r,interval=doc['interval'],cases=[{k:v for k,v in row.items() if k in ('parameter','phi','derivative','status')}|dict(optimal=row.get('dual',{}).get('feasible')) for row in doc['records']]),default=str),flush=True)
    print(json.dumps(dict(seconds=time.monotonic()-start)))
