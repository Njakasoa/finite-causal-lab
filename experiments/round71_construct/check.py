"""Search-free exact checker for the three fixed compatibility separators.

The frozen category model supplies original six-variable polynomials.
All profile substitutions, products, divisions, rational clearings and
tensor conversions are local dictionary arithmetic, independent of discovery.
"""
import argparse
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import hashlib
import json
import signal
import sys
import time

from experiments.round68_review.full_stationarity import mass_polynomials

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
ZERO=(0,0,0)


def clean(poly):return {key:value for key,value in poly.items() if value}


def add(left,right,coefficient=F(1)):
    out=dict(left)
    for key,value in right.items():out[key]=out.get(key,F(0))+coefficient*value
    return clean(out)


def multiply(left,right):
    out={}
    for key,value in left.items():
        for other,coefficient in right.items():
            index=tuple(x+y for x,y in zip(key,other));out[index]=out.get(index,F(0))+value*coefficient
    return clean(out)


def split_profile(poly,k):
    """Direct expansion alpha=p=zq,rho=1-kq; keep coefficients of t."""
    out=[{},{}]
    for key,value in poly.terms.items():
        alpha,rho,p,q,a,t=key;assert t<=1
        for j in range(rho+1):
            index=(alpha+p,alpha+p+q+j,a)
            coefficient=value*comb(rho,j)*(-k)**j
            out[t][index]=out[t].get(index,F(0))+coefficient
    return tuple(clean(row) for row in out)


def sources(model,k):
    A0,A1=split_profile(model['angular'],k);R0,R1=split_profile(model['radial'],k);N0,N1=split_profile(model['N_h'],k)
    return {'A1':A1,'E':add(multiply(A0,R1),multiply(A1,R0),F(-1)),
            'Fexp':add(A0,multiply(A1,{ZERO:F(1),(0,0,1):F(1),(0,0,2):F(-1)})),
            'Ftheta':add(multiply(A1,N0),multiply(N1,A0),F(-1))}


def divide_q(poly,power):
    assert poly and min(key[1] for key in poly)==power
    result={(key[0],key[1]-power,key[2]):value for key,value in poly.items()}
    recovered={(key[0],key[1]+power,key[2]):value for key,value in result.items()}
    assert recovered==poly
    return result


def clear_and_affine(poly,degree,Lco,low,high):
    """Expand L^degree*P(z,v/L,a), z=low+span*x,a=(1+tau)/2."""
    assert max(key[1] for key in poly)==degree
    cleared={};l0,l1=Lco
    for (iz,iq,ia),value in poly.items():
        for j in range(degree-iq+1):
            index=(iz+j,iq,ia)
            coefficient=value*comb(degree-iq,j)*l0**(degree-iq-j)*l1**j
            cleared[index]=cleared.get(index,F(0))+coefficient
    out={};span=high-low
    for (iz,iv,ia),value in clean(cleared).items():
        for ix in range(iz+1):
            zco=comb(iz,ix)*low**(iz-ix)*span**ix
            for it in range(ia+1):
                index=(ix,iv,it)
                coefficient=value*zco*F(comb(ia,it),2**ia)
                out[index]=out.get(index,F(0))+coefficient
    return clean(out)


def tensor(poly,degrees):
    """Convert one axis at a time, then invert by exact differences."""
    keys=list(product(*(range(n+1) for n in degrees)))
    assert all(all(key[i]<=degrees[i] for i in range(3)) for key in poly)
    data={key:poly.get(key,F(0)) for key in keys}
    for axis,degree in enumerate(degrees):
        out={}
        for key in keys:
            value=F(0)
            for j in range(key[axis]+1):
                other=list(key);other[axis]=j
                value +=data[tuple(other)]*F(comb(key[axis],j),comb(degree,j))
            out[key]=value
        data=out
    coefficients=[data[key] for key in keys]
    for axis,degree in reversed(list(enumerate(degrees))):
        out={}
        for key in keys:
            values=[]
            for j in range(key[axis]+1):
                other=list(key);other[axis]=j;values.append(data[tuple(other)])
            for _ in range(key[axis]):values=[b-a for a,b in zip(values,values[1:])]
            out[key]=values[0]*comb(degree,key[axis])
        data=out
    assert clean(data)==poly
    return coefficients


