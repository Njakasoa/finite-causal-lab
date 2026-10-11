"""Bounded float search beyond T7. Absence of candidates is not a theorem."""
from fractions import Fraction as F
from pathlib import Path
import json,random,signal,time
from experiments.round58_search.precise_optimize import optimize
HERE=Path(__file__).resolve().parent

def main():
    signal.alarm(540)
    rng=random.Random(61001);start=time.monotonic();pool=[];seen=set()
    for attempt in range(10000):
        T=rng.choice((8,9,10));m=rng.randrange(12,49);r=rng.randrange(3,m-2);l=m-r
        k=T*r//m;h=T*r-k*m
        if not(1<=k<T-1 and h):continue
        q=rng.randrange(10000);a=(m-h)*q+r*(k+1-T)
        fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1
        J=T*r*fh;K=l*fl+r*fh;e=int(J%T)
        if not(1<e<T-1):continue
        aa=int(J//T);b=int(K)-aa;n=[l-b,b,r-aa,aa,l-b+1,b-1,r-aa-1,aa+1]
        if min(n)<=0:continue
        key=(T,l,r,fl,fh)
        if key in seen:continue
        seen.add(key);pool.append((T,l,r,q))
        if len(pool)==100:break
    rows=[]
    for i,(T,l,r,q) in enumerate(pool):
        try:
            d=optimize(l=l,r=r,q=q,T=T,iteration_limit=1800,time_limit=12)
            h=d['potential'];x=h[1]-h[0];z=h[3]-h[2];u=h[5]-h[4];w=h[7]-h[6];y=h[2]-h[0]-h[6]+h[4]
            d.update(unmarked_alignment=y,marked_alignment=y-x+u+z-w)
            name=f'profile_{i:03d}.json';(HERE/name).write_text(json.dumps(d,indent=2)+'\n')
            row={k:d[k] for k in ('profile','energy','duality_gap','elapsed_seconds','scalar_relative_residual','unmarked_alignment','marked_alignment')};row['artifact']=name
        except Exception as exc:row={'T':T,'l':l,'r':r,'q':q,'error':repr(exc)}
        rows.append(row)
        (HERE/'scan.json').write_text(json.dumps({'status':'FLOAT_SEARCH_ONLY','seed':61001,'pool':len(pool),'profiles':len(rows),'results':rows,'elapsed_seconds':time.monotonic()-start},indent=2)+'\n')
        if len(rows)>=20 or time.monotonic()-start>240:break
    print(json.dumps({'profiles':len(rows),'errors':sum('error' in r for r in rows),'elapsed_seconds':time.monotonic()-start}))
if __name__=='__main__':main()
