"""Necessary polynomial inequalities; no discovery algorithm in this module."""
from experiments.round62_pure_cube.universal_polynomial import variable
from .model import reconstruct

def sources(index,sign,eh,lh,order,exact_co=False,a_low_co=False):
 model=reconstruct(index,sign,eh,lh,order)
 alpha,rho,p,q,a,t=map(variable,range(6));S=p+q;C=model['C_t'];R=model['R_t']
 inequalities=[row['reduced_numerator']for row in model['mass_numerators']]+[R,model['scale_bounds']['X'],model['scale_bounds']['w']]
 names=[f"mass{row['layer']}:{row['kind']}{row['cell']}"for row in model['mass_numerators']]+['R','X<=1/2','w<=1/2']
 low=S*C*(4*a*(p+q)+2*(2*q-p))-q*R
 high=S*C*(6*p*t+3*p-2*a*(2*p-q))-p*R if index in(54,55)else S*C*(6*p*t+(2*(p+q)if order>0 and(eh,lh)!=(1,1)else 3*p))-p*R
 inequalities.extend((low,high));names.extend(('CO_S_low','CO_S_high'))
 if(eh,lh)==(1,0):inequalities.append(1+a-a*a-t);names.append('weak_exposure_t<=1+d')
 if exact_co:
  rhs=rho+sign*q
  E=1-rhs if index in(54,114)else rhs
  D=(1-a)*alpha if index==54 else(1-a)*(1-alpha)if index==55 else alpha if index==114 else a*rhs+(1-a)*(1-alpha)
  above=order>0 and(eh,lh)!=(1,1)
  lower=2 if above else 1;upper=1 if above else 0
  nl=S*C*(6*p*t*E+lower*(2*q-p)*E+2*(2*p-q)*D)-p*E*R
  nu=p*E*R-S*C*(6*p*t*E+upper*(2*q-p)*E+2*(2*p-q)*D)
  inequalities.extend((nl,nu));names.extend(('CO_S_high_exact_soft_lower','CO_S_high_exact_soft_upper'))
 if a_low_co:
  rhs=rho+sign*q
  E=1-alpha if index in(54,114)else alpha
  D=a*(1-alpha)+t*rhs if index==54 else a*alpha+t*(1-rhs)if index==55 else t*rhs if index==114 else t*(1-rhs)+a*(alpha+rhs-1)
  inequalities.append(q*E*R-S*C*(6*q*E+(2*p-q)*D));names.append('CO_A_low_exact_soft_upper')
 return names,[model['angular'],model['radial']]+inequalities

