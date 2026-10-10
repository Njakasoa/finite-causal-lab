"""A rational linear decomposition of all circuit stationarity equations.
The face is feasible; its optimality is not assumed or certified.
"""
from fractions import Fraction as F
from pathlib import Path
import sys,json,signal,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.archive_io import load_json
from experiments.round22_minimal.factor_circuits import nullspace,factor
from experiments.round23_algebraic.verify_closures import rank
from experiments.round19.analyze_obstruction import solve

def quad(d,ids,z):
    n=len(d['K']);return [[sum(a*F(d['orbits'][j]['counts'][p])*F(d['orbits'][j]['counts'][t])for a,j in zip(z,ids))for t in range(n)]for p in range(n)]

def restrict(M,N):
    return [[sum(a*M[p][t]*b for p,a in enumerate(u)for t,b in enumerate(v))for v in N]for u in N]

def build_tree(C,matrices):
    N=nullspace(C);projected=[restrict(M,N)for M in matrices]
    node=dict(constraints=C,nullspace=N)
    if all(not any(any(x for x in row)for row in P)for P in projected):node['leaf']=True;return node
    for index,P in enumerate(projected):
        if not any(any(x for x in row)for row in P):continue
        factors=factor(P)
        if factors is None:continue
        u,v,scale=factors;liftu=solve(N,u);liftv=solve(N,v)
        node.update(circuit=index,u=u,v=v,scale=scale,lift_u=liftu,lift_v=liftv,children=[build_tree(C+[liftu],matrices),build_tree(C+[liftv],matrices)])
        return node
    raise ValueError('no rational split on current branch')

def main(output=None):
    start=time.monotonic();obs=load_json(ROOT/'experiments/round23_algebraic/support_obstructions.json');c=next(c for c in obs['candidates']if c['face_dimension']==2);D=load_json(ROOT/'experiments/round23_algebraic/support_closures.json');f=next(f for f in D['failures']if f['failure']['summary']['parameters']==c['parameters']);d=f['failure']['row']['instance'];ids=c['support_ids'];A=[[F(r[j])for j in ids]for r in d['A']];basis=list(c['basis']);basis=[list(map(F,z))for z in basis]
    for z in nullspace(A):
        if rank(basis+[z])>len(basis):basis.append(z)
    matrices=[quad(d,ids,z)for z in basis];tree=build_tree([list(map(F,r))for r in d['gauges']],matrices)
    doc=dict(schema='finite-causal-lab/recursive-rational-circuit-tree/v1',instance=d,support_ids=ids,reference_weights=c['reference_weights'],basis=basis,tree=tree,optimality='not_certified')
    p=Path(output)if output is not None else ROOT/'experiments/round23_algebraic/recursive_factor_tree.json';assert not p.exists();p.write_text(json.dumps(doc,default=str,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(parameters=c['parameters'],face_dimension=2,parallelogram_rank=1,recursive_linear_decomposition=True,seconds=time.monotonic()-start)))
if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main()
