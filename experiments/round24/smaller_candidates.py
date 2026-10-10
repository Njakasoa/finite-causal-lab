"""Bounded amplitude reduction; candidates only, not full optimality proofs."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,signal,sys

def build():
 def potential(a,b,c,v):
  H=144-18*v-v*v;p=(36*(a+b)-6*v*c)/H;d=2*F(a-b)/v;z=(72*c-9*v*c-3*v*(a+b))/H
  return (p+d)/2,(p-d)/2,z
 out=[]
 for a,b,c in combinations(range(1,15),3):
  def boundary(v):
   x,y,z=potential(a,b,c,v);return z*(x+y)-3*x*y
  if boundary(F(3))>0>boundary(F(4)):
   lo,hi=F(3),F(4)
   for _ in range(45):
    mid=(lo+hi)/2
    if boundary(mid)>0:lo=mid
    else:hi=mid
   x,y,z=potential(a,b,c,(lo+hi)/2)
   if 0<x<y<z:out.append(dict(amplitudes=[a,b,c],v=float((lo+hi)/2),h=list(map(float,(x,y,z)))))
 return dict(scope='bounded candidate discovery only; full dual and polynomial certificate not yet checked',amplitude_bound=14,first_candidates=sorted(out,key=lambda r:(max(r['amplitudes']),sum(r['amplitudes']),r['amplitudes']))[:12])
if __name__=='__main__':
 signal.alarm(480);Path(sys.argv[1]).write_text(json.dumps(build(),indent=2)+'\n')
