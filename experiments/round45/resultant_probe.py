"""Eliminate lambda between eta>=0 and theta<=2alphaS, with sign checks."""
from pathlib import Path
from fractions import Fraction as F
import json, signal, sys, time
from math import comb
from eta_window_probe import windows,full_model,ROOT
from polynomial_exact import plus,times,scaled,variable
from certificate_tools import strip_positive_size,interval_lambda,digest,zero_faces,polynomial_digest
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def polynomials(model,s):
    _,w=windows(model);b=model['b'];theta=w['theta'];eta=w['eta'];psi=w['psi'];beta=w['beta']
    alphaS=plus(variable(0),scaled(variable(2),-s));bound=scaled(alphaS,2)
    A=[plus(times(model['hardfactor'],bound,beta),scaled(theta[0],-1)),scaled(theta[1],-1)]
    resultant=plus(times(A[0],eta[1]),scaled(times(A[1],eta[0]),-1))
    yz=plus(times(psi[1][0],psi[2][1]),scaled(times(psi[1][1],psi[2][0]),-1))
    S=plus(times(model['hardfactor'],bound,eta[1]),scaled(times(b[4],yz),-1),times(theta[0],psi[4][1]),scaled(times(theta[1],psi[4][0]),-1))
    assert resultant==times(beta,S)
    return dict(minus_eta_at_zero=scaled(eta[0],-1),theta_slope=theta[1],minus_resultant_over_beta=scaled(S,-1))

def main():
    signal.alarm(530);start=time.monotonic()
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B'];records=[]
    for d in domains:
        results={}
        for name,raw in polynomials(full_model(d['s'],d['triangle'],'A<B','p10'),d['s']).items():
            minima=tuple(min(k[i] for k in raw) if i<4 else 0 for i in range(5))
            poly={tuple(k[i]-minima[i] for i in range(5)):v for k,v in raw.items()}
            poly,removed=strip_positive_size(poly);poly=interval_lambda(poly,F(1,3),F(1));n=max(sum(k[:4]) for k in poly);m=max(k[4] for k in poly);charts=[]
            for i,ids in enumerate(d['simplices']):
                vs=[tuple(map(F,d['vertices'][j])) for j in ids];power,a=affine_integer(poly,vs,n);coef,b=integer_to_bernstein(power,n,m);assert integer_from_bernstein(coef,n,m)==power
                neg=[sum(v<0 for k,v in coef.items() if k[4]==j) for j in range(m+1)]
                faces=zero_faces(coef,n,vs) if not any(neg) else []
                charts.append(dict(simplex=i,vertex_indices=ids,negative_by_index=neg,zero_faces=faces,basis_count=comb(n+4,4)*(m+1),coefficient_digest=digest([(list(k),v) for k,v in sorted(coef.items())])))
            results[name]=dict(degree=[n,m],positive_monomial=minima,positive_size_factors=removed,polynomial_digest=polynomial_digest(raw),charts=charts)
            print(json.dumps(dict(s=d['s'],triangle=d['triangle'],name=name,degree=[n,m],nonnegative_charts=sum(not any(c['negative_by_index']) for c in charts),total=len(charts))),flush=True)
        records.append(dict(s=d['s'],triangle=d['triangle'],polynomials=results))
        Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exact exploratory lambda resultant; exclusion requires all three signs and strictness with independent verification.',nu_interval=['1/3','1'],records=records,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
