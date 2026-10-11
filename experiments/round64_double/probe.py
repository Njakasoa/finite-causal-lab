"""Exact diagnostic: sign coefficients alone are not a coverage proof."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,time
from .model import CASES,moments
from .domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round62_pure_cube.universal_polynomial import variable
HERE=Path(__file__).resolve().parent


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--index',type=int,choices=tuple(CASES));parser.add_argument('--half',action='store_true');parser.add_argument('--lower');args=parser.parse_args();cases=[]
    assert not(args.half and args.lower)
    lower=F(args.lower) if args.lower else (F(1,2) if args.half else F(0))
    for index in ([args.index] if args.index else CASES):
        for sign in (-1,1):
            data=domain(index,sign);m=moments(index,sign);G=m['G']
            if lower:G=G.substitute([variable(i) if i!=4 else lower+(1-lower)*variable(4) for i in range(6)])
            poly=G.terms;degree=max(sum(k[:4]) for k in poly);rows=[]
            if data['dimension']==4:
                for simplex in data['simplices']:
                    vv=[data['vertices'][i] for i in simplex];trans,scale=affine_integer(poly,vv,degree);coeff,extra=bernstein(trans,degree,(4,0))
                    rows.append({'simplex':simplex,'positive':sum(v>0 for v in coeff.values()),'negative':sum(v<0 for v in coeff.values())})
            case={'index':index,'sign':sign,'domain':data,'G_terms':len(poly),'profile_degree':degree,'contrast_degree':4,'rows':rows}
            cases.append(case);print(json.dumps({'index':index,'sign':sign,'vertices':len(data['vertices']),'dimension':data['dimension'],'simplices':len(data['simplices']),'positive_cells':sum(r['negative']==0 for r in rows),'negative_cells':sum(r['positive']==0 for r in rows)}),flush=True)
    out={'status':'EXACT_DIAGNOSTIC_ONLY','half_bound':args.half,'lower_bound':str(lower),'cases':cases,'elapsed_seconds':time.monotonic()-start}
    (HERE/('diagnostic'+(str(args.index) if args.index else '')+('_half' if args.half else '')+('_lower_'+args.lower.replace('/','_') if args.lower else '')+'.json')).write_text(json.dumps(out,indent=2,default=str)+'\n')
if __name__=='__main__':main()
