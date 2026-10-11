"""Direct planar eta window on 0<=lambda<=nu<=1, no critical-root inversion."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse, json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,variable
from certificate_tools import strip_positive_size,digest,zero_faces,polynomial_digest,interval_lambda
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def windows(model):
    M,b=model['M'],model['b']; nu=variable(4)
    # Each row stores the two coefficients of lambda; variable4 denotes nu.
    psi=[(plus(row[0],row[1],times(nu,row[3]),row[4]),plus(row[2],scaled(times(nu,row[1]),-1))) for row in M]
    beta=plus(b[2],scaled(times(nu,b[1]),-1))
    V=[plus(psi[2][i],scaled(times(nu,psi[1][i]),-1)) for i in (0,1)]
    theta=[plus(times(b[2],psi[1][i]),scaled(times(b[1],psi[2][i]),-1)) for i in (0,1)]
    eta=[plus(times(b[4],V[i]),scaled(times(beta,psi[4][i]),-1),scaled(theta[i],-1)) for i in (0,1)]
    return {'minus_eta_lambda_zero':scaled(eta[0],-1),'minus_eta_lambda_nu':scaled(plus(eta[0],times(nu,eta[1])),-1)},dict(beta=beta,V=V,theta=theta,eta=eta,psi=psi)

def main():
    signal.alarm(530);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument("--lower",type=F,default=F(0));args=parser.parse_args();assert 0<=args.lower<1
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['ordering']=='A<B' and d['event']=='p10']
    records=[]
    for domain in domains:
        model=full_model(domain['s'],domain['triangle'],'A<B','p10'); polynomials,_=windows(model); results={}
        for name,raw in polynomials.items():
            poly,removed=strip_positive_size(raw);poly=interval_lambda(poly,args.lower,F(1));n=max(sum(k[:4]) for k in poly);m=max(k[4] for k in poly);charts=[]
            for i,ids in enumerate(domain['simplices']):
                vertices=[tuple(map(F,domain['vertices'][j])) for j in ids]
                power,a=affine_integer(poly,vertices,n);coef,b=integer_to_bernstein(power,n,m)
                assert integer_from_bernstein(coef,n,m)==power
                negative=[sum(v<0 for k,v in coef.items() if k[4]==j) for j in range(m+1)]
                faces=zero_faces(coef,n,vertices) if not any(negative) else []
                charts.append(dict(simplex=i,vertex_indices=ids,negative_by_index=negative,positive_count=sum(v>0 for v in coef.values()),basis_count=comb(n+4,4)*(m+1),zero_faces=faces,coefficient_digest=digest([(list(k),v) for k,v in sorted(coef.items())])))
            results[name]=dict(degree=[n,m],removed_positive_size_factors=removed,polynomial_digest=polynomial_digest(poly),charts=charts)
            print(json.dumps(dict(s=domain['s'],triangle=domain['triangle'],name=name,nonnegative_charts=sum(not any(c['negative_by_index']) for c in charts),total=len(charts),negative_by_index=[sum(c['negative_by_index'][j] for c in charts) for j in range(m+1)])),flush=True)
        records.append(dict(s=domain['s'],triangle=domain['triangle'],domain_digest=digest(domain),polynomials=results))
        Path(__file__).with_name('eta_window_probe'+('_lower_'+str(args.lower).replace('/','_') if args.lower else '')+'.json').write_text(json.dumps(dict(scope='Exploratory planar eta sign at lambda=0 and lambda=nu; affine interpolation in lambda. Not a theorem until independent model and strict faces checked.',nu_interval=[str(args.lower),'1'],records=records,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
