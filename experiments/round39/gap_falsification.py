"""Bounded exact falsification of the proposed U-X sign; never a proof by scan."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json,signal,sys,time
from reference_reduction import run,p
from reference_roots import price_bounds

def main(limit=500):
 start=time.monotonic();profiles=phases=0;failure=None
 for m in range(7,41):
  for l in range(3,m-2):
   r=m-l
   if 2*l<=r or 2*r<=l:continue
   for s in (-1,1):
    for a in range(1,l):
     for b in range(1,r):
      if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
      al,ro,als=F(a,l),F(b,r),F(a-s,l);f,g=F(3*a-s,3*l),F(3*b+s,3*r);mu1=2*f+g
      if max(F(0),2*ro+2*als-2,3*mu1-4)>min(2*ro,2*als,3*mu1-3):continue
      profiles+=1;pars=(l,r,a,b,s)
      for index,row in enumerate(run(pars)['rows']):
       if row['status']!='rational_affine_representative' or min(row['weights'])<0:continue
       phases+=1;red=row['reduction'];q=p.add(red['U_numerator'],p.scale(red['X_numerator'],-1));degree=len(q)-1
       bern=[sum(q[j]*F(comb(i,j),comb(degree,j))for j in range(i+1))for i in range(degree+1)]
       if min(bern)>=0:continue
       for lam in (F(i,16)for i in range(1,16)):
        det=p.evaluate(red['D'],lam);xn=p.evaluate(red['X_numerator'],lam);un=p.evaluate(red['U_numerator'],lam)
        if det<=0 or xn<=0 or un<=0 or un>=xn:continue
        nu=un/xn;price=price_bounds(row['words'],lam,nu)
        if price[0]>price[1]:continue
        failure=dict(parameters=pars,phase=index,lambda_value=lam,nu_value=nu,x_value=xn/det,gap_value=(un-xn)/det,price_bounds=price,soft_weights=row['weights'],words=row['words'],gap_polynomial=q,bernstein=bern,scope='counterexample to a preliminary gap sign on margin/phase domain; not full stationarity or global saddle')
        return dict(status='FALSIFIED_PRELIMINARY_GAP_SIGN',profiles=profiles,phases=phases,failure=failure,elapsed_seconds=time.monotonic()-start)
      if profiles>=limit or time.monotonic()-start>420:return dict(status='NO_COUNTEREXAMPLE_IN_BOUNDED_DIAGNOSTIC',profiles=profiles,phases=phases,failure=None,elapsed_seconds=time.monotonic()-start)
 return dict(status='EXHAUSTED_SPECIFIED_FINITE_RANGE_ONLY',profiles=profiles,phases=phases,failure=failure,elapsed_seconds=time.monotonic()-start)
if __name__=='__main__':
 signal.alarm(470);doc=main();Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in doc.items()if k!='failure'},indent=2))
