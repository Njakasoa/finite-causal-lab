"""Bounded exact probes for a polynomial combination with the ST constraint."""
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import json,signal
import model
signal.alarm(570)
started=monotonic();lower=(F(0),None);upper=(None,None);count=0;failures=[]
for l,r in [(15,15),(30,30),(300,300),(10000,10000),(15,24),(24,15),(300,590),(590,300)]:
 for s in [-1,1]:
  for ff in range(1,16):
   for dd in range(1,12):
    f,d=F(ff,20),F(dd,20);g=1-d;a=l*f+F(s,3);b=r*g-F(s,3)
    if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
    doc=model.restrict(l,r,a,b,s)
    if not model.support_possible(doc):continue
    for step in range(21):
     lo=F(l+r,4*l+r);z=lo+(1-lo)*F(step,20)
     A=model.evaluate(doc['A'],z);B=model.evaluate(doc['B'],z);C=model.evaluate(doc['C'],z)
     D=2*z+F(2*l-r,3*l)*(1-z);Q=2*D*B-A
     W=B*(1-z)*Q;point=[l,r,s,str(f),str(g),str(z)]
     count+=1
     if W<0 and C<0 and C/W>lower[0]:lower=(C/W,point)
     if W>0 and (upper[0] is None or C/W<upper[0]):upper=(C/W,point)
     if C<=0 and Q>=0:failures.append(point)
result={'status':'BOUNDED_DIAGNOSTIC','probes':count,'lower': [str(lower[0]),lower[1]],'upper':[str(upper[0]),upper[1]],'nonpositive_C_with_Q_nonnegative':failures,'elapsed_seconds':monotonic()-started}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
