"""Independent tensor Bernstein audit of dt(N_h) on relaxed k2/k3 branches.

No resultant, root model, root affine transform or root Bernstein is imported.
One process, standard library/Fraction, alarm540seconds.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from math import comb
from pathlib import Path
import signal
import sys
import time
from experiments.round69_certificate_review.algebra import mass_polynomials

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def accumulate(poly,key,value):
    value=F(value)
    if value:
        poly[key]=poly.get(key,F(0))+value
        if not poly[key]:del poly[key]


def multiply(left,right):
    out={}
    for (i,j),x in left.items():
        for (m,n),y in right.items():accumulate(out,(i+m,j+n),x*y)
    return out


def hash_terms(poly):
    records=[{'powers':list(k),'coefficient':str(v)} for k,v in sorted(poly.items())]
    return hashlib.sha256(json.dumps(records,separators=(',',':')).encode()).hexdigest()


def substitute_profile(poly,k):
    """alpha=p=z*q,rho=1-k*q, with direct binomial expansion."""
    out={}
    for key,value in poly.terms.items():
        alpha,rho,p,q,a,t=key
        assert a==t==0
        for j in range(rho+1):
            accumulate(out,(alpha+p,alpha+p+q+j),value*comb(rho,j)*(-k)**j)
    return out


def formula(k):
    return {(0,0):F(1),(1,0):F(-7),(2,0):F(1),
        (0,1):F(-2*(k+1)),(1,1):F(14*k+8),(2,1):F(-2*(k+4)),
        (0,2):F((k+1)**2),(1,2):F(-(k+1)*(7*k+1)),(2,2):F((k+1)*(k+7))}


def cleared_negative(Fk,k):
    D={(0,0):F(4*k),(1,0):F(-2)}
    D2=multiply(D,D);out={}
    for qdegree in range(3):
        row={(z,0):value for (z,q),value in Fk.items() if q==qdegree}
        other=(D2,D,{(0,0):F(1)})[qdegree]
        for (z,_),value in multiply(row,other).items():accumulate(out,(z,qdegree),-value)
    return out


def unit_affine(poly,low,high):
    out={}
    for (degree,v),value in poly.items():
        for j in range(degree+1):
            accumulate(out,(j,v),value*comb(degree,j)*low**(degree-j)*(high-low)**j)
    return out


def forward(poly,zdegree=4,vdegree=2):
    assert all(m<=zdegree and n<=vdegree for m,n in poly)
    return {(i,j):sum((value*F(comb(i,m),comb(zdegree,m))*F(comb(j,n),comb(vdegree,n))
                      for (m,n),value in poly.items() if m<=i and n<=j),F(0))
            for i in range(zdegree+1) for j in range(vdegree+1)}


def inverse(coefficients,zdegree=4,vdegree=2):
    out={}
    for m in range(zdegree+1):
        for n in range(vdegree+1):
            value=sum((coefficients[i,j]*comb(zdegree,m)*comb(m,i)*(-1)**(m-i)
                       *comb(vdegree,n)*comb(n,j)*(-1)**(n-j)
                       for i in range(m+1) for j in range(n+1)),F(0))
            accumulate(out,(m,n),value)
    return out


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'derivative_verification.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    data=mass_polynomials(114,-1,1,0,1)
    derivative=data['N_h'].derivative(5)
    rows=[]
    for k,expected in ((2,F(45)),(3,F(17919,64))):
        direct=substitute_profile(derivative,k);Fk=formula(k)
        target={(z+1,q+4):6*(k+1)*value for (z,q),value in Fk.items()}
        assert direct==target
        low=F(3*k+1,8);high=F(2)
        assert 4*k-2*high>0
        G=cleared_negative(Fk,k)
        transformed=unit_affine(G,low,high)
        coefficients=forward(transformed)
        assert inverse(coefficients)==transformed
        assert len(coefficients)==15 and min(coefficients.values())>0
        assert min(coefficients.values())==expected
        records=[{'z_index':i,'v_index':j,'coefficient':str(value)} for (i,j),value in sorted(coefficients.items())]
        rows.append({'k':k,'z_interval':[str(low),str(high)],'q_bound':'0<q<=1/(4*k-2*z)',
            'source_derivative_identity':'dt(N_h)=6*(k+1)*z*q^4*F_k(z,q)',
            'source_derivative_identity_result':'PASS_EXACT_ALL_COEFFICIENTS',
            'cleared_polynomial':'G(z,v)=-(4*k-2*z)^2*F_k(z,v/(4*k-2*z))',
            'tensor_degrees':[4,2],'coefficient_slots':15,'positive_coefficients':15,
            'minimum_coefficient':str(min(coefficients.values())),'inverse_basis_identity':'PASS',
            'formula_sha256':hash_terms(Fk),'source_after_substitution_sha256':hash_terms(direct),
            'cleared_polynomial_sha256':hash_terms(G),'rational_coefficient_sha256':hash_terms(coefficients),
            'coefficients':records,'conclusion':'dt(N_h)<0 on the stated physical k branch'})
        print(k,min(coefficients.values()),'PASS',flush=True)
    forbidden=('experiments.round62_pure_cube.probe_universal','experiments.round63_review.transforms',
      'experiments.round40_central.rational_lp','experiments.round64_review.check',
      'experiments.round66_review.model','experiments.round68_review.full_stationarity',
      'experiments.round68.model','experiments.round68.transform','experiments.round70.resultant_probe')
    assert not any(m in sys.modules for m in forbidden)
    deps=('experiments/round70_certificate_review/derivative_check.py',
      'experiments/round69_certificate_review/algebra.py',
      'experiments/round62_pure_cube/universal_polynomial.py','experiments/round51/soft_orders.json')
    out={'status':'PASS_INDEPENDENT_EXACT_DT_NH_K2_K3',
      'scope':'Auxiliary derivative lemma only; no general114-minus exclusion',
      'rows':rows,'source_derivative_sha256':hash_terms(derivative.terms),
      'coefficient_slots':30,'positive_coefficients':30,'inverse_basis_identities':2,
      'general_114_minus_exclusion_established':False,'compiled_formalization':False,
      'forbidden_imports_confirmed_absent':list(forbidden),
      'dependencies_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:out[k] for k in ('status','coefficient_slots','positive_coefficients','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
