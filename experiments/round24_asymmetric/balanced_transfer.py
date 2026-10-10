"""Bounded targeted transfer to balanced two-level blocks; numerical discovery only."""
from fractions import Fraction as F
from pathlib import Path
import json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import instance, LinearProgram, energy, rref, matrix, fsolve
from experiments.round24_asymmetric.discover import correct, mixture
from experiments.round23_algebraic.analyze_failures import parallelogram_basis
from experiments.round22_minimal.factor_circuits import nullspace, factor
from experiments.round19.analyze_obstruction import solve


def document(js):
    # m8,T3,r3,q1 mod45: all eventual profiles have fractions 8/15 and 4/9.
    # j is the integer high-degree correction; sum_t j_t=4.
    assert sum(js)==4
    groups=[]
    for j in js:
        lowbase,lowcount=divmod(4-j,5);highbase,highcount=divmod(j,3)
        cats=[]
        for mult,d,high in ((5-lowcount,F(lowbase)-F(8,15),False),(lowcount,F(lowbase)+F(7,15),False),(3-highcount,F(highbase)-F(4,9),True),(highcount,F(highbase)+F(5,9),True)):
            if mult:cats.append((mult,d,high))
        groups.append((1,1,cats))
    return instance(8,3,3,1,groups)


def discover(d,iterations=50):
    lp=LinearProgram(d['A'],d['b']);vertices=[d['uniform']];coeff=[1.0]
    for it in range(iterations):
        w=mixture(vertices,coeff);value,h,cost=energy(d,w);vertex,upper,_=lp.maximize(cost,numeric=True)
        if float(upper)-value<1e-10:break
        if vertex not in vertices:vertices.append(vertex);coeff.append(0.0)
        coeff=correct(d,vertices,coeff,steps=100)
        keep=[i for i,x in enumerate(coeff) if x>1e-12];vertices=[vertices[i] for i in keep];coeff=[coeff[i] for i in keep]
    w=mixture(vertices,coeff);value,h,cost=energy(d,w);_,upper,_=lp.maximize(cost,numeric=True)
    dual=fsolve([[float(row[j]) for row in d['A']] for j in lp.last_basis],[cost[j] for j in lp.last_basis])
    slack=[sum(p*float(r[j]) for p,r in zip(dual,d['A']))-cost[j] for j in range(len(w))]
    ids=[j for j,v in enumerate(slack) if v<1e-7]
    return dict(weights=w,potential=h,energy=value,gap=float(upper)-value,slack=slack,support=ids,iterations=it+1)


def attempt_close(d,result):
    ids=result['support'];A=[[F(row[j]) for j in ids] for row in d['A']];b=d['b'];n=len(d['K'])
    lp=LinearProgram(A,b);points=[]
    for j in range(len(ids)):
        point,_,_=lp.maximize([F(i==j) for i in range(len(ids))]);points.append(point)
    ref=[sum(p[j] for p in points)/len(points) for j in range(len(ids))]
    if not all(ref):raise ValueError('support contains forced zeros')
    dimension=len(ids)-len(rref(A,b)[1]);basis,_=parallelogram_basis(d,ids)
    if len(basis)<dimension:basis=nullspace(A)
    forms=[]
    for z in basis:
        Q=[[sum(weight*F(d['orbits'][j]['counts'][i])*F(d['orbits'][j]['counts'][k]) for weight,j in zip(z,ids)) for k in range(n)] for i in range(n)]
        ft=factor(Q)
        if ft is None:raise ValueError('nonfactorable circuit')
        u,v,_=ft;hint=result['potential'];a=abs(sum(float(x)*y for x,y in zip(u,hint)))/(sum(abs(x) for x in u) or 1);bb=abs(sum(float(x)*y for x,y in zip(v,hint)))/(sum(abs(x) for x in v) or 1)
        forms.append(u if a<bb else v)
    C,_,_=rref(d['gauges']+forms,[F(0)]*(len(d['gauges'])+len(forms)))
    w=[F(0)]*len(d['orbits'])
    for j,q in zip(ids,ref):w[j]=q
    L=matrix(d,w);p=len(C);M=[r+[C[j][i] for j in range(p)] for i,r in enumerate(L)]+[r+[F(0)]*p for r in C]
    h=solve(M,[k*q for k,q in zip(d['K'],d['delta'])]+[F(0)]*p)[:n]
    sums=[sum(F(c)*x for c,x in zip(o['counts'],h)) for o in d['orbits']]
    AA=A+[[F(d['orbits'][j]['counts'][i])*sums[j] for j in ids] for i in range(n)]
    bb=b+[d['T']*k*h[i]-k*d['delta'][i] for i,k in enumerate(d['K'])]
    primal=LinearProgram(AA,bb);point,_,_=primal.maximize([F(0)]*len(ids));w=[F(0)]*len(w)
    for j,q in zip(ids,point):w[j]=q
    E=sum(k*q*x for k,q,x in zip(d['K'],d['delta'],h));cost=[d['T']*sum(F(c)*x*x for c,x in zip(o['counts'],h))-s*s for o,s in zip(d['orbits'],sums)]
    full=LinearProgram(d['A'],b);_,maximum,_=full.maximize(cost)
    if maximum!=E:raise ValueError('global dual gap '+str(maximum-E))
    dual=solve([[r[j] for r in d['A']] for j in full.last_basis],[cost[j] for j in full.last_basis])
    assert all(sum(p*r[j] for p,r in zip(dual,d['A']))>=cost[j] for j in range(len(w)))
    return dict(energy=E,potential=h,weights=w,dual=dual,support=ids)


def main():
    start=time.monotonic();results=[]
    for js in ((-4,2,6),(-5,4,5),(-10,4,10),(-4,-1,9),(-2,1,5),(0,1,3)):
        d=document(js);r=discover(d);out=dict(high_corrections=js,doc=d,discovery=r)
        try:out['closure']=attempt_close(d,r);out['status']='rational_verified'
        except (ValueError,AssertionError,ArithmeticError) as exc:out['status']='unresolved';out['failure']=repr(exc)
        out['elapsed_seconds']=time.monotonic()-start;results.append(out)
        print(json.dumps(dict(high_corrections=js,status=out['status'],energy=r['energy'],gap=r['gap'],support=len(r['support']),seconds=out['elapsed_seconds'],failure=out.get('failure')),default=str),flush=True)
    Path(sys.argv[1]).write_text(json.dumps(dict(schema='finite-causal-lab/balanced-transfer/v1',results=results),default=str,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':signal.alarm(480);main()
