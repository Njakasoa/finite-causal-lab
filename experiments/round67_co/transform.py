"""Necessary exact CO interval, with denominators cleared by (6q)^2."""
from fractions import Fraction as F
from experiments.round62_pure_cube.universal_polynomial import Poly,variable

def clear_co(poly,power=2):
 """Return (6q)^power P(t=T/(6q)), a=(1+tau)/2.

 t in[1/2,(2a(p+q)+2q-p)/(3q)] for q>0 is parameterised by v in[0,1].
 power is one or two and at least the t-degree of the input polynomial.
 """
 alpha,rho,p,q,a,v=map(variable,range(6))
 denominator=6*q
 numerator=3*q+((4*a-2)*p+(4*a+1)*q)*v
 assert power in(1,2)and all(k[5]<=power for k in poly.terms)
 out=Poly(0)
 for exponent in range(power+1):
  group=Poly({k[:5]+(0,):c for k,c in poly.terms.items()if k[5]==exponent})
  out+=group*numerator**exponent*denominator**(power-exponent)
 return out.substitute([variable(i)if i!=4 else(1+a)*F(1,2)for i in range(6)])
