"""Close a transport-face energy by rational linear circuit branches.
Every result is certified by a full primal/dual equality, not by the branch guess.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round22_minimal.factor_circuits import nullspace,factor
from experiments.round21_escape.search import matrix,rref,LinearProgram
from experiments.round19.analyze_obstruction import solve


def close(row):
    d=row['instance'];o=row['optimization'];ids=o['face_ids'];hint=list(map(F,o['face']['h']));K=list(map(F,d['K']));delta=list(map(F,d['delta']));n=len(K)
    A=[[F(r[i]) for i in ids] for r in d['A']];b=list(map(F,d['b']));circuits=nullspace(A);factors=[];branches=[]
    for move in circuits:
        Q=[[sum(weight*F(d['orbits'][i]['counts'][j])*F(d['orbits'][i]['counts'][k]) for weight,i in zip(move,ids)) for k in range(n)] for j in range(n)]
        fact=factor(Q)
        if fact is None:raise ValueError('irreducible quadratic circuit')
        u,v,a=fact;normu=sum(abs(x) for x in u);normv=sum(abs(x) for x in v)
        uv=sum(x*y for x,y in zip(u,hint));vv=sum(x*y for x,y in zip(v,hint))
        branch=0 if abs(uv)/(normu or 1)<=abs(vv)/(normv or 1) else 1
        factors.append(dict(move=move,u=u,v=v,scale=a,branch=branch));branches.append(u if branch==0 else v)
    C,_,_=rref([[F(x) for x in row] for row in d['gauges']]+branches,[F(0)]*(len(d['gauges'])+len(branches)))
    ref=list(map(F,o['face']['weights']));L=matrix(d,ref);p=len(C)
    M=[row+[C[j][i] for j in range(p)] for i,row in enumerate(L)]
    M.extend([row+[F(0)]*p for row in C])
    solution=solve(M,[k*x for k,x in zip(K,delta)]+[F(0)]*p);h=solution[:n]
    Sh=[sum(F(c)*x for c,x in zip(orb['counts'],h)) for orb in d['orbits']]
    faceA=A+[[F(d['orbits'][i]['counts'][j])*Sh[i] for i in ids] for j in range(n)]
    faceb=b+[d['T']*K[j]*h[j]-K[j]*delta[j] for j in range(n)]
    face_lp=LinearProgram(faceA,faceb);weights,_,_=face_lp.maximize([F(0)]*len(ids));w=[F(0)]*len(d['orbits'])
    for i,x in zip(ids,weights):w[i]=x
    interiorA=[row+[sum(row)] for row in faceA]
    interior_lp=LinearProgram(interiorA,faceb)
    interior_x,interior_t,_=interior_lp.maximize([F(0)]*len(ids)+[F(1)])
    interior_weights=[F(0)]*len(d['orbits'])
    for i,x in zip(ids,interior_x[:-1]):interior_weights[i]=x+interior_t
    E=sum(k*x*y for k,x,y in zip(K,delta,h))
    cost=[d['T']*sum(F(c)*x*x for c,x in zip(orb['counts'],h))-s*s for orb,s in zip(d['orbits'],Sh)]
    full_lp=LinearProgram(d['A'],b);_,maximum,_=full_lp.maximize(cost);basis=full_lp.last_basis
    dual=solve([[F(row[j]) for row in d['A']] for j in basis],[cost[j] for j in basis])
    if E!=maximum:raise ValueError(('not global',str(E),str(maximum)))
    assert all(sum(z*F(row[j]) for z,row in zip(dual,d['A']))>=cost[j] for j in range(len(cost)))
    assert sum(z*y for z,y in zip(dual,b))==E
    var_lp=LinearProgram(d['A'],b);var_cost=[-F(orb['sum'])**2 for orb in d['orbits']]
    _,var_max,_=var_lp.maximize(var_cost);var_basis=var_lp.last_basis
    var_dual=solve([[F(row[j]) for row in d['A']] for j in var_basis],[var_cost[j] for j in var_basis])
    assert -var_max==F(o['minimum_variance'])
    return dict(instance=d,face_ids=ids,minimum_variance=o['minimum_variance'],variance_dual=var_dual,interior_weights=interior_weights,interior_min_weight=interior_t,circuits=factors,linear_constraints=C,potential=h,weights=w,energy=E,global_dual=dual,reference_weights=ref)


def main(args):
    start=time.monotonic();rows=[json.loads(x) for x in args.input.read_text().splitlines()]
    eligible=[r for r in rows if 'optimization' in r];result=[];failed=[]
    for row in eligible[:args.limit]:
        d=row['instance']
        try:cert=close(row);result.append(cert);summary=dict(energy=cert['energy'],support=sum(bool(x) for x in cert['weights']),linear_rank=len(cert['linear_constraints']),circuits=len(cert['circuits']))
        except (ValueError,AssertionError,ArithmeticError) as exc:failed.append(dict(parameters=[d[k] for k in ('m','T','r','q')],error=repr(exc)));summary=dict(error=repr(exc))
        print(json.dumps(dict(parameters=[d[k] for k in ('m','T','r','q')],**summary,seconds=time.monotonic()-start),default=str),flush=True)
    doc=dict(schema='finite-causal-lab/linear-circuit-closure/v1',input_sha256=hashlib.sha256(args.input.read_bytes()).hexdigest(),certificates=result,failures=failed)
    args.output.write_text(json.dumps(doc,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(certificates=len(result),failures=len(failed),seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('--limit',type=int,default=1);args=p.parse_args()
    if args.output.exists():raise SystemExit('refusing to overwrite')
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main(args)
