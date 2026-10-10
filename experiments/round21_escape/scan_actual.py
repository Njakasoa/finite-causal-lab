"""Optimize energy on the true face argmin_P V, including V_min>D_AC."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram,instance,run_case
from experiments.round19.analyze_obstruction import solve


def variance_face(doc):
    lp=LinearProgram(doc['A'],doc['b']);cost=[-o['sum']**2 for o in doc['orbits']]
    w,value,pivots=lp.maximize(cost);basis=lp.last_basis
    y=solve([[row[j] for row in doc['A']] for j in basis],[cost[j] for j in basis])
    slack=[sum(z*row[j] for z,row in zip(y,doc['A']))-cost[j] for j in range(len(cost))]
    assert min(slack)>=0
    assert sum(z*b for z,b in zip(y,doc['b']))==value
    ids=[j for j,s in enumerate(slack) if s==0]
    assert all(not weight or j in ids for j,weight in enumerate(w))
    return dict(ids=ids,variance=-value,dual=y,point=w,pivots=pivots)


def main(args):
    start=time.monotonic();cases=0;found=0
    rows=[json.loads(s) for s in (ROOT/'experiments/round19/expanded_scan.jsonl').read_text().splitlines()]
    with args.output.open('x') as out:
        for row in rows:
            if row.get('margins',{}).get('feasible') is not False:continue
            if row['r']>row['m']//2:continue
            groups=[(n,a,[(mul,F(v),high) for mul,v,high in cats]) for n,a,cats in row['profile_groups']]
            doc=instance(row['m'],row['T'],row['r'],row['q'],groups);vf=variance_face(doc)
            cases+=1;info=dict(instance=doc,variance_face=vf)
            try:
                opt=run_case(doc,args.iterations,vf['ids'],vf['variance']);info['optimization']=opt
                summary={k:opt[k] for k in ('separation','strict_gap','global_derivative')};summary['face_gap']=opt['face']['gap']
                if opt['separation']:found+=1
            except (ValueError,AssertionError,ArithmeticError) as exc:info['optimization_error']=repr(exc);summary=dict(error=repr(exc))
            info['elapsed_seconds']=time.monotonic()-start;out.write(json.dumps(info,default=str,sort_keys=True)+'\n');out.flush()
            print(json.dumps(dict(parameters=[doc[k] for k in ('m','T','r','q')],arithmetic_D=doc['D'],minimum_variance=vf['variance'],face_orbits=len(vf['ids']),**summary,elapsed=time.monotonic()-start),default=str),flush=True)
            if found and args.stop_at_first:break
    print(json.dumps(dict(cases=cases,found=found,seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--iterations',type=int,default=150);p.add_argument('--stop-at-first',action='store_true');args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590);main(args)
