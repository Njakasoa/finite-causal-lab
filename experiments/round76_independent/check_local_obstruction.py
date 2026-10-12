"""Exact local irrational-stationarity obstruction, not an admissible IG saddle.

Reconstruct support19 independently of the bounded search output. Verify an
isolated irrational hard mass, all primary category residuals, and the exact
failure x<z which prevents the required hard branch/transport dual.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from math import isqrt
from pathlib import Path
import signal
import time

from .linear import dot, determinant, primitive, serialize, rank
from .model import pencil, at_parameter, column, margin_matrix
from .pencil import reconstruct, line_numerator
from .check_reduction import projected
from . import polynomial as P

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PROFILE=(5,6,2,3,1)
CONTEXT=(0,1,-1)
CELLS=(('cube',(0,1,0)),('cube',(0,1,1)),('cube',(1,0,1)),
       ('line',(0,1)),('line',(1,0)))
INTERVAL=(F(18145273,335544320),F(36290547,671088640))
EXPECTED_POLYNOMIAL=(9791120948157,-181578454171560,6059061555750,
                     66204698760000,-7370898937500,-10318937500000,207046875000)


def category_counts(layer,kind,ix):
    a=[F(0)]*4;s=[F(0)]*4
    if kind=='cube':
        i,j,k=ix
        if layer==1:a[i]+=1;a[2+j]+=1;s[k]=1
        else:a[2+i]+=1;a[j]+=1;s[2+k]=1
    else:
        n,L=ix;offset=0 if layer==1 else 2
        a[offset]=2-n;a[offset+1]=n;s[2+L if layer==1 else L]=1
    assert sum(a)==2 and sum(s)==1
    return a,s


def primary_residuals(data,certificate):
    """All eight weighted category residuals are identically zero in theta."""
    basis=[[F(i==j) for j in range(5)] for i in range(5)]
    images=[projected(*PROFILE,v)[:2] for v in basis]
    category_rows=[[images[j][mode][i] for j in range(5)] for mode in (0,1) for i in range(4)]
    potentials=[line_numerator(row,certificate) for row in category_rows]
    _,_,nA,nS=projected(*PROFILE,basis[0])
    delta=(-F(1,3),F(2,3),-F(5,9),F(4,9))
    residuals=[P.sub(P.scale(certificate['determinant'],n*delta[i%4]),P.scale(potentials[i],3*n))
               for i,n in enumerate(nA+nS)]
    for layer,cells,masses,weight in (
        (1,data['hard_cells'],[(b,d) for b,d in zip(data['hard_base'],data['hard_direction'])],F(4,3)),
        (2,data['soft_cells'],[(v,) for v in data['soft_masses']],F(7,3))):
        for (kind,ix),mass in zip(cells,masses):
            a,s=category_counts(layer,kind,ix)
            cell=(F(0),)
            for count,h in zip(a+s,potentials):cell=P.add(cell,P.scale(h,count))
            for i,count in enumerate(a+s):
                multiplier=weight*count/(2 if i<4 else 1)
                residuals[i]=P.add(residuals[i],P.scale(P.mul(mass,cell),multiplier))
    assert residuals==[(F(0),)]*8,residuals
    return category_rows,residuals


def verify():
    source=ROOT/'experiments/round51/soft_orders.json'
    row=json.loads(source.read_text())['supports'][19]
    assert tuple((kind,tuple(ix)) for kind,ix in row['cells'])==CELLS and row['rank']==5
    data=pencil(*PROFILE,CELLS,*CONTEXT)
    assert data is not None and data['interval']==(F(0),F(2,5))
    assert data['hard_base']==[F(3,5),F(1),F(2,5),F(0),F(0),F(2,3),F(1,3)]
    assert data['hard_direction']==[F(x) for x in (1,-1,-1,1,1,-1,0)]
    assert data['soft_masses']==[F(2,3),F(2,15),F(6,5),F(1,5),F(4,5)]
    for theta in INTERVAL:
        assert all(b+theta*d>0 for b,d in zip(data['hard_base'],data['hard_direction']))
        assert all(v>0 for v in data['soft_masses'])
    certificate=reconstruct(data)
    poly=certificate['critical_polynomial']
    assert primitive(poly)==EXPECTED_POLYNOMIAL
    assert P.evaluate(poly,INTERVAL[0])*P.evaluate(poly,INTERVAL[1])<0
    assert P.root_count(poly,*INTERVAL)==1 and P.root_count(poly,F(0),F(2,5))==1
    sylvester=[]
    for theta in INTERVAL:
        matrix=at_parameter(data,theta)
        minors=[determinant([r[:k] for r in matrix[:k]]) for k in range(1,6)]
        assert min(minors)>0
        sylvester.append(minors)
    # By affine convexity these two PD matrices cover the isolating interval.
    determinant_bounds=P.interval_evaluate(certificate['determinant'],INTERVAL)
    assert determinant_bounds[0]>0
    signs={}
    for name,row,expected in (
        ('x',(1,0,0,0,0),1),('z',(0,0,1,0,0),1),('u',(0,0,0,1,0),1),
        ('w',(0,0,0,0,1),1),('x_minus_z',(1,0,-1,0,0),-1)):
        numerator=line_numerator(row,certificate)
        bounds=P.interval_evaluate(numerator,INTERVAL)
        assert bounds[0]>0 if expected>0 else bounds[1]<0
        signs[name]=dict(numerator=numerator,interval_bounds=bounds,sign=expected)
    prime=19
    assert prime>=2 and all(prime%d for d in range(2,isqrt(prime)+1))
    assert EXPECTED_POLYNOMIAL[-1]%prime!=0
    residues=[sum(c*pow(x,i,prime) for i,c in enumerate(EXPECTED_POLYNOMIAL))%prime for x in range(prime)]
    assert residues==[3,14,6,11,17,4,4,14,9,17,9,3,2,13,14,2,8,3,18]
    assert all(residues)
    # Dv_y=-H*x !=0. A rational v would force rational theta in M0v+theta Dv=B.
    H=3*(F(1,5)+F(1,6))*(F(2,6)-F(1,5))
    assert H>0 and data['D'][1]==[-H,F(0),F(0),F(0),F(0)]
    category_rows,residuals=primary_residuals(data,certificate)
    # Primary finite CP witness; residue4 mod45, choose seed49.
    seed=49;total=4*seed-6
    low,high=F(2*total,15),F(total,18)
    low_floor,high_floor=low.numerator//low.denominator,high.numerator//high.denominator
    assert low-low_floor==F(1,3) and high-high_floor==F(5,9)
    assert (low_floor,high_floor)==(25,10)
    assert 0<=25<26<=seed and 0<=10<11<=seed+1
    assert 5*25+2+6*10+3==5*25+1+6*10+4==total
    assert 18*10+10==total
    assert (8*4-12-6+1)%15==0 and (4*4-6-9-1)%18==0
    assert rank(data['D'])==4
    return dict(status='PASS_LOCAL_COUNTEREXAMPLE_NOT_IG_SADDLE',source_index=19,profile=PROFILE,context=CONTEXT,
                source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                populations_A=(3,2,3,3),populations_S=(4,1,2,4),
                CP_class=dict(residue=4,period=45,seed=49,low_degrees=(25,26),high_degrees=(10,11),per_mode_total=190),
                soft_cells=CELLS,soft_masses=data['soft_masses'],hard_base=data['hard_base'],
                hard_direction=data['hard_direction'],hard_mass_interval=data['interval'],
                M0=data['M'],DeltaM=data['D'],rhs=data['rhs'],certificate=certificate,
                primitive_critical_polynomial=EXPECTED_POLYNOMIAL,isolating_interval=INTERVAL,
                root_count_in_mass_interval=1,sylvester_minors_at_interval_ends=sylvester,
                determinant_interval_bounds=determinant_bounds,sign_certificates=signs,
                no_rational_theta=dict(prime=prime,prime_verified=True,leading_coefficient_mod_prime=EXPECTED_POLYNOMIAL[-1]%prime,residue_values=residues),
                Dv_y_coefficient=-H,complete_primary_category_residuals=residuals,
                category_projection_rows=category_rows,
                established='Rational positive soft masses, feasible positive hard masses, exact full stationarity and hard quadric admit an irrational theta and irrational v locally.',
                failed_condition='x-z<0. Therefore hard1000 strict and its complete transport dual fail; this is not an IG optimum or a realized independent-support causal saddle.',
                not_established=['irreducibility of sextic','irrational IG optimum','new global degree bound','uniform exclusion of154supports'])


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'local_obstruction_verification.json')
    args=parser.parse_args();signal.alarm(540);started=time.monotonic()
    result=verify();result['elapsed_seconds']=time.monotonic()-started
    result['code_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.glob('*.py')}
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'local_obstruction_verification.json'
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps({k:v for k,v in serialize(result).items() if k in ('status','source_index','profile','failed_condition','elapsed_seconds')},indent=2))


if __name__=='__main__':main()
