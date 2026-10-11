"""Bounded falsification search for a common-contrast CENTRAL saddle."""
from fractions import Fraction as F
from pathlib import Path
from math import lcm
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round38.common_contrasts import attempt

def parameters(strict=False,near_boundary=False):
 for m in range(17 if near_boundary else 7,81 if near_boundary else 51):
  for r in range(1,m):
   l=m-r;c=2*l-r;h=2*r-l
   if min(c,h)<=0:continue
   period=lcm(F(2*c,3*l).denominator,F(c,3*r).denominator)
   for q in range(period):
    f=F(2*(c*q-r),3*l)%1;g=F(c*q-r,3*r)%1
    if not((1<2*f+g<2 and 1<f+2*g<2) if strict else (1<=2*f+g<=2 and 1<=f+2*g<=2)):continue
    if near_boundary and m*min(2*f+g-1,f+2*g-1,2-2*f-g,2-f-2*g)>1:continue
    rg=r*g;frac=rg%1
    if not frac:continue
    s=1 if frac==F(1,3) else -1
    a=l*f+F(s,3);b=r*g-F(s,3)
    pop=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
    if min(pop)<=0:continue
    yield (m,3,r,q),dict(l=l,r=r,a=a,b=b,s=s,f=f,g=g,period=period)
if __name__=='__main__':
 signal.alarm(470);start=time.monotonic();rows=[];failure=None;max_cases=250
 hints=[(F(3,2),False),(F(2,3),False),(F(1),True),(F(3),False),(F(1,3),False),(F(5),False),(F(1,5),False),(F(1,2),True),(F(2),True),(F(1,4),True),(F(4),True)]
 for pars,meta in parameters(strict="--strict" in sys.argv,near_boundary="--near-boundary" in sys.argv):
  attempts=[];ok=None
  for ratio,restrict in hints:
   try:item=attempt(pars,ratio,restrict)
   except (ValueError,AssertionError,ArithmeticError)as exc:item=dict(status='not_certified',error=repr(exc),ratio=ratio,restrict_ratio=restrict)
   attempts.append(item)
   if item['status']=='certified_saddle':ok=item;break
  row=dict(parameters=pars,profile=meta,attempts=len(attempts),status='PASS' if ok else 'UNRESOLVED')
  if ok:row.update(energy=ok['certificate']['energy'],potential=ok['potential'],ratio_hint=ok['ratio'],restricted_hint=ok['restrict_ratio'])
  rows.append(row);print(pars,row['status'],len(attempts),flush=True)
  if not ok:failure=dict(profile=meta,parameters=pars,attempts=attempts);break
  if len(rows)>=max_cases or time.monotonic()-start>430:break
 out=dict(scope='bounded diagnostic, not a universal theorem; failed recovery is not by itself a counterexample',strict_central="--strict" in sys.argv,near_boundary="--near-boundary" in sys.argv,maximum_cases=max_cases,elapsed_seconds=time.monotonic()-start,rows=rows,failure=failure)
 Path(sys.argv[1]).write_text(json.dumps(out,default=str,indent=2,sort_keys=True)+'\n')
