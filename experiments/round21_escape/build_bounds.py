"""Extract exact primal/dual bounds from the exploratory archives."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram,energy
from experiments.round19.analyze_obstruction import solve

class TraceLP(LinearProgram):
    @classmethod
    def _run(cls,tab,basis,cost,numeric):
        result=super()._run(tab,basis,cost,numeric);cls.last_basis=result[1][:];return result


def parse_doc(doc):
    d=dict(doc)
    for k in ('D','N'):d[k]=F(d[k])
    for k in ('delta','b','uniform'):d[k]=list(map(F,d[k]))
    for k in ('A','gauges'):d[k]=[list(map(F,row)) for row in d[k]]
    d['groups']=[(n,a,[(mul,F(v),high) for mul,v,high in cats]) for n,a,cats in d['groups']]
    d['orbits']=[dict(o,sum=F(o['sum'])) for o in d['orbits']]
    return d


def dual_for(doc,ids,cost):
    A=[[row[i] for i in ids] for row in doc['A']];b=doc['b'];lp=TraceLP(A,b)
    x,value,pivots=lp.maximize([cost[i] for i in ids]);basis=TraceLP.last_basis
    y=solve([[row[j] for row in A] for j in basis],[cost[ids[j]] for j in basis])
    assert all(sum(a*z for a,z in zip(col,y))>=cost[ids[j]] for j,col in enumerate(zip(*A)))
    assert sum(z*v for z,v in zip(y,b))==value
    return dict(dual=y,linear_max=value,pivots=pivots)


def main(args):
    start=time.monotonic();records=[]
    for path in args.inputs:
        for line in path.read_text().splitlines():
            row=json.loads(line);opt=row.get('optimization',row)
            if 'face' not in opt:continue
            if args.exact_only and F(opt['face']['gap']):continue
            doc=parse_doc(opt['instance']);weights=list(map(F,opt['face']['weights']))
            value,h,cost=energy(doc,weights,True);ids=[i for i,o in enumerate(doc['orbits']) if o['face']]
            fd=dual_for(doc,ids,cost);gd=dual_for(doc,list(range(len(doc['orbits']))),cost)
            bound=2*value-gd['linear_max'];face_bound=2*value-fd['linear_max']
            record=dict(parameters=[doc[k] for k in ('m','T','r','q')],source=str(path.resolve().relative_to(ROOT)),groups=doc['groups'],
                        face_weights=weights,h=h,energy_upper=value,energy_global_lower=bound,energy_face_lower=face_bound,
                        global_dual=gd['dual'],face_dual=fd['dual'],exact_optimum=bound==value,
                        D=doc['D'],N=doc['N'],orbits=doc['orbits'])
            records.append(record)
            if len(records)>=args.limit:break
        if len(records)>=args.limit:break
    data=dict(kind='exact_energy_bounds_for_minimal_profiles',records=records)
    args.output.write_text(json.dumps(data,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(records=len(records),exact=sum(r['exact_optimum'] for r in records),seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('inputs',type=Path,nargs='+');p.add_argument('--exact-only',action='store_true');p.add_argument('--limit',type=int,default=20);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590)
    main(args)
