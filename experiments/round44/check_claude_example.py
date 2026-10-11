"""Exact reconstruction of Claude44's symmetric example; no global theorem."""
from fractions import Fraction as F
from math import comb
import argparse
from pathlib import Path
import json, signal, sys, time
ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'experiments/round39_central'),str(ROOT/'experiments/round42')]
from stationarity import parameters,reduction,scale,add,mul,derivative,evaluate
from ig_profile_class import reconstruct

def bernstein(poly,degree): return [sum(poly[j]*F(comb(i,j),comb(degree,j)) for j in range(min(i,len(poly)-1)+1)) for i in range(degree+1)]
def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--output",type=Path); args=parser.parse_args()
    signal.alarm(100); start=time.monotonic()
    profile=(3,3,1,2,-1); doc=reduction(parameters(*profile),'1000','A<B','low',6)
    assert scale(doc['K'][0][0],27)==list(map(F,[143,56,98]))
    assert scale(doc['K'][0][1],27)==list(map(F,[22,17,-48]))
    assert scale(doc['K'][1][1],27)==list(map(F,[56,-60,45]))
    assert [scale(p,9) for p in doc['d']]==[[20,16],[10,-6]]
    delta=list(map(F,[1254,-1032,1731,-288,351])); n=list(map(F,[775,-230,673,300,162]))
    assert scale(doc['D'],729)==scale(delta,6)
    assert scale(doc['N'],2187)==scale(n,36)
    assert mul(doc['N'],delta)==scale(mul(n,doc['D']),2)
    w=list(map(F,[28410,-55287,83433,-57066,25209,4911,-8442]))
    assert add(mul(derivative(n),delta),scale(mul(n,derivative(delta)),-1))==scale(w,18)
    wb=bernstein(w,6); assert wb==list(map(F,['28410','38391/2','77716/5','72999/5','75963/5','18648','21168'])) and min(wb)>0
    P=add(scale(delta,17),scale(n,-20)); pb=bernstein(P,4)
    assert pb==list(map(F,['5818','2582','12043/6','2739/2','672'])) and min(pb)>0
    assert evaluate(P,F(3,2))==F(-10253,16)
    assert min(bernstein(delta,4))>0
    # Positivity at the external comparison point is checked separately.
    assert evaluate(delta,F(3,2))>0
    crt=reconstruct(*profile)
    result=dict(status='PASS',profile=profile,IG_class=crt,critical_bernstein=list(map(str,wb)),comparison_bernstein=list(map(str,pb)),scope='Exact formal profile exclusion C>0 on[0,1]; R<17/10 there and R(3/2)>17/10. No universal exclusion, PSD theorem, or global IG optimum inferred.',elapsed_seconds=time.monotonic()-start)
    (args.output or Path(__file__).with_name('claude_example_verification.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
