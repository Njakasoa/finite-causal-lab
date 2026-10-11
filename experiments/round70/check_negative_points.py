"""Exact counterexamples to positivity on relaxed integer-stratum domains."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'negative_points_verification.json');args=ap.parse_args()
    source=ROOT/'experiments/round69_construct/resultants.json'
    row=next(r for r in json.loads(source.read_text())['rows']if(r['index'],r['sign'])==(114,-1))
    cases=[]
    for k,p,q,expected in((2,F(7,800),F(1,100),F(-2977404469389,655360000000000000000000)),
                         (3,F(5,2432),F(1,608),F(-2457366474915,27611867714016404964477239296))):
        alpha,rho=p,1-k*q;point=(alpha,rho,p,q,F(1),F(0));value=F(0)
        for term in row['quotient']:
            monomial=F(term['coefficient'])
            for x,n in zip(point,term['powers']):monomial*=x**n
            value+=monomial
        assert value==expected and value<0
        margins=(8*p-(3*k+1)*q,(2*k+1)*q-2*p,1+2*p-4*k*q)
        assert all(x>=0 for x in margins) and 2*p>q and 2*q>p
        assert 0<p<=F(1,3) and 0<q<=F(1,k+2)
        assert (1/p).denominator!=1
        half_open_witness=None
        for exponent in range(2,10):
            a=1-F(1,10**exponent);coordinates=point[:4]+(a,F(0));v=F(0)
            for term in row['quotient']:
                monomial=F(term['coefficient'])
                for x,n in zip(coordinates,term['powers']):monomial*=x**n
                v+=monomial
            if v<0:
                half_open_witness={'a':str(a),'Q':str(v)};break
        assert half_open_witness is not None
        cases.append({'k':k,'profile':list(map(str,point[:4])),'a':'1','Q':str(value),
          'negative_point_with_a_less_than_one':half_open_witness,
          'marginal_inequalities':list(map(str,margins)),'l':str(1/p),'r':str(1/q),
          'integer_population_profile':False,'physical_stationary_counterexample':False})
    out={'status':'PASS_RELAXED_QUOTIENT_NEGATIVE_POINTS','cases':cases,
      'scope':'Two rational relaxed profiles with negative Q at a=1 and at an explicit a in [1/2,1); no CP or stationary saddle asserted',
      'source_sha256':sha256(source.read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n');print(out['status'])
if __name__=='__main__':main()
