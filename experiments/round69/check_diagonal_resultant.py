"""Rebuild diagonal obstruction from the independently reviewed matrix model."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round68_review.full_stationarity import mass_polynomials
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification_diagonal_resultant.json');args=ap.parse_args()
    model=mass_polynomials(114,-1,1,0,1)
    p,a,t=variable(2),variable(4),variable(5)
    sub=[(1-p)*F(1,3),(2+p)*F(1,3),p,p,a,t]
    angular=model['angular'].substitute(sub);radial=model['radial'].substitute(sub)
    def split(P):
        assert all(k[5]<=1 for k in P.terms)
        return [Poly({k[:5]+(0,):c for k,c in P.terms.items()if k[5]==degree})for degree in(0,1)]
    A0,A1=split(angular);R0,R1=split(radial)
    E=A0*R1-A1*R0
    assert E.terms and all(k[2]>=6 for k in E.terms)
    Q=Poly({(0,0,k[2]-6,0,k[4],0):c*F(27,64) for k,c in E.terms.items()})
    assert not(E-F(64,27)*p**6*Q).terms
    assert all(k[0]==k[1]==k[3]==k[5]==0 for k in Q.terms)
    dp=max(k[2]for k in Q.terms);da=max(k[4]for k in Q.terms)
    transformed={}
    for key,c in Q.terms.items():
        i,j=key[2],key[4]
        for v in range(j+1):
            transformed[i,v]=transformed.get((i,v),F(0))+c*F(comb(j,v),4**i*2**j)
    coefficients={}
    for u in range(dp+1):
        for v in range(da+1):
            coefficients[u,v]=sum((c*F(comb(u,i),comb(dp,i))*F(comb(v,j),comb(da,j))
                   for (i,j),c in transformed.items()if i<=u and j<=v),F(0))
    assert(dp,da)==(6,4)and len(coefficients)==35
    assert min(coefficients.values())==F(1701,64)>0
    # Exact inverse basis expansion independently confirms the 35 coefficients.
    inverse={}
    for (u,v),c in coefficients.items():
        for i in range(u,dp+1):
            left=comb(dp,u)*comb(dp-u,i-u)*(-1)**(i-u)
            for j in range(v,da+1):
                right=comb(da,v)*comb(da-v,j-v)*(-1)**(j-v)
                inverse[i,j]=inverse.get((i,j),F(0))+c*left*right
    assert {k:v for k,v in inverse.items()if v}=={k:v for k,v in transformed.items()if v}
    rows=[[list(k),str(v)]for k,v in sorted(coefficients.items())]
    dependency=ROOT/'experiments/round68_review/full_stationarity.py'
    out={'status':'PASS_EXACT_UNIFORM_DIAGONAL_RESULTANT','family':'114,-1; l=r=3n+1,a0=n,b0=2n+1,n>=1',
        'resultant':'angular0*radial1-angular1*radial0=(64/27)*p^6*Q(p,a)',
        'rectangle':{'p':['0','1/4'],'a':['1/2','1']},'physical_p_strictly_positive':True,
        'degree_p':dp,'degree_a':da,'coefficient_count':len(rows),'strictly_positive_coefficients':len(rows),
        'minimum_coefficient':str(min(coefficients.values())),'inverse_basis_identity':True,
        'coefficients':rows,'coefficient_sha256':sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest(),
        'dependency_sha256':{str(dependency.relative_to(ROOT)):sha256(dependency.read_bytes()).hexdigest()},
        'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items()if k!='coefficients'}))
if __name__=='__main__':main()
