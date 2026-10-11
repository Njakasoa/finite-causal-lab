"""Audit Claude R1/R2 identities using exact polynomial arithmetic, no samples."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util,json,signal
SOURCE=Path(__file__).resolve().parents[1]/'round37_feasibility/check.py'
spec=importlib.util.spec_from_file_location('rf37_polynomial',SOURCE)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
Poly=module.Poly

def verify():
 l,r,f,g=[Poly.variable(i) for i in range(4)]
 m=l+r;c=2*l-r;h=2*r-l;omega=9*l*r-m*m;d=g-f
 K=l*f+r*g;A=2*m-3*K;B=3*l*r-m*(r*f+l*g)
 D=3*l*r*A*B-2*m**3;P=m*K+3*l*r-m*m
 checked=[]
 def same(name,left,right):
  assert left.data==right.data,name
  checked.append(name)
 same('type_product',c*h,9*l*r-2*m*m)
 same('projection_factor',B-m*m*(1-f-g),P)
 for s in (-1,1):
  N1=6*s*l*r*d*P;N2=m*d*(3*l*r*A*(1-f-g)-2*m)
  X=2*(1-f)*D+N1-2*r*N2
  Z=2*(1-g)*D+N1+2*l*N2
  U=2*(1-f)*D-2*N1-2*r*N2
  Wgap=2*(1-g)*D-2*N1+2*l*N2
  same(f'e_low_{s}',X-U,3*N1)
  same(f'e_high_{s}',Z-Wgap,3*N1)
  same(f'x_minus_z_{s}',X-Z,6*l*r*A*d*P)
  # Y numerator over 4lrD, derived directly from population fractions.
  Y=(-l*r*f-F(s,3)*r)*X+(l*r*g-F(s,3)*l)*Z+(l*r*f-F(2*s,3)*r)*U+(-l*r*g-F(2*s,3)*l)*Wgap
  Yalt=-s*(r*X+l*Z)+3*N1*(l*r*d+F(2*s,3)*m)
  same(f'Y0_{s}',Y,Yalt)
  W=c*h*(m+s*(l-r)*A)+3*s*omega*l*r*d
  lhs=omega*Y+12*s*m*l*r*D
  rhs=s*m*m*(c*X+h*Z)-6*s*l*r*D*(c*(1-2*f-g)+h*(1-f-2*g))+6*l*r*d*P*W
  same(f'central_residual_{s}',lhs,rhs)
 return dict(status='PASS',polynomial_identities=checked,variables=['l','r','f','g'],signs=[-1,1],scope='Claude R1 and central R2 algebra only; no new universal inequality or numerical grid')
if __name__=='__main__':
 signal.alarm(470);print(json.dumps(verify(),indent=2,sort_keys=True))
