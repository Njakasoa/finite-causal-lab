"""Exact reduced (4,5,6) primal/dual certificate in a quartic field."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, hashlib, json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram

P=(20736,-5184,20448,-8064,649)
ENERGY_POLY=()


def rational_solve(A,b):
    a=[[F(x) for x in row]+[F(v)] for row,v in zip(A,b)]
    n=len(A[0]);r=0;piv=[]
    for j in range(n):
        q=next((i for i in range(r,len(a)) if a[i][j]),None)
        if q is None:continue
        a[r],a[q]=a[q],a[r];s=a[r][j];a[r]=[x/s for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][j]:
                s=a[i][j];a[i]=[x-s*y for x,y in zip(a[i],a[r])]
        piv.append(j);r+=1
        if r==len(a):break
    assert all(any(row[:-1]) or not row[-1] for row in a)
    x=[F(0)]*n
    for i,j in enumerate(piv):x[j]=a[i][-1]
    return x


class Algebraic:
    def __init__(self,a=0):
        if isinstance(a,Algebraic):self.c=a.c;return
        if not isinstance(a,(list,tuple)):a=[a]
        a=list(map(F,a))
        while len(a)>4:
            k=len(a)-1;s=a[-1]/P[-1]
            for i,x in enumerate(P):a[k-4+i]-=s*x
            a.pop()
        self.c=tuple(a+[F(0)]*(4-len(a)))
    def __add__(a,b):
        b=Algebraic(b);return Algebraic([x+y for x,y in zip(a.c,b.c)])
    __radd__=__add__
    def __neg__(a):return Algebraic([-x for x in a.c])
    def __sub__(a,b):return a+-Algebraic(b)
    def __rsub__(a,b):return Algebraic(b)+-a
    def __mul__(a,b):
        b=Algebraic(b);c=[F(0)]*7
        for i,x in enumerate(a.c):
            for j,y in enumerate(b.c):c[i+j]+=x*y
        return Algebraic(c)
    __rmul__=__mul__
    def inverse(a):
        cols=[(a*Algebraic([0]*j+[1])).c for j in range(4)]
        return Algebraic(rational_solve(list(zip(*cols)),[1,0,0,0]))
    def __truediv__(a,b):return a*Algebraic(b).inverse()
    def __rtruediv__(a,b):return Algebraic(b)*a.inverse()
    def __bool__(a):return any(a.c)
    def __eq__(a,b):return a.c==Algebraic(b).c
    def interval(a,lo,hi):
        l=r=F(0)
        for x in reversed(a.c):
            vals=[l*lo,l*hi,r*lo,r*hi];l=min(vals)+x;r=max(vals)+x
        return l,r
    def serial(a):return list(map(str,a.c))


def evaluate(p,x):
    v=0
    for c in reversed(p):v=v*x+c
    return v


def sign(q,lo,hi):
    if not q:return 0
    a,b=q.interval(lo,hi)
    assert a>0 or b<0,('unresolved sign',q.c,a,b)
    return 1 if a>0 else -1


def dual_for(A,b,cost,lo,hi):
    lp=LinearProgram(A,b)
    midpoint=(lo+hi)/2
    numeric=[float(sum(c*midpoint**i for i,c in enumerate(v.c))) for v in cost]
    lp.maximize(numeric,numeric=True)
    ids=lp.last_basis
    # This is a rational inverse map applied to four exact coefficient vectors.
    dual_coeff=[rational_solve([[row[j] for row in A] for j in ids],[cost[j].c[k] for j in ids]) for k in range(4)]
    dual=[Algebraic([dual_coeff[k][j] for k in range(4)]) for j in range(len(A))]
    slacks=[sum(v*row[j] for v,row in zip(dual,A))-cost[j] for j in range(len(cost))]
    assert all(sign(q,lo,hi)>=0 for q in slacks)
    return dual,slacks,ids


def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:a.pop()
    return a


def mod_remainder(a,b,p):
    a=trim([x%p for x in a]);b=trim([x%p for x in b])
    while len(a)>=len(b) and any(a):
        s=a[-1]*pow(b[-1],-1,p)%p;k=len(a)-len(b)
        for i,x in enumerate(b):a[k+i]=(a[k+i]-s*x)%p
        a=trim(a)
    return a


def irreducible_quartic(a,p):
    assert a[-1]%p
    assert all(evaluate(a,i)%p for i in range(p))
    assert all(any(mod_remainder(a,[i,j,1],p)) for i,j in product(range(p),repeat=2))


def polyadd(a,b):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def polymul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return trim(out)
def polydet(A):
    n=len(A);dp={0:[1]}
    for mask in range(1<<n):
        if mask not in dp:continue
        i=mask.bit_count()
        if i==n:continue
        for j in range(n):
            if mask>>j&1:continue
            value=polymul(dp[mask],A[i][j])
            if (mask>>(j+1)).bit_count()%2:value=[-x for x in value]
            target=mask|1<<j;dp[target]=polyadd(dp.get(target,[0]),value)
    return dp[(1<<n)-1]
def energy_polynomial():
    # Resultant in v of P(v) and E*v*H - v*(8100-1296v) - 2H.
    R=[[-288],[-8064,144],[1298,-18],[0,-1]]
    rows=[]
    for shift in range(3):rows.append([[0]]*shift+[[x] for x in reversed(P)]+[[0]]*(2-shift))
    for shift in range(4):rows.append([[0]]*shift+list(reversed(R))+[[0]]*(3-shift))
    out=polydet(rows)
    from math import gcd
    g=gcd(*out);out=[x//g for x in out]
    if out[-1]<0:out=[-x for x in out]
    assert len(out)==5
    return tuple(out)
def first_irreducible_prime(poly):
    for prime in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        try:irreducible_quartic(poly,prime)
        except (AssertionError,ValueError):continue
        return prime
    raise ValueError('no modular irreducibility witness in fixed prime list')
def rank_mod(tab,prime):
    tab=[r[:] for r in tab];rank=0;names=list(range(len(tab)));chosen=[]
    for j in range(len(tab[0])):
        k=next((i for i in range(rank,len(tab)) if tab[i][j]%prime),None)
        if k is None:continue
        tab[rank],tab[k]=tab[k],tab[rank];names[rank],names[k]=names[k],names[rank];chosen.append(names[rank]);s=pow(tab[rank][j],-1,prime);tab[rank]=[x*s%prime for x in tab[rank]]
        for i in range(rank+1,len(tab)):
            s=tab[i][j];tab[i]=[(x-s*y)%prime for x,y in zip(tab[i],tab[rank])]
        rank+=1
        if rank==len(tab):break
    return rank,chosen
def rank_certificate(A,sums,edges,h,slacks):
    ids=[j for j,s in enumerate(slacks) if not s]
    M=[[Algebraic(r[j]) for j in ids] for r in A]
    M += [[Algebraic(e[t]==i)*sums[j] for j,e in enumerate(edges) if j in ids] for t in range(3) for i in range(4)]
    for prime in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        if any(c.denominator%prime==0 for row in M for q in row for c in q.c):continue
        for root in range(prime):
            if evaluate(P,root)%prime:continue
            tab=[[sum(c.numerator*pow(c.denominator,-1,prime)*pow(root,i,prime) for i,c in enumerate(q.c))%prime for q in row] for row in M]
            rank,chosen=rank_mod(tab,prime)
            if rank==len(ids):return dict(tight_ids=ids,prime=prime,root=root,rank=rank,minor_rows=chosen,unique=True)
    raise ValueError('no modular uniqueness witness in fixed prime list')
def cp_seed(q,edges,delta):
    assert q%3==2
    degrees=[[int(F(q-2,3)+delta[4*t+i]) for i in range(3)]+[0] for t in range(3)]
    assert all(sum(r)==q-2 and min(r)>=0 and max(r)<=q for r in degrees)
    lower=[[i for i in range(3) for _ in range(degrees[t][i])] for t in range(3)]
    counts={e:0 for e in edges}
    for e in zip(*lower):counts[e]+=1
    patterns=[high for high in range(3) for _ in range(q+1)]
    upper=[[i for i in range(3) for _ in range(q-degrees[t][i])] for t in range(3)];positions=[0]*3
    for high in patterns:
        cell=[]
        for t in range(3):
            if t==high:cell.append(3)
            else:cell.append(upper[t][positions[t]]);positions[t]+=1
        counts[tuple(cell)]+=1
    out=[counts[e] for e in edges]
    assert sum(out)==4*q+1
    for t in range(3):
        for i in range(4):
            assert sum(a for e,a in zip(edges,out) if e[t]==i)==q+int(i==3)
            assert sum(a for e,a in zip(edges,out) if e.count(3)==0 and e[t]==i)==degrees[t][i]
    return dict(q=q,integer_weights=out,lower_degrees=degrees)

ENERGY_POLY=energy_polynomial()

def build():
    lo,hi=F(3597,1000),F(3598,1000)
    assert evaluate(P,lo)>0>evaluate(P,hi)
    # P' is strictly negative throughout [3.597,3.598]; use direct interval arithmetic.
    deriv=Algebraic([P[1],2*P[2],3*P[3],4*P[4]])
    assert deriv.interval(lo,hi)[1]<0
    for _ in range(120):
        m=(lo+hi)/2
        if evaluate(P,m)>0:lo=m
        else:hi=m
    parameter_prime=first_irreducible_prime(P);energy_prime=first_irreducible_prime(ENERGY_POLY)
    v=Algebraic([0,1]);theta=v-3;H=144-18*v-v*v
    p=(324-36*v)/H;d=-2/v;z=(432-81*v)/H;x=(p+d)/2;y=(p-d)/2
    assert sign(theta,lo,hi)>0 and sign(1-theta,lo,hi)>0
    assert all(sign(q,lo,hi)>0 for q in (x,y-x,z-y))
    assert 4*p*z-3*p*p+3*d*d==0
    h=[-x,Algebraic(),x,Algebraic(),-y,Algebraic(),y,Algebraic(),-z,Algebraic(),z,Algebraic()]
    delta=[-4,0,4,0,-5,0,5,0,-6,0,6,0]
    edges=[e for e in product(range(4),repeat=3) if e.count(3)<=1]
    A=[[F(e[t]==i and e.count(3)==layer) for e in edges] for layer in (0,1) for t in range(3) for i in range(4)]
    b=[F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1) for layer in (0,1) for t in range(3) for i in range(4)]
    w=[Algebraic() for _ in edges];lookup={e:i for i,e in enumerate(edges)}
    # Lower layer: all six permutations of (-1,0,1), and the two aligned atoms.
    for e in product(range(3),repeat=3):
        if sorted(e)==[0,1,2]:w[lookup[e]]+=(1-theta)/6
    for e in ((0,0,2),(2,2,0),(1,1,1)):w[lookup[e]]+=theta/3
    # Upper layer: a uniform reverse permutation in each pair of low modes.
    for high in range(3):
        others=[t for t in range(3) if t!=high]
        for i in range(3):
            e=[0]*3;e[high]=3;e[others[0]]=i;e[others[1]]=2-i
            w[lookup[tuple(e)]]+=F(1,3)
    assert all(sum(a*q for a,q in zip(row,w))==rhs for row,rhs in zip(A,b))
    assert all(sign(q,lo,hi)>=0 for q in w)
    sums=[sum(h[4*t+e[t]] for t in range(3)) for e in edges]
    inverse=[3*q-sum(w[j]*sums[j] for j,e in enumerate(edges) if e[t]==i) for t in range(3) for i,q in enumerate(h[4*t:4*t+4])]
    assert inverse==[Algebraic(q) for q in delta]
    E=sum(a*q for a,q in zip(delta,h))
    assert E==(8100-1296*v)/H+2/v
    assert evaluate(ENERGY_POLY,E)==0
    assert sign(E-F(52403,1000),lo,hi)>0 and sign(F(52404,1000)-E,lo,hi)>0
    costs=[3*sum(h[4*t+e[t]]*h[4*t+e[t]] for t in range(3))-s*s for e,s in zip(edges,sums)]
    dual,slacks,basis=dual_for(A,b,costs,lo,hi)
    assert sum(a*q for a,q in zip(b,dual))==E
    assert all(not weight or not slack for weight,slack in zip(w,slacks))
    rank=rank_certificate(A,sums,edges,h,slacks)
    seeds=[cp_seed(q,edges,delta) for q in (20,26)]
    return dict(schema='finite-causal-lab/reduced-quartic-profile/v1',amplitudes=[4,5,6],parameter_polynomial=P,parameter_interval=list(map(str,(lo,hi))),energy_polynomial=ENERGY_POLY,irreducibility=dict(parameter_prime=parameter_prime,energy_prime=energy_prime),potential=[q.serial() for q in h],energy=E.serial(),energy_interval=list(map(str,E.interval(lo,hi))),energy_isolating_interval=['52403/1000','13101/250'],edges=edges,weights=[q.serial() for q in w],dual=[q.serial() for q in dual],slacks=[q.serial() for q in slacks],dual_basis=basis,positive_cells=sum(bool(q) for q in w),tight_cells=sum(not q for q in slacks),uniqueness=rank,cp_seeds=seeds,cp_threshold_q=20,ig_seed_q=26)


def main():
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();start=time.monotonic();doc=build();a.output.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='verified',positive_cells=doc['positive_cells'],tight_cells=doc['tight_cells'],energy_interval=doc['energy_interval'],seconds=time.monotonic()-start),sort_keys=True))
if __name__=='__main__':signal.alarm(480);main()