def digest_coefficients(degrees,values):
    payload={'degrees':list(degrees),'coefficients':list(map(str,values))}
    return hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def check_case(model,case,spec):
    k,low,high,Lco,mu,nu=spec
    assert case['k']==k and list(map(F,case['z_interval']))==[low,high]
    assert list(map(F,case['L_coefficients']))==list(Lco)
    assert case['orientation']==1 and F(case['mu'])==mu and F(case['nu'])==nu
    assert min(mu,nu)>=0
    assert case['coefficient_order']=='lexicographic(x,v,tau)'
    assert case['tensor_degrees']==[12,5,4]
    assert min(Lco[0]+Lco[1]*z for z in (low,high))>0
    normalized={'A1':(4,3),'E':(9,5),'Fexp':(5,2),'Ftheta':(9,4)}
    assert case['source_normalizations']=={name:{'q_division_degree':power,'q_clearing_degree':degree} for name,(power,degree) in normalized.items()}
    fields=sources(model,k);unit={}
    for name,(power,degree) in normalized.items():
        unit[name]=clear_and_affine(divide_q(fields[name],power),degree,Lco,low,high)
    separator=add(add(unit['E'],unit['Fexp'],-mu),unit['Ftheta'],-nu)
    rows=[]
    for name,poly in (('A1',unit['A1']),('separator',separator)):
        values=tensor(poly,(12,5,4));assert all(value>0 for value in values)
        assert list(map(F,case['coefficients'][name]))==values
        digest=digest_coefficients((12,5,4),values);assert digest==case['coefficient_hashes'][name]
        assert min(values)==F(case['minimum_coefficients'][name])
        rows.append({'name':name,'coefficient_slots':len(values),'positive_coefficients':len(values),
                     'minimum':str(min(values)),'coefficient_sha256':digest,'inverse_identity':True})
    return {'number':case['number'],'k':k,'z_interval':list(map(str,(low,high))),'L_coefficients':list(map(str,Lco)),
            'mu':str(mu),'nu':str(nu),'orientation':1,'sources':normalized,'rows':rows,'strict_on_closed_unit_cube':True}


def validate_coverage():
    """Exact endpoint checks for the analytical rational cap partition."""
    switch=F(8,5)
    assert 8-2*switch==3*switch
    assert all(8-2*z>=3*z for z in (F(7,8),switch))
    assert all(3*z>=8-2*z for z in (switch,F(2)))
    assert all(12-2*z>=3*z for z in (F(5,4),F(2)))
    return {'k2_z_interval':['7/8','2'],'k2_switch':'8/5','k3_z_interval':['5/4','2'],
            'required_bounds':['q>0','z<2','8z>=3k+1','q(4k−2z)<=1','3zq<=1'],
            'cap_partition_exact':True,'mass_zero_faces_retained':True,'energy_matrix_inverse':False}


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification.json');args=parser.parse_args()
    certificate=json.loads((HERE/'certificate.json').read_text())
    assert certificate['schema']=='finite-causal-lab.normal-compatibility-separator.v1'
    assert certificate['context']=={'index':114,'sign':-1,'eh':1,'lh':0,'order':1}
    assert len(certificate['cases'])==3
    specs=((2,F(7,8),F(8,5),(F(8),F(-2)),F(10000),F(1)),
           (2,F(8,5),F(2),(F(0),F(3)),F(0),F(1)),
           (3,F(5,4),F(2),(F(12),F(-2)),F(0),F(7)))
    model=mass_polynomials(114,-1,1,0,1)
    rows=[check_case(model,case,spec) for case,spec in zip(certificate['cases'],specs)]
    assert [row['number'] for row in rows]==[0,1,2]
    coverage=validate_coverage()
    assert hashlib.sha256((HERE/'separator_candidates.json').read_bytes()).hexdigest()==certificate['discovery_data_sha256']
    dependencies=set(certificate['source_dependencies_sha256'])|{'experiments/round51/soft_orders.json'}
    for name,digest in certificate['source_dependencies_sha256'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest
    for module in tuple(sys.modules.values()):
        filename=getattr(module,'__file__',None)
        if filename:
            path=Path(filename).resolve()
            if path.suffix=='.py' and path.is_relative_to(ROOT/'experiments'):dependencies.add(str(path.relative_to(ROOT)))
    out={'status':'PASS_EXACT_COMPATIBILITY_NORMAL_SEPARATORS_K2_K3','boxes':3,'coefficient_slots':2340,'positive_coefficients':2340,
         'rows':rows,'coverage':coverage,'source_model':'Frozen category-matrix68_review','transform':'Local direct binomial expansion and sequential tensor conversion with inverse',
         'necessary_identities':['Ftheta=A1*Nh−N1*angular','Fexp=angular+A1*(T0−t)'],
         'scope':'Uniform114-,A=1,k2/3,hard10 with exposure and theta>=0; no global result beyond the fixed seven tight soft columns contract',
         'certificate_sha256':hashlib.sha256((HERE/'certificate.json').read_bytes()).hexdigest(),
         'read_dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in sorted(dependencies)},
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({key:out[key] for key in ('status','boxes','coefficient_slots','positive_coefficients','certificate_sha256','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
