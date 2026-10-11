"""Exact local mass separators on half-open contrast intervals; discovery."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round64_double.domain import domain,inequalities
from .domain import build
from experiments.round64_double.model import moments
from experiments.round64_double.hard_mass import numerator
from experiments.round64_double.strict_probe import faces
from experiments.round63_gradient.probe import separator
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent

def main():
    signal.alarm(540); start=time.monotonic(); ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=3);ap.add_argument("--branch",choices=("all","one","many","one_k1","one_kmany"),default="all");ap.add_argument("--min-l",type=int,default=0);ap.add_argument("--weight",choices=("none","pq","qp"),default="none");args=ap.parse_args()
    data=domain(196,-1)
    if args.branch!='all':
        rows=inequalities(196,-1)+([tuple(map(F,(0,1,0,-2,0)))] if args.branch=='many' else [tuple(map(F,(0,1,0,-1,0))),tuple(map(F,(0,-1,0,1,0)))])
        if args.branch=='one_k1': rows.extend([tuple(map(F,(1,0,-1,0,-1))),tuple(map(F,(-1,0,1,0,1)))])
        if args.branch=='one_kmany': rows.append(tuple(map(F,(1,0,-1,0,-2))))
        if args.min_l: rows.append(tuple(map(F,(1,0,0,-args.min_l,0))))
        data=build(rows)
    raw=(moments(196,-1)['G'],numerator())
    if args.weight!='none':
        i,j=(2,3) if args.weight=='pq' else (3,2)
        raw=(raw[0]*variable(i),raw[1]*variable(j))
    degree=max(sum(k[:4]) for poly in raw for k in poly.terms)
    cache={};leaves=[];unresolved=[];attempts=0
    def test(vv,lo,hi):
        nonlocal attempts
        attempts+=1
        if (lo,hi) not in cache:
            transform=[variable(i) if i!=4 else lo+(hi-lo)*variable(4) for i in range(6)]
            cache[lo,hi]=[p.substitute(transform).terms for p in raw]
        values=[]
        for poly in cache[lo,hi]:
            trans,scale=affine_integer(poly,vv,degree);co,extra=bernstein(trans,degree,(4,0));values.append({k:F(v,scale*extra) for k,v in co.items()})
        result=separator(*values);upper=min(result['upper'],F(0)) if result['upper'] is not None else F(0);lower=result['lower']
        if result['feasible'] and (lower is None or lower<=upper):
            c=(lower+upper)/2 if lower is not None else upper-1
            co={k:values[0].get(k,F(0))+c*values[1].get(k,F(0)) for k in values[0].keys()|values[1].keys()}
            assert all(v>=0 for v in co.values());zeros,bad=faces(co,vv,degree)
            return {'feasible':not bad,'c':c,'positive':sum(v>0 for v in co.values()),'zero_faces':zeros,'bad_faces':bad}
        return {'feasible':False,'lower':lower,'upper':upper,'zero_failures':result.get('zero_failures',0)}
    def visit(parent,vv,lo,hi,depth):
        result=test(vv,lo,hi);row={'parent':parent,'interval':[lo,hi],'depth':depth,**result}
        if result['feasible']:leaves.append(row);return
        if depth==args.depth:unresolved.append(row);return
        mid=(lo+hi)/2;visit(parent,vv,lo,mid,depth+1);visit(parent,vv,mid,hi,depth+1)
    for parent in data['simplices']:
        vv=[data['vertices'][i] for i in parent]
        vv+= [vv[0]]*(5-len(vv))
        visit(parent,vv,F(1,2),F(1),0)
        print(parent,'leaves',len(leaves),'unresolved',len(unresolved),flush=True)
    out={'status':'EXACT_LOCAL_DIAGNOSTIC_NOT_INDEPENDENTLY_REVIEWED','branch':args.branch,'weight':args.weight,'degree':degree,'min_l':args.min_l,'domain':data,'depth':args.depth,'half_open_intervals':True,'attempts':attempts,'leaves':leaves,'unresolved':unresolved,'elapsed_seconds':time.monotonic()-start}
    (HERE/f'{args.branch}_l{args.min_l}_{args.weight}_depth{args.depth}.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ('leaves','unresolved','domain')}),flush=True)
if __name__=='__main__':main()
