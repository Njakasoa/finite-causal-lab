"""Necessary nonnegative hard cube011 numerator at a stationary candidate."""
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round64_double.model import cell_sum
from .model import normalized_data,moments

def numerator(index,sign,eh=0,lh=0,order=-1):
 alpha,rho,p,q,a,t=map(variable,range(6));als=alpha-sign*p;rhs=rho+sign*q;size=p+q
 V,hard,soft=normalized_data(index,sign,eh,lh,order);x,y,z,u,w=V
 U=q*alpha*x+p*y+p*rho*z-q*als*u-p*rhs*w
 W=-2*alpha*x+2*y+2*rho*z-als*u+rhs*w
 row=54*size*q*alpha*x-18*U*q*alpha+4*size*size*W*alpha
 changes=[]
 for layer,cells in ((1,hard),(2,soft)):
  factor=-3*size*(2*q-p if layer==1 else 2*p-q);change=Poly(0)
  for kind,ix,mass,d in cells:
   coefficient=(ix[0]if layer==1 else ix[1])if kind=='cube'else(ix[0]if layer==1 else 0)
   value=cell_sum(layer,kind,ix,V)*coefficient
   row+=factor*mass*value;change+=factor*d*value
  changes.append(change)
 assert not (changes[0]-3*size*(2*q-p)*(eh+a*a-lh*t)).terms
 assert not changes[1].terms
 m=moments(index,sign,eh,lh,order)
 return m['A']*m['charge'][0]-m['B']*row
