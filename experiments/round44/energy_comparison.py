"""One motivated endpoint energy comparison, s+ low only, exact signs."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled
from certificate_tools import strip_positive_size,digest
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def endpoint(poly):
    out={}
    for k,v in poly.items(): out[k[:4]+(0,)]=out.get(k[:4]+(0,),F(0))+v
    return {k:v for k,v in out.items() if v}

def divide_one_minus_lambda(poly):
    degree=max(k[4] for k in poly); out={}
    for key in {k[:4] for k in poly}:
        prev=F(0)
        for j in range(degree):
            prev+=poly.get(key+(j,),0)
            if prev:out[key+(j,)]=prev
        assert poly.get(key+(degree,),0)+prev==0
    return out

def main():
    signal.alarm(530);start=time.monotonic()
    domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B' and d['s']==1 and d['triangle']=='low')
    model=full_model(1,'low','A<B','p10');N,D=model['N'],model['D']
    raw=plus(times(endpoint(N),D),scaled(times(endpoint(D),N),-1))
    poly,removed=strip_positive_size(divide_one_minus_lambda(raw))
    n=max(sum(k[:4]) for k in poly);m=max(k[4] for k in poly);records=[]
    for i,ids in enumerate(domain['simplices']):
        vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
        power,a=affine_integer(poly,vertices,n);coeff,b=integer_to_bernstein(power,n,m);assert integer_from_bernstein(coeff,n,m)==power
        negatives=[sum(v<0 for k,v in coeff.items() if k[4]==j) for j in range(m+1)]
        row=dict(simplex=i,vertex_indices=ids,basis_count=comb(n+4,4)*(m+1),negative_by_index=negatives,negative_examples=[(list(k),str(v)) for k,v in sorted(coeff.items()) if v<0][:8],coefficient_digest=digest([(list(k),v) for k,v in sorted(coeff.items())]))
        records.append(row);print(json.dumps(dict(simplex=i,negative_by_index=negatives)),flush=True)
    result=dict(scope='Exploratory exact representation of [N(1)D(lambda)-D(1)N(lambda)]/(1-lambda); conditional global-energy filter only, not a theorem or general exclusion.',degree=[n,m],removed_positive_size_factors=removed,records=records,elapsed_seconds=time.monotonic()-start)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
