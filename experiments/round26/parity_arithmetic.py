"""Bounded arithmetic discovery only; not the universal proof EF."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json,signal,sys

def scan():
 checked=0;failures=[];minimum=None
 for m in range(3,41):
  for T in range(3,25):
   D=gcd(m,T)
   for r in range(1,m):
    l=m-r;k,h=divmod(T*r,m)
    if not h or not 1<=k<=T-2:continue
    for s in range(1,D):
     f=F(s,D);eta=r*f%1
     if not eta:continue
     a=int(r*f);b=int(l*f)
     for j in (k,k+1):
      even=F(j,r)*(a*(1-eta)+(r-a-1)*eta)+F(T-j,l)*(b*eta+(l-b-1)*(1-eta))
      case=[m,T,r,str(f),j];checked+=1
      if minimum is None or even<minimum[0]:minimum=(even,case)
      if min(even,T-even)<=1:failures.append(case)
 return dict(T_max=24,m_max=40,checked=checked,failures=failures,minimum_even_mass=[str(minimum[0]),minimum[1]],scope='arithmetic scalar inequality only, no kernel optimization')
if __name__=='__main__':
 signal.alarm(480);Path(sys.argv[1]).write_text(json.dumps(scan(),indent=2,sort_keys=True)+'\n')
