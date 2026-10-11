"""Small exact separator pilot for114-, A=1, k=2/3 under exposure.

Tests two leading-normal cancellations on a rational rectangular cover.
No profile scan and no claim of energetic exclusion from a failed test.
"""
import argparse
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import hashlib
import json
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round68_review.full_stationarity import mass_polynomials

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def encode(poly):
    return [[list(key),str(value)] for key,value in sorted(poly.terms.items())]


def divide_variable(poly,axis,degree):
    assert all(key[axis]>=degree for key in poly.terms)
    out={}
    for key,value in poly.terms.items():
        new=list(key);new[axis]-=degree;out[tuple(new)]=value
    result=Poly(out)
    assert not (result*variable(axis)**degree-poly).terms
    return result


def clear_q(poly,k):
    z,v,a,d=map(variable,range(4));L=4*k-2*z
    degree=max(key[1] for key in poly.terms)
    result=Poly(0)
    for key,value in poly.terms.items():
        iz,iq,ia,id,unused1,unused2=key;assert not unused1 and not unused2
        result +=value*z**iz*v**iq*a**ia*d**id*L**(degree-iq)
    return result,degree


def unit_polynomial(poly,k):
    x,v,y,w=map(variable,range(4));low=F(3*k+1,8)
    return poly.substitute([low+(2-low)*x,v,F(1,2)*(1+y),w,Poly(0),Poly(0)])


def tensor_coefficients(poly,degrees=None):
    assert all(not key[4] and not key[5] for key in poly.terms)
    if degrees is None:degrees=tuple(max((key[i] for key in poly.terms),default=0) for i in range(4))
    assert all(all(key[i]<=degrees[i] for i in range(4)) for key in poly.terms)
    out={}
    for index in product(*(range(degree+1) for degree in degrees)):
        value=F(0)
        for key,coefficient in poly.terms.items():
            factor=F(1)
            for i in range(4):
                if key[i]>index[i]:factor=F(0);break
                factor *=F(comb(index[i],key[i]),comb(degrees[i],key[i]))
            value +=coefficient*factor
        out[index]=value
    # Forward differences invert the tensor conversion exactly.
    recovered={}
    for key in product(*(range(degree+1) for degree in degrees)):
        value=F(0)
        for index in product(*(range(power+1) for power in key)):
            factor=1
            for i in range(4):factor*=comb(degrees[i],key[i])*comb(key[i],index[i])*(-1)**(key[i]-index[i])
            value +=out[index]*factor
        if value:recovered[key+(0,0)]=value
    assert recovered==poly.terms
    return degrees,out


def coefficient_range(left,right):
    low=None;high=None;impossible=[]
    for index,value in left.items():
        direction=right[index]
        if direction>0:
            bound=-value/direction;low=bound if low is None else max(low,bound)
        elif direction<0:
            bound=-value/direction;high=bound if high is None else min(high,bound)
        elif value<0:impossible.append(index)
    low=F(0) if low is None else max(F(0),low)
    return {'low':str(low),'high':str(high) if high is not None else None,
            'impossible_indices':[list(key) for key in impossible],
            'feasible':not impossible and (high is None or low<=high)}


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'exposure_pilot.json');args=parser.parse_args()
    assert not args.output.exists()
    model=mass_polynomials(114,-1,1,0,1);z,q,a,d=map(variable,range(4));T0=1+a-a*a
    cases=[]
    for k in (2,3):
        replacements=(z*q,1-k*q,z*q,q,a,T0-d)
        fields={name:model[name].substitute(replacements) for name in ('angular','radial','N_h')}
        A=-fields['angular']+(2*a-3)*fields['N_h']
        B=-fields['radial']+(a*a-3*a-F(k+3,k+1))*fields['N_h']
        normalized=[divide_variable(poly,1,5) for poly in (A,B)]
        cleared=[clear_q(poly,k) for poly in normalized];assert cleared[0][1]==cleared[1][1]
        # Exposure with t>=1 gives0<=d<=a(1-a); endpoints included here.
        w=variable(3)
        transformed=[unit_polynomial(poly.substitute([z,q,a,a*(1-a)*w,Poly(0),Poly(0)]),k) for poly,degree in cleared]
        degrees=tuple(max(max((key[i] for key in poly.terms),default=0) for poly in transformed) for i in range(4))
        coeffs=[tensor_coefficients(poly,degrees)[1] for poly in transformed]
        rows=[]
        for name,poly,coefficient in zip(('A','B'),normalized,coeffs):
            negatives=[(index,value) for index,value in coefficient.items() if value<0]
            rows.append({'name':name,'normalized_polynomial':encode(poly),'coefficient_slots':len(coefficient),
                         'positive_coefficients':sum(value>0 for value in coefficient.values()),
                         'negative_coefficients':len(negatives),'minimum':str(min(coefficient.values())),
                         'negative_indices':[[list(index),str(value)] for index,value in negatives]})
        cases.append({'k':k,'variables':['z','v','tau','w'],'z_interval':[str(F(3*k+1,8)),'2'],
                      'q_definition':'q=v/(4*k-2*z)','a_definition':'a=(1+tau)/2','d_definition':'d=a*(1-a)*w',
                      'q_clearing_degree':cleared[0][1],'tensor_degrees':degrees,'rows':rows,
                      'nonnegative_constant_combination_A_plus_cB':coefficient_range(*coeffs)})
    dependencies=('experiments/round68_review/full_stationarity.py','experiments/round70_analytic/normal_reparam.md')
    out={'status':'EXACT_EXPOSURE_SEPARATOR_PILOT','cases':cases,'scope':'Rectangular rational over-cover; failed Bernstein or constant-combination tests prove no nonexistence or existence.',
         'dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in dependencies},'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'elapsed_seconds':out['elapsed_seconds'],'cases':[{'k':case['k'],'degrees':case['tensor_degrees'],'rows':[{key:row[key] for key in ('name','coefficient_slots','negative_coefficients','minimum')} for row in case['rows']],'range':case['nonnegative_constant_combination_A_plus_cB']} for case in cases]}),flush=True)


if __name__=='__main__':main()
