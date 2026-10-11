"""Cancel the leading hard normal in two compatibility equations exactly."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import json
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round68_review.full_stationarity import mass_polynomials
from experiments.round71_construct.exposure_pilot import divide_variable,clear_q,unit_polynomial,tensor_coefficients,encode,HERE


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'compatibility_pilot.json');args=parser.parse_args();assert not args.output.exists()
    model=mass_polynomials(114,-1,1,0,1);z,q,a,d=map(variable,range(4));cases=[]
    for k in (2,3):
        replacements=(z*q,1-k*q,z*q,q,a,1+a-a*a-d)
        angular=model['angular'].substitute(replacements);radial=model['radial'].substitute(replacements)
        J=(a*a-3*a-F(k+3,k+1))*angular-(2*a-3)*radial
        J=divide_variable(J,1,5);cleared,degree=clear_q(J,k)
        transformed=unit_polynomial(cleared.substitute([z,q,a,a*(1-a)*d,Poly(0),Poly(0)]),k)
        degrees,coeffs=tensor_coefficients(transformed)
        negatives=[(index,value) for index,value in coeffs.items() if value<0]
        positives=[(index,value) for index,value in coeffs.items() if value>0]
        cases.append({'k':k,'q_division_degree':5,'q_clearing_degree':degree,'tensor_degrees':degrees,
                      'coefficient_slots':len(coeffs),'positive_coefficients':len(positives),'negative_coefficients':len(negatives),
                      'minimum':str(min(coeffs.values())),'maximum':str(max(coeffs.values())),
                      'negative_indices':[[list(index),str(value)] for index,value in negatives],
                      'positive_indices':[[list(index),str(value)] for index,value in positives],
                      'normalized_J':encode(J)})
    out={'status':'EXACT_LEADING_NORMAL_CANCELLATION_PILOT','definition':'J=(a²−3a−(k+3)/(k+1))*angular−(2a−3)*radial',
         'domain':'z in[(3k+1)/8,2],q=v/(4k−2z),a=(1+tau)/2,d=a(1−a)w; v,tau,w in[0,1]',
         'cases':cases,'scope':'A failed sign certificate is not a counterexample. A certified sign still requires strictness and independent review.',
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({key:value for key,value in out.items() if key!='cases'}|{'cases':[{key:row[key] for key in ('k','tensor_degrees','coefficient_slots','positive_coefficients','negative_coefficients','minimum','maximum')} for row in cases]}),flush=True)


if __name__=='__main__':main()
