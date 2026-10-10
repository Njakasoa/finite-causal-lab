"""Arithmetic-only bounded selection, no optimization on kernels."""
from fractions import Fraction as F
from math import lcm,gcd
from pathlib import Path
import json,sys,signal

def frac(x):return x-x.numerator//x.denominator

def scan():
 out=[]
 for T in range(3,17):
  for m in range(3,49):
   for r in range(1,m):
    l=m-r;k=T*r//m;h=T*r%m
    if not h or not k or k==T-1:continue
    ul=F((T-k)*(m-h),T*l);uh=F(k*(m-h),T*r);P=lcm(ul.denominator,uh.denominator)
    # Equal fractions iff h*a/(T*l*r) is integer; solve the linear congruence.
    A=h*(m-h);B=-h*r*(k+1-T);M=T*l*r;g=gcd(A,M)
    if B%g:continue
    modulus=M//g;q0=(B//g)*pow(A//g,-1,modulus)%modulus
    for q in range(q0,P,modulus):
     a=(m-h)*q+r*(k+1-T);fl=frac(F((T-k)*a,T*l));fh=frac(F(k*a,T*r))
     if fl!=fh or not fl or (T*fl).denominator!=1 or (r*fl).denominator==1:continue
     assert (m*fl).denominator==1
     out.append(dict(m=m,T=T,r=r,q=q,period=P,f=str(fl),rf=str(r*fl),lf=str(l*fl),smallest_category_mean=str(min(r*fl,r*(1-fl),l*fl,l*(1-fl)))))
 return dict(scope=dict(m=[3,48],T=[3,16],type='arithmetic_only_no_kernel_optimization'),cases=out)
if __name__=='__main__':signal.alarm(480);Path(sys.argv[1]).write_text(json.dumps(scan(),indent=2,sort_keys=True)+'\n')
