"""Independent full-cell primal/dual review in Q[v]/(P), not a float proof."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, hashlib, json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram

P=(20736,-5184,111168,-44064,3529)
ENERGY_POLY=(10539100307773,-159772253787,896156307,-2209761,2025)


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


def build():
    lo,hi=F(3519,1000),F(3520,1000)
    assert evaluate(P,lo)>0>evaluate(P,hi)
    # P' is strictly negative throughout [3.519,3.520]; use direct interval arithmetic.
    deriv=Algebraic([P[1],2*P[2],3*P[3],4*P[4]])
    assert deriv.interval(lo,hi)[1]<0
    for _ in range(120):
        m=(lo+hi)/2
        if evaluate(P,m)>0:lo=m
        else:hi=m
    irreducible_quartic(P,17);irreducible_quartic(ENERGY_POLY,2)
    v=Algebraic([0,1]);theta=v-3;H=144-18*v-v*v
    p=(756-84*v)/H;d=-2/v;z=(1008-189*v)/H;x=(p+d)/2;y=(p-d)/2
    assert sign(theta,lo,hi)>0 and sign(1-theta,lo,hi)>0
    assert all(sign(q,lo,hi)>0 for q in (x,y-x,z-y))
    assert 4*p*z-3*p*p+3*d*d==0
    h=[-x,Algebraic(),x,Algebraic(),-y,Algebraic(),y,Algebraic(),-z,Algebraic(),z,Algebraic()]
    delta=[-10,0,10,0,-11,0,11,0,-14,0,14,0]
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
    assert E==(44100-7056*v)/H+2/v
    assert evaluate(ENERGY_POLY,E)==0
    costs=[3*sum(h[4*t+e[t]]*h[4*t+e[t]] for t in range(3))-s*s for e,s in zip(edges,sums)]
    dual,slacks,basis=dual_for(A,b,costs,lo,hi)
    assert sum(a*q for a,q in zip(b,dual))==E
    assert all(not weight or not slack for weight,slack in zip(w,slacks))
    # Explicit upper-layer failure away from the candidate: (x,y,z)=(1,2,10).
    alternative=[F(0)]*len(edges)
    for i in (0,2):alternative[lookup[(3,i,2-i)]]+=F(1,2)
    for high in (1,2):
        other=3-high
        for i in (0,2):
            e=[1,1,1];e[high]=3;e[0]=i;e[other]=2-i
            alternative[lookup[tuple(e)]]+=F(1,6)
            e[other]=1;alternative[lookup[tuple(e)]]+=F(1,6)
        e=[1,1,1];e[high]=3;alternative[lookup[tuple(e)]]+=F(1,3)
    assert all(sum(a*q for a,q in zip(row,alternative))==rhs for row,rhs in zip(A[12:],b[12:]))
    testh=[-1,0,1,0,-2,0,2,0,-10,0,10,0]
    testcost=[sum(testh[4*t+e[t]] for t in range(3))**2 for e in edges]
    uniform_upper=sum(F(1,3)*testcost[j] for j,e in enumerate(edges) if e.count(3)==1 and w[j])
    alternative_upper=sum(q*c for q,c in zip(alternative,testcost))
    assert uniform_upper==F(292,3) and alternative_upper==92
    assert alternative_upper<uniform_upper
    return dict(schema='finite-causal-lab/asymmetric-quartic-review/v1',parameter_polynomial=P,parameter_interval=list(map(str,(lo,hi))),energy_polynomial=ENERGY_POLY,irreducibility=dict(parameter_prime=17,energy_prime=2),potential=[q.serial() for q in h],energy=E.serial(),energy_interval=list(map(str,E.interval(lo,hi))),edges=edges,weights=[q.serial() for q in w],dual=[q.serial() for q in dual],slacks=[q.serial() for q in slacks],dual_basis=basis,positive_cells=sum(bool(q) for q in w),tight_cells=sum(not q for q in slacks),upper_coupling_caveat=dict(potential=[1,2,10],uniform_cost=str(uniform_upper),alternative_cost=str(alternative_upper),weights=list(map(str,alternative))))


def main():
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();start=time.monotonic();doc=build();a.output.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='verified',positive_cells=doc['positive_cells'],tight_cells=doc['tight_cells'],energy_interval=doc['energy_interval'],seconds=time.monotonic()-start),sort_keys=True))
if __name__=='__main__':signal.alarm(480);main()
