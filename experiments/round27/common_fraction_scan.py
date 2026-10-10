"""Arithmetic diagnostic of equal fractions outside the scalar-equality theorem."""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json,signal,sys,time

def scan():
 start=time.monotonic();count=0;outside=[]
 for T in range(3,17):
  for m in range(3,49):
   for r in range(1,m):
    l=m-r;k,h=divmod(T*r,m)
    if not h or not k or k==T-1:continue
    ul=F((T-k)*(m-h),T*l);uh=F(k*(m-h),T*r);P=lcm(ul.denominator,uh.denominator)
    A=h*(m-h);B=-h*r*(k+1-T);M=T*l*r;g=gcd(A,M)
    if B%g:continue
    modulus=M//g;q0=(B//g)*pow(A//g,-1,modulus)%modulus
    for q in range(q0,P,modulus):
     a=(m-h)*q+r*(k+1-T);f=F((T-k)*a,T*l)%1
     assert f==F(k*a,T*r)%1
     if not f:continue
     count+=1
     if (T*f).denominator!=1:outside.append(dict(m=m,T=T,r=r,q=q,period=P,f=str(f)))
 return dict(equal_nonzero_classes=count,nonintegral_Tf=outside,scope=dict(m_max=48,T_max=16),seconds=time.monotonic()-start)
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(scan(),indent=2,sort_keys=True)+'\n')
