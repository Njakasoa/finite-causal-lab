"""Motivated diagnostic for the failure of pure C positivity, not an IG saddle.

Around (alpha,rho,p,q)=(0,1,0,0), the first radial term of C/T
has order4. The exact family l=r=n,a=1,b=n-1,s=-1 approaches it.
All masses below are feasible, but lambda=17/50 violates the global ST
lower bound2/5. These points are therefore not physical counterexamples.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import signal
from pair_model import build
from polynomial_exact import divide_linear, evaluate


def main():
    signal.alarm(530)
    model=build(-1)
    scalar,remainder=divide_linear(model['C'],2,3)
    assert not remainder
    records=[]
    for n,lam in ((100,F(1,3)),(1000,F(17,50))):
        t=F(1,n)
        point=(t,1-t,t,t,lam)
        theta,eta,kappa=3*t,t/2,1-3*t
        masses=[evaluate(base,point)+slopes[0]*theta+slopes[1]*eta+slopes[2]*kappa
                for _,base,slopes in model['hard']+model['soft']]
        assert min(masses)>0
        records.append(dict(l=n,r=n,a=1,b=n-1,s=-1,lambda_value=str(lam),
                            theta=str(theta),eta=str(eta),kappa=str(kappa),
                            normalized_masses=list(map(str,masses)),C_over_T=str(evaluate(scalar,point)),
                            ST_lambda_lower='2/5',violates_ST=lam<F(2,5)))
    assert F(records[-1]['C_over_T'])<0
    # Exact lowest-order polynomial in the family at lambda=17/50.
    powers={}
    for key,value in scalar.items():
        for j in range(key[1]+1):
            degree=key[0]+j+key[2]+key[3]
            powers[degree]=powers.get(degree,F(0))+value*comb(key[1],j)*(-1)**j*F(17,50)**key[4]
    powers={degree:value for degree,value in powers.items() if value}
    assert min(powers)==4 and powers[4]<0
    result=dict(scope='Feasible mass profiles and negative pure critical sign, but ST-inadmissible potentials; no physical or general impossibility claim',
                family_C_over_T={str(k):str(v) for k,v in sorted(powers.items())},records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
