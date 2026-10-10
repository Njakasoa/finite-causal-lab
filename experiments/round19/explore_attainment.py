"""Bounded exact phase-I exploration on profile-symmetry orbits."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import argparse,json,signal,time


def compositions(n,k):
    if k==1:
        yield (n,)
    else:
        for a in range(n+1):
            for rest in compositions(n-a,k-1):yield (a,)+rest


def frac(x):return x-x.numerator//x.denominator


def phase_one(A,b):
    """Maximize minus artificial mass, Bland pivots; return exact witness or dual."""
    rows=len(b);cols=len(A[0]) if rows else 0
    sign=[1 if value>=0 else -1 for value in b]
    tab=[[sign[i]*F(x) for x in row]+[F(int(i==j)) for j in range(rows)]+[sign[i]*b[i]] for i,row in enumerate(A)]
    basis=list(range(cols,cols+rows))
    reduced=[sum(tab[i][j] for i in range(rows)) for j in range(cols)]+[F(0)]*rows
    value=-sum(row[-1] for row in tab)
    pivots=0
    while True:
        enter=next((j for j,c in enumerate(reduced) if c>0),None)
        if enter is None:break
        choices=[(tab[i][-1]/tab[i][enter],basis[i],i) for i in range(rows) if tab[i][enter]>0]
        if not choices:raise ArithmeticError('phase one unbounded')
        leave=min(choices)[2];pivot=tab[leave][enter]
        tab[leave]=[x/pivot for x in tab[leave]]
        for i in range(rows):
            if i!=leave and tab[i][enter]:
                scale=tab[i][enter];tab[i]=[a-scale*v for a,v in zip(tab[i],tab[leave])]
        scale=reduced[enter];value+=scale*tab[leave][-1]
        reduced=[a-scale*v for a,v in zip(reduced,tab[leave][:-1])]
        basis[leave]=enter;pivots+=1
        if pivots>3000:raise TimeoutError('pivot limit')
    if value==0:
        x=[F(0)]*cols
        for i,j in enumerate(basis):
            if j<cols:x[j]=tab[i][-1]
        assert all(sum(a*v for a,v in zip(row,x))==rhs for row,rhs in zip(A,b))
        assert all(v>=0 for v in x)
        return dict(feasible=True,weights=list(map(str,x)),pivots=pivots)
    # c_B B^-1 times signed rows, recovered from artificial reduced costs.
    dual=[(-1-reduced[cols+i])*sign[i] for i in range(rows)]
    assert all(sum(dual[i]*A[i][j] for i in range(rows))>=0 for j in range(cols))
    assert sum(x*y for x,y in zip(dual,b))==value<0
    return dict(feasible=False,dual=list(map(str,dual)),dual_value=str(value),pivots=pivots)


def profiles(m,T,r,fL,fH):
    l=m-r;K=l*fL+r*fH;total=T*r*fH
    assert K.denominator==total.denominator==1
    choices=list(range(max(0,int(K)-l),min(r,int(K))+1))
    for counts in compositions(T,len(choices)):
        if sum(a*n for a,n in zip(choices,counts))!=total:continue
        groups=[]
        for a,n in zip(choices,counts):
            if not n:continue
            b=int(K)-a
            cats=[(l-b,-fL,0),(b,1-fL,0),(r-a,-fH,1),(a,1-fH,1)]
            groups.append((n,a,[(multiplicity,value,high) for multiplicity,value,high in cats if multiplicity]))
        yield groups


def instance(m,T,r,q,groups,variance_kind='accessible'):
    l=m-r;k=T*r//m;h=T*r-k*m
    a=(m-h)*q+r*(k+1-T)
    dL=F((T-k)*a,T*l);dH=F(k*a,T*r)
    fL,fH=frac(dL),frac(dH)
    uL=F((T-k)*(m-h),T*l);uH=F(k*(m-h),T*r)
    N=T*(l*fL*(1-fL)+r*fH*(1-fH))
    layers=[k]+([k+1] if h else [])
    orbits=[]
    for counts in product(*(list(compositions(n,len(cats))) for n,_,cats in groups)):
        layer=sum(x*cat[2] for row,(_,_,cats) in zip(counts,groups) for x,cat in zip(row,cats))
        if layer not in layers:continue
        S=sum(x*cat[1] for row,(_,_,cats) in zip(counts,groups) for x,cat in zip(row,cats))
        orbits.append((layer,S,counts))
    allowed={};D=F(0)
    for j in layers:
        values=sorted(set(S for layer,S,_ in orbits if layer==j))
        if variance_kind=='integer':
            f=frac((T-j)*dL+j*dH);lo=-f;hi=1-f if f else F(0)
        elif 0 in values:lo=hi=F(0)
        else:
            lo=max((v for v in values if v<0),default=None);hi=min((v for v in values if v>0),default=None)
            if lo is None or hi is None:raise ArithmeticError('one-sided sums')
        allowed[j]=(lo,hi);D+=(m-h if j==k else h)*(-lo*hi)
    orbits=[o for o in orbits if o[1] in allowed[o[0]]]
    constraints=[];b=[];labels=[]
    for j in layers:
        for g,(n,_,cats) in enumerate(groups):
            for z,(mul,_,high) in enumerate(cats):
                degree=uH if high else uL
                if j!=k:degree=1-degree
                constraints.append([F(counts[g][z]) if layer==j else F(0) for layer,S,counts in orbits])
                b.append(degree*n*mul);labels.append(['degree',j,g,z])
    margin_count=len(b)
    for g,(n,_,cats) in enumerate(groups):
        for z,(mul,delta,high) in enumerate(cats):
            constraints.append([S*counts[g][z] for layer,S,counts in orbits])
            b.append(D/N*delta*n*mul);labels.append(['eigen',g,z])
    return dict(m=m,T=T,r=r,q=q,profile_groups=[(n,a,[(mul,str(v),high) for mul,v,high in cats]) for n,a,cats in groups],
                N=str(N),D=str(D),allowed={str(j):list(map(str,ends)) for j,ends in allowed.items()},
                orbits=[dict(layer=j,sum=str(S),counts=counts) for j,S,counts in orbits],
                A=[[str(x) for x in row] for row in constraints],b=list(map(str,b)),labels=labels,
                margin_count=margin_count,variance_kind=variance_kind)


def scan(destination,maximum_m,maximum_T):
    started=time.monotonic();cases=0
    with destination.open('x') as out:
        for m in range(2,maximum_m+1):
            for T in range(2,maximum_T+1):
                for r in range(1,m):
                    k=T*r//m;h=T*r-k*m;l=m-r
                    seen=set()
                    for q in range(lcm(T*l,T*r)):
                        a=(m-h)*q+r*(k+1-T)
                        fL,fH=frac(F((T-k)*a,T*l)),frac(F(k*a,T*r))
                        if (fL,fH) in seen or (fL==fH==0):continue
                        seen.add((fL,fH))
                        for groups in profiles(m,T,r,fL,fH):
                            doc=instance(m,T,r,q,groups)
                            if len(doc['orbits'])>350:
                                doc['status']='skipped_orbit_limit'
                            else:
                                A=[[F(x) for x in row] for row in doc['A']];b=list(map(F,doc['b']));end=doc['margin_count']
                                doc['margins']=phase_one(A[:end],b[:end])
                                doc['joint']=phase_one(A,b) if doc['margins']['feasible'] else None
                                doc['status']='verified_exact_linear_system'
                            doc['elapsed_seconds']=time.monotonic()-started
                            out.write(json.dumps(doc,sort_keys=True)+'\n');out.flush();cases+=1
                            if doc.get('margins',{}).get('feasible') is False or (doc.get('joint') and not doc['joint']['feasible']):
                                print(json.dumps(dict(obstruction=[m,T,r,q],groups=doc['profile_groups'],margins=doc['margins']['feasible'],eigen=doc['joint']['feasible'] if doc.get('joint') else None,cases=cases,elapsed=time.monotonic()-started)),flush=True)
        print(json.dumps(dict(cases=cases,elapsed=time.monotonic()-started)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--max-m',type=int,default=4);p.add_argument('--max-T',type=int,default=5);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590)
    scan(args.output,args.max_m,args.max_T)
