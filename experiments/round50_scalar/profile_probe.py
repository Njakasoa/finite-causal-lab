"""Bounded exact diagnostic on collision low profiles, not a universal proof."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json,time,signal
from scalar_model import source,evaluate

def main():
 signal.alarm(540);start=time.monotonic();models={s:source(s) for s in (-1,1)};tested=0;failed=[];best=None
 for l in range(3,19):
  for r in range(3,19):
   if not l<2*r or not r<2*l:continue
   for s in (-1,1):
    for a in range(1,l):
     for b in range(1,r):
      if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
      al,rho,als,rs=F(a,l),F(b,r),F(a-s,l),F(b+s,r)
      if al+rs>1:continue
      v0=6*al+3*rho-F(2*s,l)+F(s,r)-3
      if max(F(0),2*rho+2*als-2,v0-1)>min(2*rho,2*als,v0):continue
      v2=4*rho+als-3
      if max(F(0),v2-als)>min(1-als,v2):continue
      tested+=1;C=models[s]['C'];point=(al,rho,F(1,l),F(1,r));powers=[sum(c*__import__('functools').reduce(lambda x,t:x*t,(z**k for z,k in zip(point,key[:4])),F(1)) for key,c in C.items() if key[4]==j) for j in range(5)]
      bern=[sum(powers[j]*F(comb(i,j),comb(4,j)) for j in range(i+1)) for i in range(5)]
      if min(bern)<=0:failed.append(dict(parameters=[l,r,a,b,s],C=list(map(str,powers)),bernstein=list(map(str,bern))))
      if best is None or min(bern)<best[0]:best=(min(bern),[l,r,a,b,s])
 result=dict(scope='Bounded diagnostic only, l,r in3..18; feasibility of exact hard and soft mass intervals; pure critical Bernstein on lambda[0,1].',tested=tested,failed_count=len(failed),failures=failed[:20],best=None if best is None else [str(best[0]),best[1]],elapsed_seconds=time.monotonic()-start)
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
