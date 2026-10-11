"""Independent model39 and direct combinatorial verification of D/(p+q)."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from math import comb
from copy import deepcopy
import argparse, json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'experiments/round39_central'),str(ROOT/'experiments/round40'),str(ROOT/'experiments/round43')]
from symbolic_reduction import cleared, inverse_reduction
from polynomial_exact import divide_linear
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from check_extreme_gap import direct_bernstein
from check_gap_zero import faces

def digest(x): return sha256(json.dumps(x,default=str,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def check_row(row, expected):
    for key,value in expected.items():
        if row.get(key)!=value: raise ValueError('Mismatch: '+key)

def main():
    signal.alarm(530); start=time.monotonic()
    parser=argparse.ArgumentParser(); parser.add_argument('--sign',type=int,choices=[-1,1],required=True); parser.add_argument('--output',type=Path); args=parser.parse_args()
    source=json.loads((ROOT/'experiments/round44_middle/low_degree_inspection.json').read_text())
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B' and d['s']==args.sign]
    records=[]; mutations=[]; total=0
    for domain in domains:
        stored=next(r for r in source['records'] if r['s']==args.sign and r['triangle']==domain['triangle'])
        assert stored['domain_digest']==digest(domain)
        d=inverse_reduction(cleared('1000','A<B',domain['triangle'],6,args.sign))
        poly,remainder=divide_linear(d['D'],2,3)
        assert not remainder
        assert divide_linear(poly,2,3)[1]
        n=max(sum(k[:4]) for k in poly); m=max(k[4] for k in poly); assert (n,m)==(7,4)
        certificate=stored['polynomials']['D']
        assert certificate['removed_positive_size_factors']==1 and certificate['polynomial_digest']==digest([(list(k),str(v)) for k,v in sorted(poly.items())])
        assert len(certificate['charts'])==len(domain['simplices'])
        for i,ids in enumerate(domain['simplices']):
            vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
            power,a=affine_integer(poly,vertices,n)
            independent=direct_bernstein(power,n,m)
            coeff,b=integer_to_bernstein(power,n,m)
            assert independent=={k:F(v,b) for k,v in coeff.items()}
            assert integer_from_bernstein(coeff,n,m)==power and all(v>0 for v in independent.values())
            upper={k[:4]+(0,):v for k,v in independent.items() if k[4]==m}
            expected=dict(simplex=i,vertex_indices=ids,parameter_degree=n,lambda_degree=m,basis_count=comb(n+4,4)*(m+1),positive_scale=[a,b],negative_counts_by_index=[0]*(m+1),positive_count=len(independent),negative_examples=[],coefficient_digest=digest([(list(k),v) for k,v in sorted(coeff.items())]),interior_zero_faces=faces(independent,n,vertices),lower_zero_faces=faces(independent,n,vertices,True),upper_zero_faces=faces(upper,n,vertices),strict_interior=True,strict_at_zero=True,strict_at_one=True)
            check_row(certificate['charts'][i],expected)
            if i==0:
                for key,wrong in [('coefficient_digest','0'*64),('parameter_degree',6),('strict_at_one',False),('upper_zero_faces',[] if expected['upper_zero_faces'] else [{'vertices':[0]}]),('positive_scale',[a+1,b]),('vertex_indices',list(reversed(ids)))]:
                    mutated=deepcopy(certificate['charts'][i]); mutated[key]=wrong
                    try: check_row(mutated,expected)
                    except ValueError: mutations.append(domain['triangle']+': '+key)
                    else: raise AssertionError('mutation accepted')
            total+=expected['basis_count']; records.append(dict(triangle=domain['triangle'],simplex=i,positive_coefficients=len(independent)))
        print(json.dumps(dict(triangle=domain['triangle'],charts=len(domain['simplices']),elapsed_seconds=time.monotonic()-start)),flush=True)
    result=dict(status='PASS',s=args.sign,scope='D/(p+q)>0 on all four-dimensional necessary simplexes for this sign, lambda in[0,1] including both endpoints; independent model39 and direct coefficient formula.',charts=records,coefficients=total,mutations_rejected=mutations,source_sha256=sha256((ROOT/'experiments/round44_middle/low_degree_inspection.json').read_bytes()).hexdigest(),elapsed_seconds=time.monotonic()-start)
    (args.output or Path(__file__).with_name('determinant_verification_'+str(args.sign)+'.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',coefficients=total,elapsed_seconds=result['elapsed_seconds'])),flush=True)

if __name__=='__main__': main()
