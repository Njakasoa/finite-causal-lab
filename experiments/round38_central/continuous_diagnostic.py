"""Finite rational probes of general CH Bernstein signs, no universal claim."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
from time import monotonic
import json,signal
from model import restrict,support_possible
signal.alarm(570)
started=monotonic();counts={};bad=[]
for size in (F(3),F(4),F(5),F(10),F(100),F(10**6)):
 for ratio in (F(1,2)+F(1,100),F(2,3),F(1),F(3,2),F(199,100)):
  l,r=size*ratio,size
  for s in (-1,0,1):
   for fi in range(1,20):
    for gi in range(1,20):
     f,g=F(fi,20),F(gi,20);a=l*f+F(s,3);b=r*g-F(s,3)
     if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
     doc=restrict(l,r,a,b,s)
     if not support_possible(doc):continue
     key=str((size,ratio,s));counts[key]=counts.get(key,0)+1
     C=doc['C'];d=len(C)-1
     coeff=[sum(C[j]*F(comb(i,j),comb(d,j)) for j in range(i+1)) for i in range(d+1)]
     if not all(v>0 for v in coeff):bad.append({'l':str(l),'r':str(r),'f':str(f),'g':str(g),'s':s,'coefficients':list(map(str,coeff))})
result={'status':'DIAGNOSTIC','scope':'finite rational probes only','counts':counts,'nonpositive_bernstein_cases':bad,'elapsed_seconds':monotonic()-started}
Path(__file__).with_name('continuous_diagnostic.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({'cases':sum(counts.values()),'bad':len(bad),'elapsed_seconds':result['elapsed_seconds']}))
