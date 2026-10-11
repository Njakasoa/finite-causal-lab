"""Bounded numeric search against the TWO alignment planes; no universal inference."""
from fractions import Fraction as F
from pathlib import Path
import json,random,time,signal
from experiments.round58_search.broad_optimize import optimize
HERE=Path(__file__).resolve().parent

def main():
 signal.alarm(540);start=time.monotonic();rng=random.Random(59002);pool=[];seen=set();attempts=0
 while len(pool)<500 and attempts<20000:
  attempts+=1;T=rng.choice((3,4,5,6,7));m=rng.randrange(8,56);r=rng.randrange(2,m-1);l=m-r;k=T*r//m;hh=T*r-k*m;D=m-hh
  if not(1<=k<T-1 and hh):continue
  q=rng.randrange(10000);a=D*q+r*(k+1-T);fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1;J=T*r*fh;K=l*fl+r*fh;e=int(J%T)
  if not e:continue
  aa=int(J//T);b=int(K)-aa;n=[l-b,b,r-aa,aa,l-b+1,b-1,r-aa-1,aa+1]
  if min(n)<=0:continue
  key=T,l,r,fl,fh
  if key in seen:continue
  seen.add(key);pool.append((T,l,r,q))
 results=[];candidates=[]
 for T,l,r,q in pool:
  try:
   d=optimize(l=l,r=r,q=q,T=T,iteration_limit=4000,time_limit=3)
   h=d['potential'];x=h[1]-h[0];z=h[3]-h[2];u=h[5]-h[4];w=h[7]-h[6];y=h[2]-h[0]-h[6]+h[4]
   row={k:d[k] for k in ('profile','energy','duality_gap','elapsed_seconds','iterations','scalar_relative_residual')};row.update(unmarked_alignment=y,marked_alignment=y-x+u+z-w)
   if min(abs(row['unmarked_alignment']),abs(row['marked_alignment']))>1e-5 and d['duality_gap']<1e-7:
    name=f'alignment_candidate_{len(candidates):03d}.json';(HERE/name).write_text(json.dumps(d,indent=2)+'\n');candidates.append(name);row['candidate_file']=name
  except Exception as exc:row=dict(T=T,l=l,r=r,q=q,error=repr(exc))
  results.append(row)
  if len(results)>=100 or len(candidates)>=3 or time.monotonic()-start>330:break
 out=dict(status='NUMERIC_ALIGNMENT_SEARCH_ONLY',seed=59002,sampled_attempts=attempts,pool=len(pool),profiles=len(results),candidates=candidates,results=results,elapsed_seconds=time.monotonic()-start)
 (HERE/'alignment_scan.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='results'}))
if __name__=='__main__':main()
