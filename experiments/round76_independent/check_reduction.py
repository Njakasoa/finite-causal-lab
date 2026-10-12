"""Exact tests of the common soft-price and hard-pencil reconstruction.

The theorem is analytical. Rational tests check all158 cell models and the
primary projection, and are not a grid proof of general feasibility.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import signal
import time

from .linear import dot, rank, determinant, serialize, solve
from .model import (ALL_CELLS, column, raw_row, margin_matrix, hard_cells,
                    anchored_hard_family, exposed_dual, threshold_rows,
                    threshold_bounds, pencil, at_parameter)
from .check_inventory import verify as verify_inventory
from .pencil import reconstruct
from . import polynomial as P

HERE=Path(__file__).resolve().parent


def projected(l,r,a0,b0,sign,v):
    x,y,z,u,w=v
    dA=(a0*x+r*y+b0*z)/(l+r)
    dS=((a0-sign)*u+(b0+sign)*w)/(l+r)
    tau=(2*y+2*F(b0,r)*z+F(b0+sign,r)*w-2*dA-dS)/(3*l)
    A=(-dA+tau*r,x-dA+tau*r,y-dA-tau*l,y+z-dA-tau*l)
    S=(-dS+tau*r,u-dS+tau*r,-dS-tau*l,w-dS-tau*l)
    nA=(l-a0,a0,r-b0,b0)
    nS=(l-a0+sign,a0-sign,r-b0-sign,b0+sign)
    assert dot(nA,A)==dot(nS,S)==0
    assert 2*dot(nA,[-r*A[0],-r*A[1],l*A[2],l*A[3]])+dot(nS,[-r*S[0],-r*S[1],l*S[2],l*S[3]])==0
    return A,S,nA,nS


def orbit_squares(layer,kind,ix,A,S):
    if kind=='cube':
        i,j,k=ix
        values=(A[i],A[2+j],S[k]) if layer==1 else (A[2+i],A[j],S[2+k])
        return sum((values[i]-values[j])**2 for i in range(3) for j in range(i))
    n,L=ix
    offset=0 if layer==1 else 2
    singleton=S[2+L] if layer==1 else S[L]
    # The sum is independent of which of the two A modes receives a mark.
    values=([A[offset]]*(2-n)+[A[offset+1]]*n+[singleton])
    return sum((values[i]-values[j])**2 for i in range(3) for j in range(i))


def primary_energy(data,theta,v):
    l,r,a0,b0,sign=data['profile']
    A,S,nA,nS=projected(l,r,a0,b0,sign,v)
    value=F(0)
    for layer,cells,masses,weight in (
        (1,data['hard_cells'],[b+theta*d for b,d in zip(data['hard_base'],data['hard_direction'])],F(2*l-r,3)),
        (2,data['soft_cells'],data['soft_masses'],F(2*r-l,3))):
        value+=weight*sum((mass*orbit_squares(layer,kind,ix,A,S) for (kind,ix),mass in zip(cells,masses)),F(0))
    f,g=F(a0-sign*F(1,3),l),F(b0+sign*F(1,3),r)
    delta=(-f,1-f,-g,1-g)
    linear=2*sum(n*d*h for n,d,h in zip(nA,delta,A))+sum(n*d*h for n,d,h in zip(nS,delta,S))
    return value,linear


def verify():
    inventory=verify_inventory()
    records=inventory['records']
    hard_records=[]
    for eh,lh,order in ((0,0,0),(0,1,-1),(0,1,1),(1,0,-1),(1,0,1),(1,1,0)):
        cells=hard_cells(eh,lh,order)
        _,direction,_=anchored_hard_family(cells,(F(2),F(1),F(2),F(1),F(1,2),F(1)),False)
        assert direction==[F(x) for x in (1,-1,-1,1,1,-1,0)]
        variation=[[sum(d*raw_row(1,kind,ix)[i]*raw_row(1,kind,ix)[j] for (kind,ix),d in zip(cells,direction)) for j in range(5)] for i in range(5)]
        expected=[[-2*eh,1,0,0,-lh],[1,0,0,0,0],[0,0,0,1,0],[0,0,1,0,0],[-lh,0,0,0,0]]
        assert variation==expected and rank(variation)==4
        assert determinant([row[:4] for row in variation[:4]])==1
        # Pair alone is rank<=2 but fails the shared I+n moment margin.
        pair=[F(0)]*7;pair[4]=F(1);pair[5]=F(-1)
        pair_residual=[dot(row,pair) for row in margin_matrix(1,cells)]
        assert pair_residual==( [F(0),F(0),F(-1),F(0),F(0),F(0)] )
        hard_records.append(dict(context=(eh,lh,order),direction=direction,
                                 cost_variation=variation,rank=4,principal_minor=1,
                                 isolated_pair_margin_residual=pair_residual))
    angles=((F(1,4),F(1,3),F(1,2)),(F(1,2),F(1,2),F(1)),
            (F(3,4),F(2,3),F(3,2)),(F(2,3),F(1,4),F(2)))
    threshold_checks=0
    for row in records:
        cells=row['cells']
        _,_,inequalities=threshold_rows(cells)
        for a,b,t in angles:
            for eh,lh in ((0,0),(0,1),(1,0),(1,1)):
                y=eh+lh*t-a*b
                v=(F(1),y,a,b,t)
                linear_pass=all(dot(g,v)>=0 for g in inequalities)
                direct=exposed_dual(2,cells,v)
                assert (direct is not None)==linear_pass,(row['source_index'],a,b,t,eh,lh)
                lo,hi,eqs=threshold_bounds(cells,a,b,t,y)
                assert linear_pass==(lo is None or hi is None or lo<=hi)
                if direct is not None:
                    pi=direct['dual'][5]
                    zeta=(pi-a*a-2*a*y)/(2*a)
                    assert (lo is None or zeta>=lo) and (hi is None or zeta<=hi)
                    assert all(zeta==value for value in eqs)
                threshold_checks+=1
    # Primary projection on a compatible rational profile per support. Some
    # profiles are deliberately nonphysical; these are algebraic identity tests.
    energy_checks=0;pencil_checks=[]
    for row in records:
        cells=row['cells']
        weights=[]
        cubes=[cell for cell in cells if cell[0]=='cube'];lines=[cell for cell in cells if cell[0]=='line']
        for trial in range(1,12):
            cw=[F((i+1)**(trial+1)) for i in range(len(cubes))]
            lw=[F((i+2)**(trial+2)) for i in range(len(lines))]
            cw=[2*v/sum(cw) for v in cw];lw=[v/sum(lw) for v in lw]
            alpha=sum(v*ix[1] for (_,ix),v in zip(cubes,cw))/2
            rho_s=sum(v*ix[2] for (_,ix),v in zip(cubes,cw))/2
            alpha_s=sum(v*ix[1] for (_,ix),v in zip(lines,lw))
            rho=(sum(v*ix[0] for (_,ix),v in zip(cubes,cw))+sum(v*ix[0] for (_,ix),v in zip(lines,lw)))/4
            p,q=alpha-alpha_s,rho_s-rho
            if p and q and p+q and 2*q!=p:
                break
        else:
            raise AssertionError(('no algebraic identity profile',row['source_index']))
        l,r=1/p,1/q
        data=pencil(l,r,alpha*l,rho*r,1,cells,0,0,0,False)
        assert data is not None
        scale=9*p*q*(p+q)
        for theta in (F(0),F(1,3)):
            matrix=at_parameter(data,theta)
            basis=[[F(i==j) for j in range(5)] for i in range(5)]
            vectors=basis+[ [x+y for x,y in zip(basis[i],basis[j])] for i in range(5) for j in range(i)]
            for v in vectors:
                energy,linear=primary_energy(data,theta,v)
                assert dot(v,[dot(r,v) for r in matrix])==scale*energy
                assert dot(v,data['rhs'])==scale*linear
                energy_checks+=1
        if row['source_index'] in (2,34,40,60,80,132,168,220):
            cert=reconstruct(data)
            pencil_checks.append(dict(source_index=row['source_index'],determinant_degree=len(cert['determinant'])-1,
                                      critical_degree=len(cert['critical_polynomial'])-1))
    return dict(status='PASS',scope='Analytical reduction identities and exact rational diagnostics; no bounded absence or global exclusion inferred',
                inventory_count=158,hard_variations=hard_records,threshold_equivalence_checks=threshold_checks,
                primary_projection_checks=energy_checks,polynomial_identity_cases=pencil_checks,
                identity_profiles_are_not_CP_claims=True)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'reduction_verification.json')
    args=parser.parse_args();signal.alarm(540);started=time.monotonic()
    result=verify();result['elapsed_seconds']=time.monotonic()-started
    result['code_sha256']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in HERE.glob('*.py')}
    output=args.output
    if output.is_dir() or not output.suffix:output=output/'reduction_verification.json'
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(serialize(result),indent=2)+'\n')
    print(json.dumps(serialize(result),indent=2))


if __name__=='__main__':main()
