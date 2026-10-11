"""Exact restricted moments for the seven SC51 double-link supersupports."""
from fractions import Fraction as F
from pathlib import Path
import json
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
ROOT=Path(__file__).resolve().parents[2]
CASES={58:(0,0,0),59:(0,0,0),116:(0,1,1),117:(0,1,1),167:(1,0,1),196:(1,0,0),197:(1,0,0)}


def normalized_data(index,sign):
    alpha,rho,p,q,a,_=[variable(i) for i in range(6)];als=alpha-sign*p;rhs=rho+sign*q
    eh,lh,other=CASES[index]
    t=(1-a+a*a if index in (116,117) else a-a*a+(1 if index in (196,197) else 0))
    y=eh+lh*t-a*a;V=(Poly(1),y,a,a,t)
    pair=rhs if lh else 1-rhs;nu=4*alpha-2+2*rho+2*als;up=nu-other*(1-pair)-eh*pair
    hard=[('cube',(1,0,0),2-2*rho-2*als,F(1)),('cube',(0,1,0),2*rho,F(-1)),
          ('cube',(0,0,1),2*als,F(-1)),('cube',(0,1,1),Poly(0),F(1)),
          ('line',(eh,lh),pair-up,F(1)),('line',(eh+1,lh),up,F(-1)),
          ('line',(other,1-lh),1-pair,F(0))]
    source=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports'][index]
    assert len(source['kernel'])==2 and source['rank']==6 and not source['consistency']
    values=(Poly(1),alpha,rho,als,rhs)
    soft=[]
    for number,((kind,ix),part) in enumerate(zip(source['cells'],source['particular'])):
        mass=sum((F(c)*v for c,v in zip(part,values)),Poly(0))
        soft.append((kind,tuple(ix),mass,tuple(F(k[number]) for k in source['kernel'])))
    return V,hard,soft


def cell_sum(layer,kind,ix,V):
    x,y,z,u,w=V
    if kind=='cube':
        i,j,k=ix
        return y+(i*x+j*z+k*u if layer==1 else i*z+j*x+k*w)
    n,L=ix
    return n*x+L*w if layer==1 else 2*y+n*z+L*u


def moments(index,sign):
    alpha,rho,p,q,a,_=[variable(i) for i in range(6)];als=alpha-sign*p;rhs=rho+sign*q;size=p+q
    V,hard,soft=normalized_data(index,sign);x,y,z,u,w=V
    diagonal=2*q*alpha*x*x+2*p*(1-rho)*y*y+2*p*rho*(y+z)**2+q*als*u*u+p*rhs*w*w
    sums=[];annihilations=[]
    for layer,cells in ((1,hard),(2,soft)):
        sums.append(sum((mass*cell_sum(layer,kind,ix,V)**2 for kind,ix,mass,_ in cells),Poly(0)))
        for direction in range(1 if layer==1 else 2):
            variation=sum(((free if layer==1 else free[direction])*cell_sum(layer,kind,ix,V)**2 for kind,ix,_,free in cells),Poly(0))
            assert not variation.terms,(index,sign,layer,direction)
            annihilations.append([layer,direction])
    U=q*alpha*x+p*y+p*rho*z-q*als*u-p*rhs*w
    W=-2*alpha*x+2*y+2*rho*z-als*u+rhs*w
    A=27*size*diagonal-3*size*((2*q-p)*sums[0]+(2*p-q)*sums[1])-18*U*U-2*size*size*W*W
    charge=(6*q*alpha*(1-alpha)+2*sign*p*q*alpha,-2*sign*p*q,
            6*p*rho*(1-rho)-2*sign*p*q*rho,q*als*(3*(1-alpha)+sign*p),p*rhs*(3*(1-rho)-sign*q))
    B=sum((v*c for v,c in zip(V,charge)),Poly(0));G=2*B.derivative(4)*A-B*A.derivative(4)
    return {'A':A,'B':B,'G':G,'V':V,'annihilated':annihilations}
