"""Targeted fully corrective discovery; no floating result is a certificate."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, json, math, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import instance, LinearProgram, energy, fsolve, matrix
from experiments.round23_algebraic.analyze_failures import parallelogram_basis
from experiments.round22_minimal.factor_circuits import nullspace, factor


def doc_for(rows):
    groups=[(1,1,[(1,F(d),False) for d in row]+[(1,F(0),True)]) for row in rows]
    return instance(4,3,1,2,groups)


def floating_solve(a,b):
    a=[[float(x) for x in r]+[float(y)] for r,y in zip(a,b)]
    n=len(b)
    for j in range(n):
        p=max(range(j,n),key=lambda i:abs(a[i][j]))
        if abs(a[p][j])<1e-13: raise ValueError('singular Newton')
        a[j],a[p]=a[p],a[j]
        x=a[j][j];a[j]=[v/x for v in a[j]]
        for i in range(n):
            if i!=j:
                x=a[i][j];a[i]=[v-x*w for v,w in zip(a[i],a[j])]
    return [r[-1] for r in a]


def mixture(vertices,coeff):
    return [sum(a*float(v[j]) for a,v in zip(coeff,vertices)) for j in range(len(vertices[0]))]


def correct(d,vertices,coeff,steps=60):
    for it in range(steps):
        w=mixture(vertices,coeff);value,h,cost=energy(d,w)
        grad=[-sum(float(x)*float(y) for x,y in zip(v,cost)) for v in vertices]
        active=[i for i,c in enumerate(coeff) if c>1e-11]
        enter=min(range(len(grad)),key=lambda i:grad[i])
        if enter not in active:active.append(enter)
        if len(active)<2:return coeff
        # L_v h differs by -S_v h; the common diagonal cancels.
        def hv(v):
            return [sum(float(weight)*sum(float(c)*x for c,x in zip(o['counts'],h))*float(o['counts'][i]) for weight,o in zip(v,d['orbits']) if weight) for i in range(len(d['K']))]
        base=active[-1];basevec=hv(vertices[base]);directions=[]
        for i in active[:-1]:directions.append([x-y for x,y in zip(hv(vertices[i]),basevec)])
        M=matrix(d,w,float)
        inverses=[fsolve(M+[[float(x) for x in r] for r in d['gauges']],v+[0.0]*len(d['gauges'])) for v in directions]
        H=[[2*sum(x*y for x,y in zip(v,u)) for u in inverses] for v in directions]
        rhs=[grad[base]-grad[i] for i in active[:-1]]
        try:
            scale=max([abs(x) for r in H for x in r]+[1.0])
            for i in range(len(H)):H[i][i]+=1e-11*scale
            local=floating_solve(H,rhs)
            direction=[0.0]*len(coeff)
            for i,x in zip(active[:-1],local):direction[i]=x
            direction[base]=-sum(local)
            slope=sum(g*x for g,x in zip(grad,direction))
            if slope>=-1e-14:raise ValueError('flat Newton')
        except ValueError:
            leave=max(active,key=lambda i:grad[i]);direction=[0.0]*len(coeff);direction[enter]=1.0;direction[leave]-=1.0
            slope=grad[enter]-grad[leave]
            if slope>=-1e-12:return coeff
        maxstep=min([1.0]+[-c/x for c,x in zip(coeff,direction) if x<0])
        if maxstep<1e-12:
            # A blocked Newton direction is replaced by one pair exchange.
            leave=max([i for i in active if coeff[i]>1e-11],key=lambda i:grad[i]);direction=[0.0]*len(coeff);direction[enter]=1.0;direction[leave]-=1.0;slope=grad[enter]-grad[leave];maxstep=coeff[leave]
            if slope>=-1e-12:return coeff
        step=maxstep
        accepted=False
        for ls in range(36):
            nc=[max(0.0,c+step*x) for c,x in zip(coeff,direction)];ss=sum(nc);nc=[x/ss for x in nc]
            try:nv=energy(d,mixture(vertices,nc))[0]
            except ValueError:nv=float('inf')
            if nv<=value+1e-4*step*slope:
                coeff=nc;accepted=True;break
            step/=2
        if not accepted:return coeff
        if max(abs(step*x) for x in direction)<1e-12:return coeff
    return coeff


def optimize(rows,iterations=30):
    d=doc_for(rows);lp=LinearProgram(d['A'],d['b']);vertices=[d['uniform']];coeff=[1.0]
    for it in range(iterations):
        w=mixture(vertices,coeff);value,h,cost=energy(d,w)
        vertex,upper,_=lp.maximize(cost,numeric=True)
        gap=float(upper)-float(value)
        if gap<1e-10:break
        if vertex not in vertices:vertices.append(vertex);coeff.append(0.0)
        coeff=correct(d,vertices,coeff)
        # Remove vertices driven exactly to zero.
        keep=[i for i,x in enumerate(coeff) if x>1e-12]
        vertices=[vertices[i] for i in keep];coeff=[coeff[i] for i in keep]
    w=mixture(vertices,coeff);value,h,cost=energy(d,w);_,upper,_=lp.maximize(cost,numeric=True)
    dual=fsolve([[float(row[j]) for row in d['A']] for j in lp.last_basis],[cost[j] for j in lp.last_basis])
    slack=[sum(p*float(r[j]) for p,r in zip(dual,d['A']))-cost[j] for j in range(len(w))]
    guessed=[j for j,v in enumerate(slack) if v<1e-7]
    A=[[r[j] for j in guessed] for r in d['A']]
    circuits=nullspace(A)
    quad_ranks=[]
    for z in circuits:
        Q=[[sum(a*F(d['orbits'][j]['counts'][i])*F(d['orbits'][j]['counts'][k]) for a,j in zip(z,guessed)) for k in range(12)] for i in range(len(d['K']))]
        quad_ranks.append(factor(Q) is not None)
    return dict(rows=rows,doc=d,weights=w,potential=h,energy=value,gap=float(upper)-value,slack=slack,guessed_support=guessed,coeff=coeff,vertices=vertices,iterations=it+1,circuits=len(circuits),factorable=quad_ranks)


def main():
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--case',type=int,default=-1);a=p.parse_args()
    cases=[((-2,-1,3),(-3,1,2),(-4,-1,5)),((-2,-1,3),(-4,1,3),(-5,2,3)),((-1,0,1),(-2,-1,3),(-3,1,2)),((-3,-1,4),(-4,-1,5),(-5,2,3)),((-5,-2,7),(-4,1,3),(-6,1,5)),((-2,-1,3),(-4,-1,5),(-6,-1,7))]
    if a.case>=0:cases=[cases[a.case]]
    start=time.monotonic();results=[]
    for rows in cases:
        r=optimize(rows);r['elapsed_seconds']=time.monotonic()-start;results.append(r)
        print(json.dumps({k:v for k,v in r.items() if k in ('rows','energy','gap','iterations','circuits','factorable','elapsed_seconds','guessed_support')},default=str),flush=True)
    a.output.write_text(json.dumps(dict(schema='finite-causal-lab/asymmetric-discovery/v1',results=results),default=str,indent=2,sort_keys=True)+'\n')

if __name__=='__main__':signal.alarm(480);main()
