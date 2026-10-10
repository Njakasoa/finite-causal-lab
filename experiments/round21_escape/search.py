"""Bounded search for a minimal IG profile escaping its variance face.

Discovery can use floats, but every separation is verified over Fraction:
  E(global feasible witness) < 2 delta.h - max_{variance face} Q_B(h).
No numerical optimizer is used as a proof. One process, <=590 seconds.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, lcm
from pathlib import Path
import argparse, hashlib, json, random, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round19.explore_attainment import compositions, profiles, frac
from experiments.round19.analyze_obstruction import solve as exact_solve


def rref(A,b):
    tab=[[F(v) for v in row]+[F(rhs)] for row,rhs in zip(A,b)]
    piv=[];p=0
    for j in range(len(A[0])):
        i=next((i for i in range(p,len(tab)) if tab[i][j]),None)
        if i is None:continue
        tab[p],tab[i]=tab[i],tab[p];v=tab[p][j];tab[p]=[x/v for x in tab[p]]
        for z in range(len(tab)):
            if z!=p and tab[z][j]:
                v=tab[z][j];tab[z]=[x-v*y for x,y in zip(tab[z],tab[p])]
        piv.append(j);p+=1
        if p==len(tab):break
    if any(not any(row[:-1]) and row[-1] for row in tab):raise ValueError('inconsistent constraints')
    return [row[:-1] for row in tab[:p]],[row[-1] for row in tab[:p]],piv


class LinearProgram:
    """Exact tableaux; numerical objectives only during explicitly tagged discovery."""
    def __init__(self,A,b):
        A,b,_=rref(A,b);self.A=A;self.b=b;self.n=len(A[0]);n=self.n;R=len(b)
        signs=[1 if v>=0 else -1 for v in b]
        tab=[[s*x for x in row]+[F(int(i==j)) for j in range(R)]+[s*v] for i,(s,row,v) in enumerate(zip(signs,A,b))]
        basis=list(range(n,n+R));cost=[F(0)]*n+[F(-1)]*R
        tab,basis,value,_=self._run(tab,basis,cost,False)
        if value:raise ValueError('infeasible')
        for i in range(R):
            if basis[i]>=n:
                j=next((j for j in range(n) if j not in basis and tab[i][j]),None)
                if j is None:raise ArithmeticError('redundant phase-I row')
                self._pivot(tab,basis,i,j)
        self.tab=[[v for v in row[:n]]+[row[-1]] for row in tab];self.basis=basis
    @staticmethod
    def _pivot(tab,basis,i,j):
        scale=tab[i][j];tab[i]=[v/scale for v in tab[i]]
        for z in range(len(tab)):
            if z!=i and tab[z][j]:
                scale=tab[z][j];tab[z]=[a-scale*v for a,v in zip(tab[z],tab[i])]
        basis[i]=j
    @classmethod
    def _run(cls,tab,basis,cost,numeric):
        eps=1e-10 if numeric else 0;n=len(cost);pivots=0
        reduced=[cost[j]-sum(cost[k]*row[j] for k,row in zip(basis,tab)) for j in range(n)]
        value=sum(cost[k]*row[-1] for k,row in zip(basis,tab))
        while True:
            enter=next((j for j,v in enumerate(reduced) if v>eps),None)
            if enter is None:break
            choices=[(row[-1]/row[enter],basis[i],i) for i,row in enumerate(tab) if row[enter]>0]
            if not choices:raise ArithmeticError('unbounded')
            leave=min(choices)[2];cls._pivot(tab,basis,leave,enter)
            scale=reduced[enter];value+=scale*tab[leave][-1]
            reduced=[a-scale*v for a,v in zip(reduced,tab[leave][:-1])]
            pivots+=1
            if pivots>4000:raise TimeoutError('LP pivot limit')
        return tab,basis,value,pivots
    def maximize(self,cost,numeric=False):
        if numeric:cost=list(map(float,cost))
        else:cost=list(map(F,cost))
        tab,basis,value,pivots=self._run([row[:] for row in self.tab],self.basis[:],cost,numeric)
        self.last_basis=basis[:]
        x=[F(0)]*self.n
        for k,row in zip(basis,tab):x[k]=row[-1]
        assert all(sum(a*v for a,v in zip(row,x))==rhs for row,rhs in zip(self.A,self.b))
        assert min(x)>=0
        if not numeric:
            assert value==sum(c*v for c,v in zip(cost,x))
            assert all(cost[j]-sum(cost[k]*row[j] for k,row in zip(basis,tab))<=0 for j in range(self.n))
        return x,value,pivots


def instance(m,T,r,q,groups):
    l=m-r;k=T*r//m;h=T*r-k*m;a=(m-h)*q+r*(k+1-T)
    dL=F((T-k)*a,T*l);dH=F(k*a,T*r)
    uL=F((T-k)*(m-h),T*l);uH=F(k*(m-h),T*r)
    flat=[(g,n,mul,F(v),high) for g,(n,_,cats) in enumerate(groups) for mul,v,high in cats]
    K=[n*mul for g,n,mul,v,high in flat];delta=[v for g,n,mul,v,high in flat]
    orbits=[];face=[];uniform=[]
    layers=[k]+([k+1] if h else [])
    for count_rows in product(*(list(compositions(n,len(cats))) for n,_,cats in groups)):
        counts=sum((tuple(row) for row in count_rows),());j=sum(c*e[4] for c,e in zip(counts,flat))
        if j not in layers:continue
        S=sum(c*v for c,v in zip(counts,delta));f=frac((T-j)*dL+j*dH)
        ids=(S==(-f) or (f and S==1-f))
        cardinality=1
        for row,(n,_,cats) in zip(count_rows,groups):
            rest=n;ways=1
            for c,(mul,v,high) in zip(row,cats):ways*=comb(rest,c)*mul**c;rest-=c
            cardinality*=ways
        orbits.append(dict(layer=j,sum=S,counts=counts,face=bool(ids),cardinality=cardinality))
        uniform.append(F((m-h) if j==k else h,comb(T,j)*l**(T-j)*r**j)*cardinality)
        face.append(bool(ids))
    A=[];b=[]
    for j in layers:
        for i,(g,n,mul,v,high) in enumerate(flat):
            A.append([F(o['counts'][i]) if o['layer']==j else F(0) for o in orbits])
            u=uH if high else uL;b.append(K[i]*(u if j==k else 1-u))
    gauges=[]
    for z in range(len(groups)):
        gauges.append([F(mul) if g==z else F(0) for g,n,mul,v,high in flat])
    D=sum(F((m-h) if j==k else h)*frac((T-j)*dL+j*dH)*(1-frac((T-j)*dL+j*dH)) for j in layers)
    assert all(sum(x*w for x,w in zip(row,uniform))==v for row,v in zip(A,b))
    assert all(sum(g*d for g,d in zip(row,delta))==0 for row in gauges)
    return dict(m=m,T=T,r=r,q=q,groups=groups,K=K,delta=delta,orbits=orbits,A=A,b=b,gauges=gauges,D=D,uniform=uniform,N=sum(k*d*d for k,d in zip(K,delta)))


def matrix(doc,w,cast=F):
    T=doc['T'];K=doc['K'];counts=[o['counts'] for o in doc['orbits']];n=len(K)
    return [[cast(T*K[i] if i==j else 0)-sum(cast(x)*c[i]*c[j] for x,c in zip(w,counts) if x) for j in range(n)] for i in range(n)]


def fsolve(M,b):
    tab=[list(row)+[float(v)] for row,v in zip(M,b)];n=len(M[0]);p=0;cols=[]
    for j in range(n):
        i=max(range(p,len(tab)),key=lambda i:abs(tab[i][j]),default=None)
        if i is None or abs(tab[i][j])<1e-12:continue
        tab[p],tab[i]=tab[i],tab[p];scale=tab[p][j];tab[p]=[x/scale for x in tab[p]]
        for i in range(len(tab)):
            if i!=p:
                scale=tab[i][j];tab[i]=[x-scale*y for x,y in zip(tab[i],tab[p])]
        cols.append(j);p+=1
        if p==len(tab):break
    if any(max(map(abs,row[:-1]),default=0)<1e-9 and abs(row[-1])>1e-7 for row in tab):raise ValueError('singular energy')
    x=[0.0]*n
    for i,j in enumerate(cols):x[j]=tab[i][-1]
    return x


def energy(doc,w,exact=False):
    K=doc['K'];d=doc['delta'];T=doc['T'];n=len(K)
    if exact:
        M=matrix(doc,w);h=exact_solve(M+doc['gauges'],[k*v for k,v in zip(K,d)]+[F(0)]*len(doc['gauges']))
    else:
        M=matrix(doc,w,float);h=fsolve(M+[list(map(float,g)) for g in doc['gauges']],[float(k*v) for k,v in zip(K,d)]+[0.0]*len(doc['gauges']))
    value=sum(k*v*x for k,v,x in zip(K,d,h))
    cost=[T*sum(c*x*x for c,x in zip(o['counts'],h))-sum(c*x for c,x in zip(o['counts'],h))**2 for o in doc['orbits']]
    return value,h,cost


def optimize(doc,ids,iterations=120):
    lp=LinearProgram([[row[i] for i in ids] for row in doc['A']],doc['b'])
    vertices=[];coeff=[];seed=random.Random(731)
    for z in range(12):
        v,_,_=lp.maximize([seed.uniform(-1,1) for _ in ids],numeric=True)
        full=[F(0)]*len(doc['orbits'])
        for i,x in zip(ids,v):full[i]=x
        if full not in vertices:vertices.append(full)
    coeff=[1.0/len(vertices)]*len(vertices)
    w=[sum(a*float(v[j]) for a,v in zip(coeff,vertices)) for j in range(len(doc['orbits']))]
    for iteration in range(iterations):
        val,h,cost=energy(doc,w)
        local,upper,_=lp.maximize([cost[i] for i in ids],numeric=True)
        v=[F(0)]*len(w)
        for i,x in zip(ids,local):v[i]=x
        gap=float(upper)-float(val)
        if gap<1e-9:break
        if v not in vertices:vertices.append(v);coeff.append(0.0)
        idx=vertices.index(v);d=[float(y)-x for x,y in zip(w,v)]
        # Golden search for the energy on a feasible segment, discovery only.
        lo=0.0;hi=1.0-1e-10
        for z in range(32):
            t1=lo+(hi-lo)/3;t2=hi-(hi-lo)/3
            try:e1=energy(doc,[x+t1*y for x,y in zip(w,d)])[0]
            except ValueError:e1=float('inf')
            try:e2=energy(doc,[x+t2*y for x,y in zip(w,d)])[0]
            except ValueError:e2=float('inf')
            if e1<e2:hi=t2
            else:lo=t1
        step=(lo+hi)/2
        coeff=[(1-step)*a for a in coeff];coeff[idx]+=step
        w=[sum(a*float(v[j]) for a,v in zip(coeff,vertices)) for j in range(len(w))]
    scale=10**8;num=[max(0,round(a*scale)) for a in coeff];num[max(range(len(num)),key=lambda i:num[i])]+=scale-sum(num)
    exact_w=[sum(F(a,scale)*v[j] for a,v in zip(num,vertices)) for j in range(len(w))]
    exact_value,exact_h,exact_cost=energy(doc,exact_w,True)
    _,linear_max,pivots=lp.maximize([exact_cost[i] for i in ids])
    lower=2*exact_value-linear_max
    return dict(weights=exact_w,value=exact_value,h=exact_h,cost=exact_cost,lower=lower,iterations=iteration+1,lp_pivots=pivots,gap=exact_value-lower)


def run_case(doc,iterations,ids=None,minimum_variance=None):
    if ids is None:ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
    if minimum_variance is None:minimum_variance=doc['D']
    face=optimize(doc,ids,iterations)
    all_ids=list(range(len(doc['orbits'])))
    full_lp=LinearProgram(doc['A'],doc['b'])
    direction,max_cost,_=full_lp.maximize(face['cost'])
    # A negative outward derivative need not suffice; seek a strict rational gap.
    candidates=[]
    for t in (F(1,10000),F(1,1000),F(1,100),F(1,20),F(1,10),F(1,5),F(1,2)):
        w=[(1-t)*a+t*b for a,b in zip(face['weights'],direction)]
        E,h,cost=energy(doc,w,True);candidates.append((E,t,w,h))
    best=min(candidates,key=lambda x:x[0])
    cert=best[0]<face['lower']
    if cert:
        assert all(sum(a*w for a,w in zip(row,best[2]))==b for row,b in zip(doc['A'],doc['b']))
        variance=sum(w*o['sum']**2 for w,o in zip(best[2],doc['orbits']))
        assert variance>minimum_variance
    return dict(instance=doc,face=face,face_ids=ids,minimum_variance=minimum_variance,global_derivative=face['value']-max_cost,
                outward_vertex=direction,best=dict(value=best[0],step=best[1],weights=best[2],h=best[3]),
                separation=cert,strict_gap=face['lower']-best[0])


def main(args):
    start=time.monotonic();archive=ROOT/'experiments/round19/expanded_scan.jsonl';rows=[json.loads(s) for s in archive.read_text().splitlines()]
    selected=[]
    seen=set()
    for row in rows:
        key=(row['m'],row['T'],row['r'])
        if key in seen or not row.get('margins',{}).get('feasible') or row.get('joint',{}).get('feasible') is not False:continue
        if args.case=='higher' and key!=(5,7,2):continue
        if args.case=='commensurate' and key!=(6,3,3):continue
        seen.add(key);groups=[(n,a,[(mul,F(v),high) for mul,v,high in cats]) for n,a,cats in row['profile_groups']]
        selected.append(instance(row['m'],row['T'],row['r'],row['q'],groups))
    with args.output.open('x') as out:
        for doc in selected:
            try:result=run_case(doc,args.iterations)
            except (ValueError,AssertionError) as exc:result=dict(instance=doc,status='failed',error=repr(exc))
            result['elapsed_seconds']=time.monotonic()-start
            out.write(json.dumps(result,default=str,sort_keys=True)+'\n');out.flush()
            info={k:doc[k] for k in ('m','T','r','q','N','D')};info['orbits']=len(doc['orbits']);info['seconds']=result['elapsed_seconds']
            if 'face' in result:info.update({k:result[k] for k in ('separation','strict_gap','global_derivative')},face_iterations=result['face']['iterations'],face_gap=result['face']['gap'])
            else:info.update(status=result['status'],error=result['error'])
            print(json.dumps(info,default=str),flush=True)
    print(json.dumps(dict(seconds=time.monotonic()-start,input_sha256=hashlib.sha256(archive.read_bytes()).hexdigest())),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--iterations',type=int,default=100);p.add_argument('--case',choices=['all','higher','commensurate'],default='all');args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590)
    main(args)
