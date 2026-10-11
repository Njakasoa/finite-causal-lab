"""Aggregated relaxation candidate, NOT the exact common-mode restriction.

The m22 control proves loss of group-margin lifting; see notes.md."""
from fractions import Fraction as F

def candidate(l,r,a,b,s):
 l,r,a,b,s=map(F,(l,r,a,b,s));m=l+r;c=2*l-r;h=2*r-l
 f=(a-s/3)/l;g=(b+s/3)/r
 assert 1<=2*f+g<=2 and 1<=f+2*g<=2
 bx=3*l*f*(1-f);bz=3*r*g*(1-g)
 def quadratic(x,z):
  if x>=z:
   q1=x*z*(2*f+g-1) if 2*f<=1 else x*x*(2*f-1)+x*z*g
   q2=z*z*(f+2*g-1) if f+g<=1 else z*z*(1-f)+2*x*z*(f+g-1)
  else:
   q2=x*z*(f+2*g-1) if 2*g<=1 else z*z*(2*g-1)+x*z*f
   q1=x*x*(2*f+g-1) if f+g<=1 else x*x*(1-g)+2*x*z*(f+g-1)
  return 6*l*f*x*x+6*r*g*z*z-2*(c*q1+h*q2)-2*(x-z)**2/m-2*m*(f*x-g*z)**2
 candidates=[]
 for greater in (True,False):
  # Recover one polynomial using three strictly interior points of the cone.
  points=[(F(2),F(1)),(F(3),F(1)),(F(4),F(1))] if greater else [(F(1),F(2)),(F(1),F(3)),(F(1),F(4))]
  vals=[quadratic(x,z) for x,z in points]
  qa=(vals[2]-2*vals[1]+vals[0])/2
  qab=(vals[1]-vals[0]-5*qa)/2
  qb=vals[0]-4*qa-4*qab
  if not greater:qa,qb=qb,qa
  det=qa*qb-qab*qab
  if det<=0:continue
  x=(qb*bx-qab*bz)/det;z=(qa*bz-qab*bx)/det
  if x>=0 and z>=0 and ((x>=z) if greater else (x<=z)):
   assert quadratic(x,z)==bx*x+bz*z
   candidates.append((bx*x+bz*z,x,z,'low_larger' if greater else 'high_larger'))
 scalar=(bx+bz)/quadratic(F(1),F(1))
 candidates.append(((bx+bz)*scalar,scalar,scalar,'equal'))
 energy,x,z,region=max(candidates)
 y=F(0);u=x;w=z
 P=l*r*(-a*x/l+b*z/r+(a-s)*u/l-(b+s)*w/r)/(3*m)
 A0=-(P+a*x)/l;H0=(P-b*z)/r;S0=(2*P-(a-s)*u)/l;R0=(-2*P-(b+s)*w)/r
 potential=[A0,A0+x,H0,H0+z,S0,S0+u,R0,R0+w]
 return dict(energy=energy,potential=potential,x=x,z=z,region=region,f=f,g=g)
