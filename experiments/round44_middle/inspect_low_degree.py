"""Continuous low-degree inspection of D,G,J on the fixed four domains44."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json, signal, sys, time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus, scaled, times, variable
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from certificate_tools import strip_positive_size, zero_faces, polynomial_digest, digest


def endpoint(poly,value):
    out={}
    for key,coefficient in poly.items():
        k=key[:4]+(0,)
        out[k]=out.get(k,F(0))+coefficient*value**key[4]
    return {k:v for k,v in out.items() if v}


def chart(poly,vertices):
    n=max(sum(k[:4]) for k in poly);m=max(k[4] for k in poly)
    power,a=affine_integer(poly,vertices,n)
    bern,b=integer_to_bernstein(power,n,m)
    assert integer_from_bernstein(bern,n,m)==power
    negatives=[sum(v<0 for k,v in bern.items() if k[4]==j) for j in range(m+1)]
    zeros=[];lo=[];hi=[]
    if not any(negatives):
        zeros=zero_faces(bern,n,vertices)
        lo=zero_faces(bern,n,vertices,True)
        upper={k[:4]+(0,):v for k,v in bern.items() if k[4]==m}
        hi=zero_faces(upper,n,vertices)
    return {'parameter_degree':n,'lambda_degree':m,
            'basis_count':comb(n+4,4)*(m+1),'positive_scale':[a,b],
            'negative_counts_by_index':negatives,
            'positive_count':sum(v>0 for v in bern.values()),
            'negative_examples':[(list(k),str(v)) for k,v in sorted(bern.items()) if v<0][:4],
            'coefficient_digest':digest([(list(k),v) for k,v in sorted(bern.items())]),
            'interior_zero_faces':zeros,'lower_zero_faces':lo,'upper_zero_faces':hi,
            'strict_interior':not any(negatives) and all(f['excluded_by_strict_size_or_ratio'] for f in zeros),
            'strict_at_zero':not any(negatives) and all(f['excluded_by_strict_size_or_ratio'] for f in lo),
            'strict_at_one':not any(negatives) and all(f['excluded_by_strict_size_or_ratio'] for f in hi)}


def main():
    signal.alarm(520);start=time.monotonic()
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
             if d.get('event')=='p10' and d.get('ordering')=='A<B']
    records=[]
    for domain in domains:
        model=full_model(domain['s'],domain['triangle'],'A<B','p10')
        polynomials={'D':model['D'],
                     'G':plus(model['NU'],scaled(model['NX'],-1)),
                     'J':plus(model['NU'],scaled(times(variable(4),model['NX']),-1))}
        record={'s':domain['s'],'triangle':domain['triangle'],'ordering':'A<B','event':'p10',
                'domain_digest':digest(domain),'charts':len(domain['simplices']),'polynomials':{},
                'soft_weights':[[(list(k),str(v)) for k,v in sorted(poly.items())] for poly in model['soft_weights']]}
        for name,source in polynomials.items():
            poly,removed=strip_positive_size(source)
            charts=[]
            for i,ids in enumerate(domain['simplices']):
                vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
                charts.append({'simplex':i,'vertex_indices':ids,**chart(poly,vertices)})
            row={'terms':len(poly),'removed_positive_size_factors':removed,
                 'parameter_degree':max(sum(k[:4]) for k in poly),
                 'lambda_degree':max(k[4] for k in poly),
                 'polynomial_digest':polynomial_digest(poly),
                 'endpoint_digests':{str(t):polynomial_digest(endpoint(poly,t)) for t in (F(0),F(1))},
                 'nonnegative_charts':sum(not any(r['negative_counts_by_index']) for r in charts),
                 'strict_interior_charts':sum(r['strict_interior'] for r in charts),
                 'strict_lambda_zero_charts':sum(r['strict_at_zero'] for r in charts),
                 'strict_lambda_one_charts':sum(r['strict_at_one'] for r in charts),
                 'negative_counts_by_index':[sum(r['negative_counts_by_index'][j] for r in charts)
                                             for j in range(max(k[4] for k in poly)+1)],
                 'basis_count':sum(r['basis_count'] for r in charts),'charts':charts}
            record['polynomials'][name]=row
            print(json.dumps({'s':domain['s'],'triangle':domain['triangle'],'polynomial':name,
                              **{k:v for k,v in row.items() if k not in ('charts','endpoint_digests')}},sort_keys=True),flush=True)
        records.append(record)
    result={'scope':'exact low-degree continuous sign inspection; no high-degree critical certificate or stationary exclusion',
            'lambda_interval':['0','1'],'records':records,'elapsed_seconds':time.monotonic()-start}
    (HERE/'low_degree_inspection.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')


if __name__=='__main__':main()
