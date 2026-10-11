"""Exact bounded pilot for the integer disjunction on card114 minus."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round65_separator.domain import build
from experiments.round66_line.domain import domain
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def branches():
    base=domain(114,-1,1,0,1)['inequalities']
    yield 'a0_ge2',build(sorted(set(base+[(F(0),F(1),F(0),F(-2),F(0))])))
    for k in range(1,5):
        added=[(0,1,0,-1,0),(0,-1,0,1,0),(-1,0,1,0,k),(1,0,-1,0,-k),
               (0,0,0,8,-3*k-1),(0,0,0,-2,2*k+1),(1,0,0,2,-4*k)]
        yield f'a0_eq1_k{k}',build(sorted(set(base+[tuple(map(F,r))for r in added])))

def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();assert not args.output.exists()
    source=json.loads((ROOT/'experiments/round69_construct/resultants.json').read_text())
    row=next(r for r in source['rows']if(r['index'],r['sign'])==(114,-1))
    Q=Poly({tuple(r['powers']):F(r['coefficient'])for r in row['quotient']})
    degree=max(sum(k[:4])for k in Q.terms);adegree=max(k[4]for k in Q.terms)
    P=Q.substitute([variable(i)if i!=4 else F(1,2)*(1+variable(4)) for i in range(6)])
    cases=[]
    for branch,dd in branches():
        case={'index':114,'sign':-1,'context':[1,0,1],'branch':branch,'domain':dd,'rows':[]}
        cases.append(case)
        for number,simplex in enumerate(dd['simplices']):
            vv=[dd['vertices'][i]for i in simplex];vv+=[vv[0]]*(5-len(vv))
            transformed,scale=affine_integer(P.terms,vv,degree)
            co,extra=bernstein(transformed,degree,(adegree,0))
            negative=[(k,v)for k,v in co.items()if v<0]
            zeros=[];bad=[]
            if not negative:zeros,bad=faces(co,vv,degree)
            item={'number':number,'simplex':simplex,'coefficient_slots':comb(degree+4,4)*(adegree+1),
                  'retained_coefficients':len(co),'positive_coefficients':sum(v>0 for v in co.values()),
                  'negative_coefficients':len(negative),'zero_faces':zeros,'bad_faces':bad,
                  'strict_physical_domain':not negative and not bad,
                  'minimum_coefficient':str(F(min(co.values()),scale*extra))}
            if negative:item['negative_example']={'powers':list(negative[0][0]),'value':str(F(negative[0][1],scale*extra))}
            case['rows'].append(item)
            args.output.write_text(json.dumps({'status':'BOUNDED_EXACT_INTEGER_RESULTANT_PILOT','cases':cases,
                'elapsed_seconds':time.monotonic()-started},indent=2,default=str)+'\n')
            print(branch,dd['dimension'],number,'neg',len(negative),'bad',len(bad),flush=True)
if __name__=='__main__':main()
