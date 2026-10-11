"""Bounded higher-horizon float discovery, never a proof of degree or optimality."""
from fractions import Fraction as F
from math import gcd,lcm,floor
from pathlib import Path
import random,json,time,signal
from experiments.round58_search.broad_optimize import optimize
HERE=Path(__file__).resolve().parent

def main():
 signal.alarm(540);start=time.monotonic();pool=[]
 for T in (4,5,6):
  for m in range(8,36):
   for r in range(1,m):
    l=m-r;k=T*r//m;h=T*r-k*m;D=m-h
    if not(1<=k<T-1 and h):continue
    period=lcm(T*l//gcd((T-k)*D,T*l),T*r//gcd(k*D,T*r))
    for q in range(period):
     aq=D*q+r*(k+1-T);fl=F((T-k)*aq,T*l)%1;fh=F(k*aq,T*r)%1;J=T*r*fh;K=l*fl+r*fh;e=int(J%T)
     if not 0<e<T:continue
     a=int(J//T);b=int(K)-a;n=[l-b,b,r-a,a,l-b+1,b-1,r-a-1,a+1]
     if min(n)<=0:continue
     mus=[(T-j)*fl+j*fh for j in (k,k+1)]
     # Cross an integer or approach a rare edge, where the scalar ansatz can fail.
     if floor(mus[0])==floor(mus[1]) and min(mus)>=1 and max(mus)<=T-1:continue
     pool.append((T,l,r,q,tuple(map(str,mus))))
 random.Random(58002).shuffle(pool);results=[];candidates=[]
 for T,l,r,q,mus in pool:
  try:
   d=optimize(l=l,r=r,q=q,T=T,iteration_limit=1800,time_limit=5)
   summary={k:d[k] for k in ('profile','iterations','duality_gap','energy','scalar_relative_residual','elapsed_seconds')};summary['layer_means']=mus
   hv=d['potential'];x=hv[1]-hv[0];z=hv[3]-hv[2];u=hv[5]-hv[4];w=hv[7]-hv[6];y=hv[2]-hv[0]-hv[6]+hv[4]
   summary['linear_relation_residuals']=[x-u,z-w,x-u-z+w,y]
   if min(abs(x-u),abs(z-w),abs(x-u-z+w))>1e-5 and d['duality_gap']<1e-6:
    name=f'nonlinear_candidate_{len(candidates):03d}.json';(HERE/name).write_text(json.dumps(d,indent=2)+'\n');candidates.append(name);summary['candidate_file']=name
  except Exception as exc:summary=dict(T=T,l=l,r=r,q=q,error=repr(exc))
  results.append(summary)
  if len(results)>=120 or len(candidates)>=5 or time.monotonic()-start>180:break
 out=dict(status='BOUNDED_FLOAT_DISCOVERY_ONLY',seed=58002,pool_size=len(pool),profiles=len(results),candidates=candidates,results=results,elapsed_seconds=time.monotonic()-start)
 (HERE/'broad_scan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
