"""Exact diagnostic: degree elevation and finer integer branches of114-minus."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from math import comb
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round65_separator.domain import build
from experiments.round66_line.domain import domain
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def branches(mode):
    base=domain(114,-1,1,0,1)['inequalities']
    if mode=='elevate':
        yield 'a0_ge2',build(sorted(set(base+[(F(0),F(1),F(0),F(-2),F(0))])))
    else:
        yield 'a0_ge3',build(sorted(set(base+[(F(0),F(1),F(0),F(-3),F(0))])))
        for k in range(1,9):
            added=[(0,1,0,-2,0),(0,-1,0,2,0),(-1,0,1,0,k),(1,0,-1,0,-k)]
            yield f'a0_eq2_k{k}',build(sorted(set(base+[tuple(map(F,r))for r in added])))

def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--mode',choices=('elevate','partition'),required=True)
    ap.add_argument('--output',type=Path,required=True);args=ap.parse_args();assert not args.output.exists()
    source=ROOT/'experiments/round69_construct/resultants.json'
    row=next(r for r in json.loads(source.read_text())['rows']if(r['index'],r['sign'])==(114,-1))
    Q=Poly({tuple(r['powers']):F(r['coefficient'])for r in row['quotient']})
    degree=max(sum(k[:4])for k in Q.terms);P=Q.substitute([variable(i)if i!=4 else (1+variable(4))*F(1,2)for i in range(6)])
    out={'status':'EXACT_BERNSTEIN_DIAGNOSTIC_ONLY','mode':args.mode,'cases':[], 'source_sha256':sha256(source.read_bytes()).hexdigest()}
    for label,dd in branches(args.mode):
        case={'branch':label,'domain':dd,'rows':[]};out['cases'].append(case)
        for number,simplex in enumerate(dd['simplices']):
            if args.mode=='elevate'and number!=0:continue
            vv=[dd['vertices'][i]for i in simplex];vv+=[vv[0]]*(5-len(vv))
            affine,scale=affine_integer(P.terms,vv,degree)
            for target in (range(10,16)if args.mode=='elevate'else (10,)):
                co,extra=bernstein(affine,target,(4,0));neg=[(k,v)for k,v in co.items()if v<0]
                zeros,bad=([],[])if neg else faces(co,vv,target)
                item={'number':number,'simplex':simplex,'profile_degree':target,'coefficient_slots':comb(target+4,4)*5,'positive':sum(v>0 for v in co.values()),'negative':len(neg),'zero_faces':zeros,'bad_faces':bad,'strict_physical_domain':not neg and not bad,'negative_examples':[[list(k),str(F(v,scale*extra))]for k,v in neg[:5]]}
                case['rows'].append(item);out['elapsed_seconds']=time.monotonic()-started
                args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
                print(label,number,target,'negative',len(neg),'bad',len(bad),flush=True)
                if args.mode=='elevate'and not neg:break
    out['completed']=True;args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
if __name__=='__main__':main()
