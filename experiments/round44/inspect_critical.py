"""Motivated critical-polynomial sign inspection, one domain per command."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import argparse, json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import strip_positive_size, digest, zero_faces, interval_lambda
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein

def main():
    signal.alarm(530); start=time.monotonic()
    parser=argparse.ArgumentParser(); parser.add_argument('--sign',type=int,choices=[-1,1],required=True); parser.add_argument('--triangle',choices=['low','high'],required=True); parser.add_argument('--half', type=int, choices=[0,1]); args=parser.parse_args()
    domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
    domain=next(d for d in domains if d['s']==args.sign and d['triangle']==args.triangle and d['ordering']=='A<B' and d['event']=='p10')
    model=full_model(args.sign,args.triangle,'A<B','p10'); poly,removed=strip_positive_size(model['critical'])
    poly = interval_lambda(poly, F(args.half,2), F(args.half+1,2)) if args.half is not None else poly
    n=max(sum(k[:4]) for k in poly); m=max(k[4] for k in poly); rows=[]
    output=Path(__file__).with_name('critical_'+str(args.sign)+'_'+args.triangle+('_half'+str(args.half) if args.half is not None else '')+'.json')
    for i,ids in enumerate(domain['simplices']):
        vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
        power,a=affine_integer(poly,vertices,n); coeff,b=integer_to_bernstein(power,n,m)
        assert integer_from_bernstein(coeff,n,m)==power
        negatives=[sum(v<0 for k,v in coeff.items() if k[4]==j) for j in range(m+1)]
        faces=[]
        if not any(negatives): faces=zero_faces(coeff,n,vertices)
        row=dict(simplex=i,vertex_indices=ids,basis_count=comb(n+4,4)*(m+1),negative_by_index=negatives,positive_count=sum(v>0 for v in coeff.values()),zero_faces=faces,coefficient_digest=digest([(list(k),v) for k,v in sorted(coeff.items())]))
        rows.append(row)
        result=dict(scope='Exploratory exact Bernstein signs; not independently verified theorem',s=args.sign,triangle=args.triangle,degree=[n,m],lambda_interval=[str(F(args.half,2)),str(F(args.half+1,2))] if args.half is not None else ['0','1'],removed_positive_size_factors=removed,charts=rows,elapsed_seconds=time.monotonic()-start)
        output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
        print(json.dumps(dict(simplex=i,negative_by_index=negatives,elapsed_seconds=time.monotonic()-start)),flush=True)

if __name__=='__main__': main()
