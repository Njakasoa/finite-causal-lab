"""Exact two-parameter energy model for pure-line SC51 supports.

Variables alpha,rho,p,q,a=z/X=u/X,t=w/X. Discovery only.
"""
from fractions import Fraction as F
from pathlib import Path
import json
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round64_double.model import cell_sum
ROOT=Path(__file__).resolve().parents[2]
INDICES=(54,55,56,57,114,115,166,194,195)

def normalized_data(index,sign,eh,lh,order):
    assert index in INDICES and sign in (-1,1) and order in (-1,1)
    alpha,rho,p,q,a,t=map(variable,range(6));als=alpha-sign*p;rhs=rho+sign*q
    other=0 if (eh,lh)==(0,0) or ((eh,lh)==(1,0) and order>0) else 2 if (eh,lh)==(1,1) or ((eh,lh)==(0,1) and order>0) else 1
    V=(Poly(1),eh+lh*t-a*a,a,a,t);pair=rhs if lh else 1-rhs;nu=4*alpha-2+2*rho+2*als;up=nu-other*(1-pair)-eh*pair
    hard=[('cube',(1,0,0),2-2*rho-2*als,F(1)),('cube',(0,1,0),2*rho,F(-1)),('cube',(0,0,1),2*als,F(-1)),('cube',(0,1,1),Poly(0),F(1)),('line',(eh,lh),pair-up,F(1)),('line',(eh+1,lh),up,F(-1)),('line',(other,1-lh),1-pair,F(0))]
    source=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports'][index];assert len(source['kernel'])==1 and source['rank']==6 and not source['consistency']
    values=(Poly(1),alpha,rho,als,rhs)
    soft=[(kind,tuple(ix),sum((F(c)*v for c,v in zip(part,values)),Poly(0)),F(source['kernel'][0][number])) for number,((kind,ix),part) in enumerate(zip(source['cells'],source['particular']))]
    return V,hard,soft

def moments(index,sign,eh,lh,order):
    alpha,rho,p,q,a,t=map(variable,range(6));als=alpha-sign*p;rhs=rho+sign*q;size=p+q
    V,hard,soft=normalized_data(index,sign,eh,lh,order);x,y,z,u,w=V
    diagonal=2*q*alpha*x*x+2*p*(1-rho)*y*y+2*p*rho*(y+z)**2+q*als*u*u+p*rhs*w*w
    sums=[]
    for layer,cells in ((1,hard),(2,soft)):
        sums.append(sum((mass*cell_sum(layer,kind,ix,V)**2 for kind,ix,mass,_ in cells),Poly(0)))
        variation=sum((d*cell_sum(layer,kind,ix,V)**2 for kind,ix,_,d in cells),Poly(0));assert not variation.terms
    U=q*alpha*x+p*y+p*rho*z-q*als*u-p*rhs*w;W=-2*alpha*x+2*y+2*rho*z-als*u+rhs*w
    A=27*size*diagonal-3*size*((2*q-p)*sums[0]+(2*p-q)*sums[1])-18*U*U-2*size*size*W*W
    charge=(6*q*alpha*(1-alpha)+2*sign*p*q*alpha,-2*sign*p*q,6*p*rho*(1-rho)-2*sign*p*q*rho,q*als*(3*(1-alpha)+sign*p),p*rhs*(3*(1-rho)-sign*q))
    B=sum((v*c for v,c in zip(V,charge)),Poly(0));Ga=2*B.derivative(4)*A-B*A.derivative(4);Gt=2*B.derivative(5)*A-B*A.derivative(5)
    assert max(k[5]for k in Gt.terms)<=1
    return {'A':A,'B':B,'Ga':Ga,'Gt':Gt,'V':V,'charge':charge}

def contexts():
    source=json.loads((ROOT/'experiments/round64_review/inventory.json').read_text())['supports']
    return [(row['source_index'],eh,lh,order)for row in source if row['source_index']in INDICES for eh,lh,order,ab in row['contexts_after_t1_second_pair_filter']if order and ab==0]
