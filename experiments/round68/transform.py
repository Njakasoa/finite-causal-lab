"""Exact necessary t intervals, with positive denominators cleared."""
from fractions import Fraction as F
from experiments.round62_pure_cube.universal_polynomial import Poly,variable

def interval(index,eh,lh,order):
 alpha,rho,p,q,a,v=map(variable,range(6))
 if index in(54,55):return Poly(1),Poly(F(1,2))+(F(1,2)-a+a*a)*v,'1/2','1-a+a^2'
 if(eh,lh)==(1,1):
  return 6*q,3*q+((4*a-2)*p+(4*a+1)*q)*v,'1/2','CO_upper'
 if order>0:
  return 6*q,6*q+(4*a-2)*(p+q)*v,'1','CO_upper'
 if lh:return Poly(1),1-a+a*a+(a-a*a)*v,'1-a+a^2','1'
 return Poly(1),Poly(F(1,2))+F(1,2)*v,'1/2','1'

def clear(poly,index,eh,lh,order):
 denominator,numerator,low,up=interval(index,eh,lh,order)
 assert all(k[5]<=1 for k in poly.terms)
 constant=Poly({k[:5]+(0,):c for k,c in poly.terms.items()if k[5]==0})
 linear=Poly({k[:5]+(0,):c for k,c in poly.terms.items()if k[5]==1})
 out=denominator*constant+numerator*linear
 return out.substitute([variable(i)if i!=4 else(1+variable(4))*F(1,2)for i in range(6)])
