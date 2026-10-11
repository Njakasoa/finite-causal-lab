"""Exact bounded Bernstein pilot for the general factored resultant quotient."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
from math import comb
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--max-cells',type=int,default=1)
    ap.add_argument('--a-segments',type=int,default=1);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();assert not args.output.exists();assert args.a_segments>=1
    source=ROOT/'experiments/round69_construct/resultants.json'
    data=json.loads(source.read_text());cases=[]
    for index,sign in((114,-1),(114,1),(115,1)):
        row=next(r for r in data['rows']if(r['index'],r['sign'])==(index,sign))
        Q=Poly({tuple(r['powers']):F(r['coefficient'])for r in row['quotient']})
        assert all(k[5]==0 for k in Q.terms)
        degree=max(sum(k[:4])for k in Q.terms);adegree=max(k[4]for k in Q.terms)
        dd=domain(index,sign,1,0,1);rows=[]
        case={'index':index,'sign':sign,'context':[1,0,1],'domain':dd,
              'profile_degree':degree,'a_degree':adegree,'total_cells':len(dd['simplices']),'rows':rows}
        cases.append(case)
        for number,simplex in enumerate(dd['simplices'][:args.max_cells]):
            vv=[dd['vertices'][i]for i in simplex];vv+=[vv[0]]*(5-len(vv))
            for segment in range(args.a_segments):
                lo=F(1,2)+F(segment,2*args.a_segments);hi=lo+F(1,2*args.a_segments)
                P=Q.substitute([variable(i)if i!=4 else lo+(hi-lo)*variable(4)for i in range(6)])
                transformed,scale=affine_integer(P.terms,vv,degree)
                co,extra=bernstein(transformed,degree,(adegree,0))
                negative=[(k,v)for k,v in co.items()if v<0]
                zeros=[];bad=[]
                if not negative:zeros,bad=faces(co,vv,degree)
                item={'number':number,'simplex':simplex,'a_segment':segment,'a_interval':[str(lo),str(hi)],
                      'coefficient_slots':comb(degree+4,4)*(adegree+1),'retained_coefficients':len(co),'negative_coefficients':len(negative),
                      'positive_coefficients':sum(v>0 for v in co.values()),
                      'minimum_coefficient':str(F(min(co.values()),scale*extra)),
                      'zero_faces':zeros,'bad_faces':bad,
                      'strict_on_half_open_local_a':not negative and not bad,
                      'strict_physical_domain':not negative and not bad and args.a_segments==1}
                if negative:item['negative_example']={'powers':list(negative[0][0]),'value':str(F(negative[0][1],scale*extra))}
                rows.append(item)
                args.output.write_text(json.dumps({'status':'BOUNDED_EXACT_RESULTANT_BERNSTEIN_PILOT',
                    'a_segments':args.a_segments,'cases':cases,'source_sha256':sha256(source.read_bytes()).hexdigest(),
                    'elapsed_seconds':time.monotonic()-started},indent=2,default=str)+'\n')
                print(index,sign,number,segment,'neg',len(negative),'bad',len(bad),'strict',item['strict_physical_domain'],flush=True)
if __name__=='__main__':main()
