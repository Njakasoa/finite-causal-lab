"""Rational circuit closure with basis changes and explicit support-face guesses.
Only exact primal/global-dual equality certifies a result. Hints are discovery.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.analyze_failures import parallelogram_basis
from experiments.round22_minimal.factor_circuits import nullspace,factor
from experiments.round21_escape.search import matrix,rref,LinearProgram
from experiments.round19.analyze_obstruction import solve
from experiments.round23_algebraic.archive_io import archive_bytes,load_json


def interior_reference(d,ids):
    A=[[F(row[i]) for i in ids] for row in d['A']];b=list(map(F,d['b']));lp=LinearProgram(A,b);points=[]
    for j in range(len(ids)):
        point,_,_=lp.maximize([F(int(i==j)) for i in range(len(ids))])
        if point not in points:points.append(point)
    ref=[sum(p[j] for p in points)/len(points) for j in range(len(ids))]
    reduced=[i for i,x in zip(ids,ref) if x];full=[F(0)]*len(d['orbits'])
    for i,x in zip(ids,ref):full[i]=x
    return reduced,full


def dual_for(lp,cost,d):
    point,value,_=lp.maximize(cost);basis=lp.last_basis
    dual=solve([[F(row[j]) for row in d['A']] for j in basis],[cost[j] for j in basis])
    return point,value,dual


def close_support(row,ids,branch_pattern=None):
    d=row['instance'];o=row['optimization'];hint=list(map(F,o['face']['h']));ids,ref=interior_reference(d,ids);n=len(d['K']);K=list(map(F,d['K']));delta=list(map(F,d['delta']));A=[[F(r[j]) for j in ids] for r in d['A']];b=list(map(F,d['b']))
    dimension=len(ids)-len(rref(A,b)[1]);basis,_=parallelogram_basis(d,ids)
    if len(basis)<dimension:
        basis=nullspace(A)
    branches=[];circuits=[]
    for circuit_index,z in enumerate(basis):
        Q=[[sum(weight*F(d['orbits'][j]['counts'][p])*F(d['orbits'][j]['counts'][t]) for weight,j in zip(z,ids)) for t in range(n)] for p in range(n)]
        fact=factor(Q)
        if fact is None:raise ValueError('irreducible support circuit')
        u,v,scale=fact;normu=sum(abs(x) for x in u) or 1;normv=sum(abs(x) for x in v) or 1
        branch=0 if abs(sum(x*y for x,y in zip(u,hint)))/normu<=abs(sum(x*y for x,y in zip(v,hint)))/normv else 1
        if branch_pattern is not None:branch=branch_pattern[circuit_index]
        branches.append(u if branch==0 else v);circuits.append(dict(move=z,u=u,v=v,scale=scale,branch=branch))
    C,_,_=rref([list(map(F,r)) for r in d['gauges']]+branches,[F(0)]*(len(d['gauges'])+len(branches)))
    L=matrix(d,ref);p=len(C);M=[r+[C[j][i] for j in range(p)] for i,r in enumerate(L)];M.extend([r+[F(0)]*p for r in C])
    h=solve(M,[k*x for k,x in zip(K,delta)]+[F(0)]*p)[:n]
    Sh=[sum(F(c)*x for c,x in zip(orb['counts'],h)) for orb in d['orbits']]
    feasibleA=A+[[F(d['orbits'][j]['counts'][i])*Sh[j] for j in ids] for i in range(n)]
    feasibleb=b+[d['T']*K[i]*h[i]-K[i]*delta[i] for i in range(n)]
    lp=LinearProgram(feasibleA,feasibleb);point,_,_=lp.maximize([F(0)]*len(ids));w=[F(0)]*len(d['orbits'])
    for i,x in zip(ids,point):w[i]=x
    E=sum(k*x*y for k,x,y in zip(K,delta,h));cost=[d['T']*sum(F(c)*x*x for c,x in zip(o['counts'],h))-s*s for o,s in zip(d['orbits'],Sh)]
    full=LinearProgram(d['A'],b);_,maximum,dual=dual_for(full,cost,d)
    if maximum!=E:raise ValueError('global dual gap '+str(maximum-E))
    var_cost=[-F(o['sum'])**2 for o in d['orbits']];_,varmax,vdual=dual_for(full,var_cost,d)
    Vids=[j for j in range(len(w)) if sum(p*F(r[j]) for p,r in zip(vdual,d['A']))==var_cost[j]]
    assert all(j in Vids for j in ids);assert -varmax==F(o['minimum_variance'])
    return dict(instance=d,face_ids=Vids,support_ids=ids,minimum_variance=-varmax,variance_dual=vdual,weights=w,interior_weights=w,interior_min_weight=F(0),potential=h,energy=E,global_dual=dual,reference_weights=ref,linear_constraints=C,circuits=circuits,origin=row['origin'])


def support_guesses(row):
    d=row['instance'];o=row['optimization'];ids=o['face_ids'];yield ids
    # Discovery guesses use the archived feasible weights and potential only.
    ref=list(map(F,o['face']['weights']))
    for eps in (F(1,10**7),F(1,10**5),F(1,1000),F(1,100)):
        guess=[j for j in ids if ref[j]>eps]
        if guess:yield guess
    cost=list(map(F,o['face']['cost']));lp=LinearProgram(d['A'],list(map(F,d['b'])));_,_,dual=dual_for(lp,cost,d)
    slack=[sum(p*F(r[j]) for p,r in zip(dual,d['A']))-cost[j] for j in range(len(cost))]
    for eps in (F(1,10**5),F(1,10**7),F(1,10**9),F(0)):
        guess=[j for j in ids if slack[j]<=eps]
        if guess:yield guess


def main(args):
    start=time.monotonic();doc=load_json(args.input);closed=[];failed=[]
    for f in doc['failures']:
        if time.monotonic()-start>560:break
        row=f['row'];seen=set();attempts=[];cert=None
        for ids in support_guesses(row):
            key=tuple(ids)
            if key in seen:continue
            seen.add(key)
            try:cert=close_support(row,ids);break
            except (ValueError,AssertionError,ArithmeticError) as exc:attempts.append(dict(ids=ids,error=repr(exc)))
        if cert:closed.append(cert);summary=dict(status='closed_rational',energy=cert['energy'],support_face=len(cert['support_ids']),basis_dimension=len(cert['circuits']))
        else:failed.append(dict(failure=f,attempts=attempts));summary=dict(status='unresolved',attempts=len(attempts))
        print(json.dumps(dict(parameters=f['summary']['parameters'],**summary,seconds=time.monotonic()-start),default=str),flush=True)
    args.output.write_text(json.dumps(dict(schema='finite-causal-lab/linear-circuit-closure/v1',input_sha256=hashlib.sha256(archive_bytes(args.input)).hexdigest(),certificates=closed,failures=failed),default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(rational=len(closed),unresolved=len(failed),seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);args=p.parse_args()
    if args.output.exists():raise SystemExit('refusing to overwrite')
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main(args)
