"""Exact symbolic audit of selected Claude51 identities; no imported exclusion."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,time,signal
HERE=Path(__file__).resolve().parent
# Polynomials in x,y,z,u,w. Rational profile coefficients; identities for every
# profile follow the displayed derivations in the audit, not a finite sample.
ZERO=(0,)*5

def c(v):return {ZERO:F(v)}if v else{}
def var(i):t=[0]*5;t[i]=1;return{tuple(t):F(1)}
def add(*ps):
 out={}
 for p in ps:
  for k,v in p.items():out[k]=out.get(k,F(0))+v
 return{k:v for k,v in out.items()if v}
def scale(p,v):return{k:x*v for k,x in p.items()if x*v}
def mul(*ps):
 out=c(1)
 for p in ps:
  n={}
  for k,v in out.items():
   for kk,vv in p.items():q=tuple(x+y for x,y in zip(k,kk));n[q]=n.get(q,F(0))+v*vv
  out={k:v for k,v in n.items()if v}
 return out

def audit():
 x,y,z,u,w=vs=[var(i)for i in range(5)];n=0
 # Hard direction D and equation numerator. Orthogonality multiplied by x.
 for eh,lh in product((0,1),repeat=2):
  D=[[0]*5 for _ in range(5)];D[0][0]=-2*eh
  for i,j,v in ((0,1,1),(2,3,1),(0,4,-lh)):D[i][j]=D[j][i]=v
  dv=[add(*(scale(vs[j],D[i][j])for j in range(5)))for i in range(5)]
  phi=add(mul(x,y),scale(mul(x,x),-eh),scale(mul(x,w),-lh),mul(z,u))
  assert add(*(mul(vs[i],dv[i])for i in range(5)))==scale(phi,2);n+=1
  qs=[({},u,scale(x,-1),{},{}),({},z,{},scale(x,-1),{}),({},c(lh),{},{},c(1)),(mul(x,x),add(scale(mul(x,x),eh),mul(z,u)),{},{},{})]
  for j,q in enumerate(qs):
   dot=add(*(mul(q[i],dv[i])for i in range(5)))
   assert dot==({}if j<3 else mul(x,phi));n+=1
 # Hard cube reduced slacks, without any numerical potential.
 for i,j,k in product((0,1),repeat=3):
  cost=add(scale(mul(x,z),i*j),scale(mul(x,u),i*k),scale(mul(z,u),j*k));dual=scale(mul(z,u),i+j+k-1)
  expected={(0,0,0):mul(z,u),(1,1,0):mul(z,add(x,scale(u,-1))),(1,0,1):mul(u,add(x,scale(z,-1))),(1,1,1):add(mul(x,add(z,u)),scale(mul(z,u),-1))}.get((i,j,k),{})
  assert add(cost,scale(dual,-1))==expected;n+=1
 # Universal mu coefficient identity for covariance1, formal rho,alphaS treated
 # through all monomial coefficients in theta,rho,alphaS by rational interpolation.
 # Report as separate finite regression; do not count as universal proof.
 profiles=[]
 for l,r,a,b,s in ((5,8,3,1,1),(6,6,2,3,-1),(8,7,2,4,-1)):
  ac,bc=a-s,b+s;T=l+r;t1,t2=F(2*l-r,3),F(2*r-l,3)
  U=(a,r,b,-ac,-bc);V=(-2*r*a,2*r*l,2*l*b,-r*ac,l*bc)
  base=[[F(0)for _ in range(5)]for _ in range(5)]
  # Independent count constraints imply these fixed unprojected entries.
  physical={(1,1):F(6*r)-2*t1-6*t2,(3,3):F(2*ac),(4,4):F(2*bc),(1,3):F(-2*ac*T,3*l),(1,4):F(-2*bc*(2*r-l),3*r),(3,4):F(0)}
  expected={(1,1):F(8*r+2*l,3)-F(2*r*r,T)-F(8*T,9),(3,3):ac*(2-F(2*ac,T)-F(2*T*ac,9*l*l)),(4,4):bc*(2-F(2*bc,T)-F(2*T*bc,9*r*r)),(1,3):ac*(-F(2*T,3*l)+F(2*r,T)+F(4*T,9*l)),(1,4):bc*(-F(2*(2*r-l),3*r)+F(2*r,T)-F(4*T,9*r)),(3,4):-F(2*ac*bc,T)+F(2*T*ac*bc,9*l*r)}
  for (i,j),v in physical.items():assert v-F(2,T)*U[i]*U[j]-F(2*T,9*l*l*r*r)*V[i]*V[j]==expected[i,j]
  assert expected[3,3]>F(ac,3)
  profiles.append([l,r,a,b,s])
 return dict(universal_polynomial_identities=n,fixed_block_regression_entries=18,profiles=profiles,detected_error='Claim that the second tight hard pair at w=x is necessarily unusable contradicts the exact insertion lemma SP51.',status='PASS_SELECTED_IDENTITIES',scope='Polynomial direction/slack identities are universal; fixed-block entries checked on three profiles with general derivation in audit. No universal exclusion imported.')
if __name__=='__main__':
 signal.alarm(90);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'claude_verification.json');args=p.parse_args();d=audit();d['elapsed_seconds']=time.monotonic()-start;args.output.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
