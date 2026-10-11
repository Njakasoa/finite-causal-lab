"""Bounded discovery scan of canonical 2+2 profiles, explicitly non-exhaustive in kernels."""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import time,signal,json
from experiments.round57_search.general_optimize import optimize
HERE=Path(__file__).resolve().parent

def main():
 signal.alarm(540);started=time.monotonic();results=[];seen=set();candidates=[]
 for m in range(7,41):
  for r in range(1,m):
   l=m-r;k=4*r//m;h=4*r-k*m;D=m-h
   if k not in(1,2) or not h:continue
   period=lcm(4*l//gcd((4-k)*D,4*l),4*r//gcd(k*D,4*r))
   for q in range(period):
    aq=D*q+r*(k-3);fl=F((4-k)*aq,4*l)%1;fh=F(k*aq,4*r)%1;J=4*r*fh;K=l*fl+r*fh
    if J.denominator!=1 or J%4!=2:continue
    a=int(J//4);b=int(K)-a;n=[l-b,b,r-a,a,l-b+1,b-1,r-a-1,a+1]
    if min(n)<=0:continue
    key=(l,r,fl,fh)
    if key in seen:continue
    seen.add(key)
    try:
     d=optimize(l,r,q,iteration_limit=1000,time_limit=8)
     summary={x:d[x] for x in ('profile','iterations','duality_gap','energy','scalar_relative_residual','elapsed_seconds')}
     if d['scalar_relative_residual']>1e-5 and d['duality_gap']<1e-6:
      name=f'nonscalar_{len(candidates):03d}.json';(HERE/name).write_text(json.dumps(d,indent=2)+'\n');candidates.append(name);summary['candidate_file']=name
    except Exception as e:summary=dict(profile=dict(l=l,r=r,q=q),error=repr(e))
    results.append(summary)
    if len(candidates)>=8 or len(results)>=160 or time.monotonic()-started>480:
     out=dict(status='BOUNDED_FLOAT_SCAN',max_m=40,profile_limit=160,actual_profiles=len(results),nonscalar_candidates=candidates,results=results,elapsed_seconds=time.monotonic()-started);(HERE/'scan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='results'}));return
 out=dict(status='BOUNDED_FLOAT_SCAN',actual_profiles=len(results),nonscalar_candidates=candidates,results=results,elapsed_seconds=time.monotonic()-started);(HERE/'scan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
