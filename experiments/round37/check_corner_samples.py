"""Diagnostic cross-check of polynomial scaling against the full matrix."""
from fractions import Fraction as F
from pathlib import Path
import json,sys,signal
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round36'))
from v_projection import projected,check
from residual_identity import ey
HERE=Path(__file__).resolve().parent

def evaluate(poly,point):
 return sum(F(v)*__import__('math').prod(x**n for x,n in zip(point,k))for k,v in poly)
if __name__=='__main__':
 signal.alarm(470);polys=json.loads((HERE/'corner_polynomials.json').read_text());cases=[]
 for l,r in [(F(5),F(4)),(F(8),F(5)),(F(5),F(8)),(F(19,3),F(9,2)),(F(31,5),F(51,5)),(F(23),F(17))]:
  for triangle in range(2):
   for U,V in [(F(0),F(0)),(F(1),F(0)),(F(0),F(1)),(F(1,5),F(2,5))]:
    f0=5/(3*l);g0=4/(3*r)
    f=f0+V*(F(1,3)-f0);g=g0+V*(F(1,3)-g0)
    if triangle==0:f+=U*((1-g0)/2-f0)
    else:g+=U*((1-f0)/2-g0)
    pars=(l,r,l*f+F(1,3),r*g-F(1,3),F(1));m=l+r
    p,co=projected(pars);alpha=pars[2]/l;rho=pars[3]/r;als=(pars[2]-1)/l;rhs=(pars[3]+1)/r
    us1=[4*alpha,2-2*rho-2*als];ls1=[F(0),4*alpha+rhs-1];us2=[4*rho,2-2*alpha-2*rhs];ls2=[F(0),4*rho+als-1]
    audit=check(dict(parameters=pars,q_class='real diagnostic, not a CP assertion'))
    assert audit['y_equation_feasible']
    for row in polys:
     if row['triangle']!=triangle:continue
     if row['side']=='min':tau,tp=us1[row['i']],ls2[row['j']];sg=-1
     else:tau,tp=ls1[row['i']],us2[row['j']];sg=1
     actual=evaluate(row['power'],(l,r,U,V))*l**row['monomial_factor'][0]*r**row['monomial_factor'][1]
     expected=sg*24*l*r*(6*l*r)**4*co['D']*ey(pars,tau,tp)
     assert actual==expected,(l,r,triangle,row['side'],row['i'],row['j'],actual,expected)
     assert actual>=0
    cases.append(dict(l=str(l),r=str(r),triangle=triangle,U=str(U),V=str(V),residual_range=audit['residual_range']))
 out=dict(status='PASS',scope='finite normalization controls, not the universal positivity proof',cases=cases,polynomial_identities_checked=len(cases)*8)
 (Path(sys.argv[1])if len(sys.argv)>1 else HERE/'corner_sample_verification.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(out['status'],out['polynomial_identities_checked'])
