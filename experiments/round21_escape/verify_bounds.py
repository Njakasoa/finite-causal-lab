"""Independent Fraction-only primal/dual checker; imports no search code."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json,signal,sys,time


def comps(n,k):
    if k==1:yield(n,)
    else:
        for a in range(n+1):
            for rest in comps(n-a,k-1):yield(a,)+rest


def fraction_part(v):return v-v.numerator//v.denominator


def verify(record):
    m,T,r,q=record['parameters'];l=m-r;k=T*r//m;h=T*r-k*m
    a=(m-h)*q+r*(k+1-T);dL=F((T-k)*a,T*l);dH=F(k*a,T*r)
    uL=F((T-k)*(m-h),T*l);uH=F(k*(m-h),T*r)
    fL=fraction_part(dL);fH=fraction_part(dH)
    groups=[(n,aa,[(mul,F(v),high) for mul,v,high in cats]) for n,aa,cats in record['groups']]
    assert sum(n for n,aa,cats in groups)==T
    flat=[]
    for g,(n,aa,cats) in enumerate(groups):
        assert sum(mul for mul,v,high in cats if high)==r
        assert sum(mul for mul,v,high in cats if not high)==l
        assert sum(mul*v for mul,v,high in cats)==0
        assert sum(mul for mul,v,high in cats if high and v==1-fH)==aa if fH else aa==0
        for mul,v,high in cats:
            f=fH if high else fL
            assert v in (-f,1-f) if f else v==0
            flat.append((g,n,mul,v,high))
    K=[n*mul for g,n,mul,v,high in flat];delta=[v for g,n,mul,v,high in flat]
    assert sum(n*mul*v for g,n,mul,v,high in flat if high)==0
    N=sum(kk*v*v for kk,v in zip(K,delta));assert N==F(record['N'])
    assert N==T*(l*fL*(1-fL)+r*fH*(1-fH))
    layers=[k]+([k+1] if h else [])
    D=sum(F(m-h if j==k else h)*fraction_part((T-j)*dL+j*dH)*(1-fraction_part((T-j)*dL+j*dH)) for j in layers)
    assert D==F(record['D'])
    orbits=[]
    for rows in product(*(list(comps(n,len(cats))) for n,aa,cats in groups)):
        c=sum((tuple(row) for row in rows),());j=sum(v*el[4] for v,el in zip(c,flat))
        if j not in layers:continue
        S=sum(v*d for v,d in zip(c,delta));f=fraction_part((T-j)*dL+j*dH)
        cardinality=1
        for row,(n,aa,cats) in zip(rows,groups):
            rest=n;ways=1
            for number,(mul,v,high) in zip(row,cats):ways*=comb(rest,number)*mul**number;rest-=number
            cardinality*=ways
        orbits.append(dict(layer=j,sum=str(S),counts=list(c),face=bool(S==-f or (f and S==1-f)),cardinality=cardinality))
    assert orbits==record['orbits']
    for j in layers:
        assert sum(o['cardinality'] for o in orbits if o['layer']==j)==comb(T,j)*l**(T-j)*r**j
    A=[];b=[]
    for j in layers:
        for i,(g,n,mul,v,high) in enumerate(flat):
            A.append([F(o['counts'][i]) if o['layer']==j else F(0) for o in orbits])
            u=uH if high else uL;b.append(K[i]*(u if j==k else 1-u))
    w=list(map(F,record['face_weights']));hh=list(map(F,record['h']));assert min(w)>=0
    assert all(o['face'] or not value for o,value in zip(orbits,w))
    assert all(sum(x*y for x,y in zip(row,w))==v for row,v in zip(A,b))
    variance=sum(value*F(o['sum'])**2 for value,o in zip(w,orbits));assert variance==D
    for g in range(len(groups)):
        assert sum(mul*hh[i] for i,(gg,n,mul,v,high) in enumerate(flat) if gg==g)==0
    for i in range(len(K)):
        left=T*K[i]*hh[i]-sum(value*o['counts'][i]*sum(c*x for c,x in zip(o['counts'],hh)) for value,o in zip(w,orbits))
        assert left==K[i]*delta[i]
    E=sum(kk*v*x for kk,v,x in zip(K,delta,hh));assert E==F(record['energy_upper'])
    cost=[T*sum(c*x*x for c,x in zip(o['counts'],hh))-sum(c*x for c,x in zip(o['counts'],hh))**2 for o in orbits]
    for kind in ('global','face'):
        dual=list(map(F,record[kind+'_dual']));upper=sum(y*v for y,v in zip(dual,b))
        for i,o in enumerate(orbits):
            if kind=='global' or o['face']:
                assert sum(y*row[i] for y,row in zip(dual,A))>=cost[i]
        lower=2*E-upper;assert lower==F(record['energy_'+kind+'_lower'])
    assert record['exact_optimum']==(F(record['energy_global_lower'])==E)
    return dict(parameters=record['parameters'],energy=str(E),lower=str(F(record['energy_global_lower'])),exact=record['exact_optimum'],orbits=len(orbits))


def main():
    start=time.monotonic();data=json.loads(Path(sys.argv[1]).read_text());assert data['kind']=='exact_energy_bounds_for_minimal_profiles'
    results=[verify(record) for record in data['records']]
    print(json.dumps(dict(verified=True,records=len(results),exact=sum(r['exact'] for r in results),results=results,seconds=time.monotonic()-start),sort_keys=True))

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590);main()
