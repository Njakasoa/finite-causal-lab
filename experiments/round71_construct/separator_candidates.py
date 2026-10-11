"""Curate small exact resultant/exposure/theta certificates on three boxes."""
import argparse
from fractions import Fraction as F
from math import ceil, floor
from pathlib import Path
import hashlib
import json
import signal
import time

from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round68_review.full_stationarity import mass_polynomials
from experiments.round71_construct.exposure_pilot import divide_variable,tensor_coefficients,encode,HERE,ROOT
from experiments.round71_construct.elimination_pilot import feasible2


def clear(poly,L):
    z,v,a,_=map(variable,range(4));degree=max(key[1] for key in poly.terms);out=Poly(0)
    for key,value in poly.terms.items():
        iz,iq,ia,*unused=key;assert not any(unused)
        out +=value*z**iz*v**iq*a**ia*L**(degree-iq)
    return out,degree


def small_witness(rows,solution):
    if not solution['feasible']:return None
    choices=[F(0),F(1),F(10),F(100),F(1000),F(10000),F(100000),F(solution['u'])]
    for u in choices:
        lower=F(0);upper=None;valid=True
        for x,y,c in rows:
            value=c-x*u
            if y>0:upper=value/y if upper is None else min(upper,value/y)
            elif y<0:lower=max(lower,value/y)
            elif value<=0:valid=False;break
        if not valid or (upper is not None and lower>=upper):continue
        candidates=[]
        if upper is None:candidates=[F(ceil(lower)+1)]
        else:
            for denominator in (1,2,4,8,16,32,64,128,256,1024,4096):
                first=floor(lower*denominator)+1;last=ceil(upper*denominator)-1
                if first<=last:
                    candidates.append(F(first,denominator));break
            candidates.append((lower+upper)/2)
        for v in candidates:
            values=[c-x*u-y*v for x,y,c in rows]
            if min(values)>0:return u,v,values
    return None


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'separator_candidates.json');args=parser.parse_args();assert not args.output.exists()
    model=mass_polynomials(114,-1,1,0,1);z,q,a,t=map(variable,range(4));cases=[]
    branch_specs=((2,F(7,8),F(8,5),(8,-2)),(2,F(8,5),F(2),(0,3)),(3,F(5,4),F(2),(12,-2)))
    for k,low,high,Lco in branch_specs:
        L=Lco[0]+Lco[1]*z
        fields={name:model[name].substitute((z*q,1-k*q,z*q,q,a,t)) for name in ('angular','radial','N_h')}
        A1=fields['angular'].derivative(3);A0=fields['angular']-t*A1
        R1=fields['radial'].derivative(3);R0=fields['radial']-t*R1
        N1=fields['N_h'].derivative(3);N0=fields['N_h']-t*N1
        definitions={'A1':A1,'E':A0*R1-A1*R0,'Fexp':A0+A1*(1+a-a*a),'Ftheta':A1*N0-N1*A0}
        transformed={};normalizations={}
        for name,poly in definitions.items():
            power=min(key[1] for key in poly.terms);normalized=divide_variable(poly,1,power)
            cleared,degree=clear(normalized,L)
            transformed[name]=cleared.substitute((low+(high-low)*z,q,F(1,2)*(1+a),Poly(0),Poly(0),Poly(0)))
            normalizations[name]={'q_division':power,'L_multiplication':degree,'normalized_terms':encode(normalized)}
        degrees=tuple(max(max((key[i] for key in poly.terms),default=0) for poly in transformed.values()) for i in range(4))
        coefficients={name:tensor_coefficients(poly,degrees)[1] for name,poly in transformed.items()}
        assert min(coefficients['A1'].values())>0
        rows=[(coefficients['Fexp'][key],coefficients['Ftheta'][key],coefficients['E'][key]) for key in coefficients['E']]
        solution=feasible2(rows);witness=small_witness(rows,solution)
        case={'k':k,'z_interval':list(map(str,(low,high))),'L_coefficients':list(map(str,Lco)),
              'profile_variables':['x','v','tau'],'substitutions':'z=low+(high−low)x,q=v/L(z),a=(1+tau)/2',
              'tensor_degrees':degrees[:3],'normalizations':normalizations,'LP_solution':solution,
              'A1_positive_coefficients':len(coefficients['A1']),'A1_minimum':str(min(coefficients['A1'].values())),
              'A1_coefficients':[[list(key[:3]),str(value)] for key,value in coefficients['A1'].items()]}
        if witness:
            u,v,values=witness;case.update(status='STRICT_CANDIDATE',mu=str(u),nu=str(v),
                                         separator_definition='Eclear−mu*Fexpclear−nu*Fthetaclear',
                                         separator_minimum=str(min(values)),separator_positive_coefficients=len(values),
                                         separator_coefficients=[[list(key[:3]),str(value)] for key,value in zip(coefficients['E'],values)])
        else:case['status']='NO_STRICT_CANDIDATE_IN_ANSATZ'
        cases.append(case)
    deps=('experiments/round68_review/full_stationarity.py','experiments/round70_analytic/normal_reparam.md','experiments/round70_analytic/integer_reduction.md')
    out={'status':'EXACT_SEPARATOR_CANDIDATES_UNREVIEWED','cases':cases,'strict_candidates':sum(case['status']=='STRICT_CANDIDATE' for case in cases),
         'contract':'114-,A=1,k2/3,hard10,t>1,angular=radial=0,Nh=HCtheta>=0; exposure only when mu>0',
         'q_cap_partition':'k2 switch8/5 from min(1/(8−2z),1/(3z)); k3 q<=1/(12−2z)',
         'dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in deps},'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'status':out['status'],'elapsed_seconds':out['elapsed_seconds'],'cases':[{key:case.get(key) for key in ('k','z_interval','L_coefficients','status','mu','nu','tensor_degrees','A1_minimum','separator_minimum')} for case in cases]}),flush=True)


if __name__=='__main__':main()
