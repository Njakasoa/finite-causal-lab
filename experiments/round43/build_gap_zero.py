"""Fixed H=L+G certificate, using the independent pair-difference model40."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import comb
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,diff
from certificate_tools import interval_lambda,zero_faces,polynomial_digest,digest
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('gap_zero_certificate.json'));args=p.parse_args();rows=[]
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    for dom in domains:
        d=full_model(dom['s'],'low','A<B',dom['event']);K=d['K'];ds=plus(*d['d']);S=plus(K[0][0],scaled(K[0][1],2),K[1][1]);G=plus(d['NU'],scaled(d['NX'],-1));L=plus(scaled(times(diff(ds),S),2),scaled(times(ds,diff(S)),-1));H=plus(L,G)
        poly=interval_lambda(H,F(1,2),F(1));n=7;m=3
        assert max(sum(k[:4]) for k in poly)==n and max(k[4] for k in poly)==m
        for i,ids in enumerate(dom['simplices']):
            vs=[tuple(map(F,dom['vertices'][j])) for j in ids];power,a=affine_integer(poly,vs,n);coeff,b=integer_to_bernstein(power,n,m);assert integer_from_bernstein(coeff,n,m)==power and all(v>0 for v in coeff.values())
            faces=zero_faces(coeff,n,vs);end=zero_faces(coeff,n,vs,True);assert all(r['excluded_by_strict_size_or_ratio'] for r in faces+end)
            cd=sha256(''.join(str(k)+':'+str(F(v,a*b))+'\n' for k,v in sorted(coeff.items())).encode()).hexdigest()
            rows.append(dict(s=dom['s'],event=dom['event'],simplex=i,vertex_indices=ids,domain_digest=digest(dom),H_digest=polynomial_digest(H),degree=[n,m],basis_count=comb(n+4,4)*(m+1),positive_count=len(coeff),coefficient_sha256=cd,interior_zero_faces=faces,lower_endpoint_zero_faces=end))
    doc=dict(version=1,status='EXACT_H_POSITIVE_CERTIFICATE',H='L+G',L='2dsprime S-ds Sprime',G='NU-NX',normalization='Mhat=9pq(p+q)M,bhat=3pq b',lambda_interval=['1/2','1'],upper_endpoint_included=False,removed_size_factors=0,charts=rows,coefficients=sum(r['basis_count'] for r in rows))
    args.output.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='BUILT',charts=len(rows),coefficients=doc['coefficients'],elapsed_seconds=time.monotonic()-start),sort_keys=True))
if __name__=='__main__':main()
