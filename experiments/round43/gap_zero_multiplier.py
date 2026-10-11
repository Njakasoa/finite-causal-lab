"""Low-degree exact multiplier attempt on G=0; no coefficient search is a theorem."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,lcm
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,diff,divide_linear
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from certificate_tools import interval_lambda,zero_faces,digest

def attempt(vertices,L,G):
    polynomials=[interval_lambda(p,F(1,2),F(1)) for p in (L,G)]
    n=max(sum(k[:4]) for p in polynomials for k in p);m=max(k[4] for p in polynomials for k in p)
    cs=lcm(*(v.denominator for p in polynomials for v in p.values()));coeff=[];scales=[]
    for p in polynomials:
        power,a=affine_integer(p,vertices,n,cs);b,bs=integer_to_bernstein(power,n,m)
        assert integer_from_bernstein(b,n,m)==power
        coeff.append(b);scales.append((a,bs))
    assert scales[0]==scales[1]
    lower=upper=None;impossible=[];lo_key=hi_key=None
    for k in sorted(set(coeff[0])|set(coeff[1])):
        a=coeff[0].get(k,0);b=coeff[1].get(k,0)
        if b>0:
            bound=F(-a,b)
            if lower is None or bound>lower:lower=bound;lo_key=k
        elif b<0:
            bound=F(-a,b)
            if upper is None or bound<upper:upper=bound;hi_key=k
        elif a<0:impossible.append(k)
    result=dict(degree=[n,m],basis_count=comb(n+4,4)*(m+1),lower=lower,upper=upper,lower_key=lo_key,upper_key=hi_key,zero_gap_negative_coefficients=impossible)
    if impossible or lower is not None and upper is not None and lower>upper:
        result['status']='NO_CONSTANT_MULTIPLIER_IN_THIS_BASIS';return result
    if (lower is None or lower<=0) and (upper is None or upper>=0):kappa=F(0)
    elif lower is not None and upper is not None:kappa=(lower+upper)/2
    elif lower is not None:kappa=lower+1
    else:kappa=upper-1
    cert={k:F(coeff[0].get(k,0))+kappa*coeff[1].get(k,0) for k in set(coeff[0])|set(coeff[1])};cert={k:v for k,v in cert.items() if v};assert all(v>0 for v in cert.values())
    faces=zero_faces(cert,n,vertices);endpoint=zero_faces(cert,n,vertices,True)
    result.update(status='NONNEGATIVE_CERTIFICATE',kappa=kappa,interior_zero_faces=faces,lower_endpoint_zero_faces=endpoint,strict_candidate=all(f['excluded_by_strict_size_or_ratio'] for f in faces+endpoint),coefficient_digest=digest([(list(k),str(v)) for k,v in sorted(cert.items())]))
    return result

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--event',choices=('zero','p00'),required=True);args=p.parse_args()
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains'];rows=[]
    for dom in domains:
        if dom['event']!=args.event:continue
        d=full_model(dom['s'],'low','A<B',args.event);K=d['K'];ds=plus(*d['d']);S=plus(K[0][0],scaled(K[0][1],2),K[1][1]);G=plus(d['NU'],scaled(d['NX'],-1));L=plus(scaled(times(diff(ds),S),2),scaled(times(ds,diff(S)),-1))
        removed=0
        while True:
            l,r1=divide_linear(L,2,3);g,r2=divide_linear(G,2,3)
            if r1 or r2:break
            L,G=l,g;removed+=1
        for i,ids in enumerate(dom['simplices']):
            vertices=[tuple(map(F,dom['vertices'][j])) for j in ids];row=attempt(vertices,L,G);row.update(event=args.event,s=dom['s'],simplex=i,common_positive_factors_removed=removed);rows.append(row);print(args.event,dom['s'],i,row['status'],row.get('strict_candidate'),flush=True)
    result=dict(scope='Sufficient conditional L>0 on G=0; each constant multiplier is free in sign, failed basis test gives no physical counterexample',lambda_interval=['1/2','1'],records=rows,elapsed_seconds=time.monotonic()-start)
    Path(__file__).with_name('gap_zero_multiplier_'+args.event+'.json').write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()
