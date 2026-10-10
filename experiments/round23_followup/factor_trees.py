"""Bounded rational circuit splitting on two feasible, unproved-optimal faces."""
from fractions import Fraction as F
from pathlib import Path
import sys,json,signal,time,argparse,hashlib
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.archive_io import load_json,archive_bytes
from experiments.round23_algebraic.verify_closures import rank
from experiments.round22_minimal.factor_circuits import nullspace,factor


def quadratic(d,ids,z):
    n=len(d['K']);return [[sum(a*F(d['orbits'][j]['counts'][p])*F(d['orbits'][j]['counts'][t])for a,j in zip(z,ids))for t in range(n)]for p in range(n)]


def restrict(M,N):
    return [[sum(a*M[p][t]*b for p,a in enumerate(u)for t,b in enumerate(v))for v in N]for u in N]


def canonical_constraints(C):
    from experiments.round21_escape.search import rref
    return rref(C,[F(0)]*len(C))[0]


def build_tree(C,matrices,deadline,statistics):
    C=canonical_constraints(C);N=nullspace(C);projected=[restrict(M,N)for M in matrices];statistics['nodes']+=1
    node=dict(constraints=C,nullspace=N)
    active=[j for j,P in enumerate(projected)if any(any(x for x in row)for row in P)]
    if not active:node['status']='linear_leaf';statistics['linear_leaves']+=1;return node
    if time.monotonic()>deadline:
        node.update(status='budget_leaf',active_circuits=active);statistics['budget_leaves']+=1;return node
    for j in active:
        factors=factor(projected[j])
        if factors is None:continue
        u,v,scale=factors
        # A global lift is any rational solution N*lift=factor.
        from experiments.round19.analyze_obstruction import solve
        lu=solve(N,u);lv=solve(N,v)
        node.update(status='split',circuit=j,u=u,v=v,scale=scale,lift_u=lu,lift_v=lv,children=[build_tree(C+[lu],matrices,deadline,statistics),build_tree(C+[lv],matrices,deadline,statistics)])
        return node
    node.update(status='irreducible_leaf',restrictions=[dict(circuit=j,matrix=projected[j],rank=rank(projected[j]))for j in active]);statistics['irreducible_leaves']+=1
    return node


def generate():
    start=time.monotonic();op=ROOT/'experiments/round23_algebraic/support_obstructions.json';sp=ROOT/'experiments/round23_algebraic/support_closures.json';obs=load_json(op);archive=load_json(sp);cases=[]
    for candidate in obs['candidates']:
        if candidate['face_dimension']!=8:continue
        row=next(f['failure']['row']for f in archive['failures']if f['failure']['summary']['parameters']==candidate['parameters']);d=row['instance'];ids=candidate['support_ids'];A=[[F(r[j])for j in ids]for r in d['A']];basis=[list(map(F,z))for z in candidate['basis']]
        for z in nullspace(A):
            if rank(basis+[z])>len(basis):basis.append(z)
        matrices=[quadratic(d,ids,z)for z in basis];statistics=dict(nodes=0,linear_leaves=0,irreducible_leaves=0,budget_leaves=0);tree=build_tree([list(map(F,r))for r in d['gauges']],matrices,start+450,statistics)
        cases.append(dict(parameters=candidate['parameters'],instance=d,support_ids=ids,reference_weights=candidate['reference_weights'],basis=basis,parallelogram_rank=candidate['parallelogram_rank'],face_dimension=candidate['face_dimension'],statistics=statistics,tree=tree,optimality='not_certified',order='parallelogram_basis_then_free_coordinate_basis; first_splittable_nonzero_restriction'))
    return dict(schema='finite-causal-lab/round23-followup-factor-trees/v1',inputs=[dict(path=str(p.relative_to(ROOT)),json_sha256=hashlib.sha256(archive_bytes(p)).hexdigest())for p in (op,sp)],cases=cases)


def main(output):
    start=time.monotonic();doc=generate();assert not output.exists();output.write_text(json.dumps(doc,default=str,sort_keys=True,indent=2)+'\n')
    from experiments.round23_followup.verify import check
    result=check(doc)
    print(json.dumps(dict(verified=result,seconds=time.monotonic()-start),sort_keys=True,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);args=p.parse_args();signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('480 seconds')));signal.alarm(480);main(args.output)
