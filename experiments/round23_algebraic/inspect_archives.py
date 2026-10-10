"""Inspect existing faces for irreducible circuit quadratics. No new parameter grid."""
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round22_minimal.close_circuits import close
from experiments.round22_minimal.factor_circuits import nullspace,factor
from experiments.round21_escape.search import rref
FILES=['actual_faces','higher_new','ternary_new','higher_scan','commensurate_scan']


def collect():
    unique={}
    for name in FILES:
        p=ROOT/'experiments/round21_escape'/f'{name}.jsonl'
        for index,line in enumerate(p.read_text().splitlines()):
            raw=json.loads(line);opt=raw.get('optimization')
            if opt is None and 'face' in raw:opt=raw
            if not opt or 'face' not in opt:continue
            d=opt['instance'];opt.setdefault('face_ids',[i for i,o in enumerate(d['orbits']) if o['face']]);opt.setdefault('minimum_variance',d['D']);key=tuple(d[k] for k in ('m','T','r','q'))+(str(d['groups']),)
            row=dict(instance=d,optimization=opt,origin=dict(path=str(p.relative_to(ROOT)),line=index+1))
            if key not in unique or F(opt['face']['gap'])<F(unique[key]['optimization']['face']['gap']):unique[key]=row
    return list(unique.values())


def main(args):
    start=time.monotonic();rows=collect();prepared=[]
    for row in rows:
        d=row['instance'];ids=row['optimization']['face_ids'];A=[[F(r[j]) for j in ids] for r in d['A']];dim=len(ids)-len(rref(A,list(map(F,d['b'])))[1]);row['dimension']=dim
        prepared.append(row)
    prepared.sort(key=lambda r:(r['dimension'],len(r['instance']['K']),len(r['optimization']['face_ids'])))
    print(json.dumps(dict(existing_optimized_profiles=len(rows),seconds=time.monotonic()-start)),flush=True)
    successes=[];failures=[];records=[]
    for row in prepared:
        if row['dimension']>args.max_dimension:continue
        if len(records)>=args.limit or time.monotonic()-start>560:break
        d=row['instance'];ids=row['optimization']['face_ids'];n=len(d['K']);A=[[F(r[j]) for j in ids] for r in d['A']];circuits=nullspace(A);facts=[]
        for z in circuits:
            Q=[[sum(x*F(d['orbits'][i]['counts'][j])*F(d['orbits'][i]['counts'][k]) for x,i in zip(z,ids)) for k in range(n)] for j in range(n)]
            factors=factor(Q)
            facts.append(dict(move=z,quadratic=Q,rank=len(rref(Q,[F(0)]*n)[1]),factors=factors))
        info=dict(parameters=[d[k] for k in ('m','T','r','q')],categories=n,face_dimension=row['dimension'],orbits=len(d['orbits']),face_orbits=len(ids),irreducible=sum(f['factors'] is None for f in facts),origin=row['origin'])
        try:
            cert=close(row);successes.append(cert);info.update(status='closed_rational',energy=cert['energy'])
        except (ValueError,AssertionError,ArithmeticError) as exc:
            info.update(status='closure_failed',error=repr(exc));failures.append(dict(row=row,circuits=facts,summary=info))
        records.append(info);print(json.dumps(dict(**info,seconds=time.monotonic()-start),default=str),flush=True)
    result=dict(schema='finite-causal-lab/algebraic-face-inspection/v1',records=records,successes=successes,failures=failures,inputs=[dict(path='experiments/round21_escape/'+name+'.jsonl',sha256=hashlib.sha256((ROOT/'experiments/round21_escape'/f'{name}.jsonl').read_bytes()).hexdigest()) for name in FILES])
    args.output.write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(processed=len(records),rational=len(successes),failures=len(failures),seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('--max-dimension',type=int,default=8);p.add_argument('--limit',type=int,default=200);args=p.parse_args()
    if args.output.exists():raise SystemExit('refusing to overwrite')
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590 seconds')));signal.alarm(590);main(args)
