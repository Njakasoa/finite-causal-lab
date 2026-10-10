"""Keep deficient-rank coordinate faces as candidates, never as optimal supports."""
from fractions import Fraction as F
from pathlib import Path
import sys,json,signal,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.archive_io import load_json
from experiments.round23_algebraic.close_supports import interior_reference
from experiments.round23_algebraic.analyze_failures import parallelogram_basis
from experiments.round22_minimal.factor_circuits import nullspace,factor
from experiments.round23_algebraic.verify_closures import rank

def main():
    start=time.monotonic();doc=load_json(ROOT/'experiments/round23_algebraic/support_closures.json');out=[]
    for f in doc['failures']:
        d=f['failure']['row']['instance']
        if [d[k] for k in ('m','T','r','q')] not in ([8,5,3,5],[8,5,3,44]):continue
        for attempt in f['attempts']:
            if 'irreducible support circuit' not in attempt['error']:continue
            ids,ref=interior_reference(d,attempt['ids']);A=[[F(r[j])for j in ids]for r in d['A']];basis=parallelogram_basis(d,ids)[0];irreducible=[];n=len(d['K'])
            for z in nullspace(A):
                Q=[[sum(x*F(d['orbits'][j]['counts'][p])*F(d['orbits'][j]['counts'][t])for x,j in zip(z,ids))for t in range(n)]for p in range(n)]
                if factor(Q) is None:irreducible.append(dict(move=z,quadratic=Q,rank=rank(Q)))
            out.append(dict(parameters=[d[k]for k in ('m','T','r','q')],support_ids=ids,face_dimension=len(ids)-rank(A),parallelogram_rank=len(basis),basis=basis,reference_weights=ref,irreducible_circuits=irreducible,optimality='not_certified',archived_primal_value=f['failure']['row']['optimization']['face']['value'],archived_gap=f['failure']['row']['optimization']['face']['gap']))
    p=ROOT/'experiments/round23_algebraic/support_obstructions.json';assert not p.exists();p.write_text(json.dumps(dict(schema='finite-causal-lab/nonoptimal-support-obstruction/v1',candidates=out),default=str,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(candidates=len(out),summary=[{k:v for k,v in c.items()if k in ('parameters','face_dimension','parallelogram_rank','optimality')}for c in out],seconds=time.monotonic()-start)))
if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main()
