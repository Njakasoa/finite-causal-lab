"""Exact two-multiplier pilot: resultant versus exposure and hard mass.

A1>0 would imply Fexp>=0 and Ftheta>=0 at every admissible angular
root. Tests these signs and a rational linear certificate on the NR70 cover.
"""
import argparse
from fractions import Fraction as F
from pathlib import Path
import json
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round68_review.full_stationarity import mass_polynomials
from experiments.round71_construct.exposure_pilot import divide_variable,clear_q,unit_polynomial,tensor_coefficients,encode,HERE


def feasible2(rows):
    """Fourier-Motzkin on a*u+b*v<=c, including u,v>=0."""
    lows=[(F(0),F(0),['v>=0'])];highs=[];direct=[(F(-1),F(0),['u>=0'])]
    for index,(a,b,c) in enumerate(rows):
        if b>0:highs.append((c/b,-a/b,[index]))
        elif b<0:lows.append((c/b,-a/b,[index]))
        else:direct.append((a,c,[index]))
    low=F(0);high=None;low_id=['u>=0'];high_id=None
    def bound(a,c,ids):
        nonlocal low,high,low_id,high_id
        if not a:return c>=0
        value=c/a
        if a>0:
            if high is None or value<high:high=value;high_id=ids
        elif value>low:low=value;low_id=ids
        return high is None or low<=high
    for a,c,ids in direct:
        if not bound(a,c,ids):return {'feasible':False,'lower':str(low),'upper':str(high),'lower_indices':low_id,'upper_indices':high_id,'contradiction_indices':ids}
    for l0,l1,li in lows:
        for h0,h1,hi in highs:
            if not bound(l1-h1,h0-l0,li+hi):return {'feasible':False,'lower':str(low),'upper':str(high),'lower_indices':low_id,'upper_indices':high_id,'contradiction_indices':li+hi}
    u=low if high is None else (low+high)/2
    vlow=max(l0+l1*u for l0,l1,_ in lows)
    vhigh=min((h0+h1*u for h0,h1,_ in highs),default=None)
    v=vlow if vhigh is None else (vlow+vhigh)/2
    assert min(u,v)>=0 and all(a*u+b*v<=c for a,b,c in rows)
    return {'feasible':True,'u':str(u),'v':str(v),'lower_u':str(low),'upper_u':str(high) if high is not None else None}


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'elimination_pilot.json');args=parser.parse_args();assert not args.output.exists()
    model=mass_polynomials(114,-1,1,0,1);z,q,a,t=map(variable,range(4));cases=[]
    for k in (2,3):
        fields={name:model[name].substitute((z*q,1-k*q,z*q,q,a,t)) for name in ('angular','radial','N_h')}
        A1=fields['angular'].derivative(3);A0=fields['angular']-t*A1
        R1=fields['radial'].derivative(3);R0=fields['radial']-t*R1
        N1=fields['N_h'].derivative(3);N0=fields['N_h']-t*N1
        assert all(not key[3] for poly in (A0,A1,R0,R1,N0,N1) for key in poly.terms)
        definitions={'A1':A1,'E':A0*R1-A1*R0,'Fexp':A0+A1*(1+a-a*a),'Ftheta':A1*N0-N1*A0}
        rows={};transformed={};powers={}
        for name,poly in definitions.items():
            power=min(key[1] for key in poly.terms);powers[name]=power
            normalized=divide_variable(poly,1,power);cleared,degree=clear_q(normalized,k)
            unit=unit_polynomial(cleared,k);transformed[name]=unit
            rows[name]={'q_division_degree':power,'q_clearing_degree':degree,'normalized_polynomial':encode(normalized)}
        degrees=tuple(max(max((key[i] for key in poly.terms),default=0) for poly in transformed.values()) for i in range(4))
        coefficients={name:tensor_coefficients(poly,degrees)[1] for name,poly in transformed.items()}
        for name,coefficient in coefficients.items():
            rows[name].update(coefficient_slots=len(coefficient),positive_coefficients=sum(value>0 for value in coefficient.values()),negative_coefficients=sum(value<0 for value in coefficient.values()),minimum=str(min(coefficient.values())),maximum=str(max(coefficient.values())))
        multipliers=[]
        for orientation in (1,-1):
            constraints=[(coefficients['Fexp'][key],coefficients['Ftheta'][key],orientation*coefficients['E'][key]) for key in coefficients['E']]
            result=feasible2(constraints);result['orientation']=orientation
            if result['feasible']:
                u,v=F(result['u']),F(result['v']);values=[c-x*u-y*v for x,y,c in constraints]
                result.update(minimum=str(min(values)),positive_coefficients=sum(value>0 for value in values),coefficient_slots=len(values))
            multipliers.append(result)
        cases.append({'k':k,'tensor_degrees':degrees,'rows':rows,'multipliers':multipliers})
    out={'status':'EXACT_RESULTANT_EXPOSURE_THETA_ELIMINATION_PILOT','definitions':{'Fexp':'A0+A1*T0','Ftheta':'A1*N0−N1*A0','E':'A0*R1−A1*R0'},
         'domain':'NR70 rectangular rational cover with q>0 and t<=T0; A1>0 required for necessary signs',
         'cases':cases,'scope':'Only the stated certificate ansatz is tested. Failure is not energetic feasibility or exclusion.', 'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'elapsed_seconds':out['elapsed_seconds'],'cases':[{'k':row['k'],'degrees':row['tensor_degrees'],'rows':{name:{key:item[key] for key in ('q_division_degree','q_clearing_degree','negative_coefficients','minimum','maximum')} for name,item in row['rows'].items()},'multipliers':row['multipliers']} for row in cases]}),flush=True)


if __name__=='__main__':main()
