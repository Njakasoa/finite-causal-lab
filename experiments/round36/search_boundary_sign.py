"""Bounded counterexample search to a boundary-sign conjecture, not a proof."""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json,signal,time
from outer_candidate import matrix,solve
HERE=Path(__file__).resolve().parent

def congruence(A,B,N):
    g=gcd(A,N)
    if B%g:return None
    n=N//g
    return (B//g*pow(A//g,-1,n))%n,n

def cp(l,r,a,b,s):
    c=2*l-r
    first=congruence(2*c,3*a-s+2*r,3*l);second=congruence(c,3*b+s+r,3*r)
    if first is None or second is None:return None
    x,n=first;y,m=second;g=gcd(n,m)
    if (y-x)%g:return None
    k=((y-x)//g*pow(n//g,-1,m//g))%(m//g)
    return (x+n*k)%lcm(n,m),lcm(n,m)

def run():
    started=time.monotonic();count=0;singular=0;minimum=None
    with (HERE/'boundary_search.jsonl').open('w')as out:
        for m in range(6,23):
            for r in range(m//3+1,(2*m-1)//3+1):
                l=m-r
                for s in (-1,1):
                    for a in range(1,l):
                        if not 0<a-s<l:continue
                        for b in range(1,r):
                            if not 0<b+s<r:continue
                            f=F(3*a-s,3*l);g=F(3*b+s,3*r)
                            if 2*f+g>1 or f+2*g>1:continue
                            alpha=F(a,l);rho=F(b,r);als=F(a-s,l);rhs=F(b+s,r)
                            lo=max(F(0),2-2*rho-2*als);hi=min(4*alpha,2-2*rho,2-2*als)
                            if lo>=hi:continue
                            taup=max(F(0),4*rho+als-1)
                            if 2*alpha+taup+2*rhs>2:continue
                            residue=cp(l,r,a,b,s)
                            if residue is None:continue
                            M,v,cells=matrix(lo,(l,r,a,b,s))
                            try:p=solve(M,v)
                            except StopIteration:
                                singular+=1;continue
                            x,y,z,u,w=p;phi=x*y+z*u
                            count+=1
                            row=dict(parameters=[l,r,a,b,s],q_class=list(residue),interval=[str(lo),str(hi)],phi=str(phi),potential=list(map(str,p)))
                            out.write(json.dumps(row,sort_keys=True)+'\n');out.flush()
                            if minimum is None or phi<minimum[0]:minimum=phi,row
                            if phi<0:
                                return dict(status='counterexample_found',tested=count,singular_skipped=singular,result=row,seconds=time.monotonic()-started)
                            if time.monotonic()-started>440:
                                return dict(status='bounded_time_stop',tested=count,singular_skipped=singular,minimum=minimum[1],seconds=time.monotonic()-started)
    return dict(status='bounded_search_exhausted',tested=count,singular_skipped=singular,minimum=minimum[1]if minimum else None,seconds=time.monotonic()-started,max_m=22)
if __name__=='__main__':
    signal.alarm(470)
    result=run();(HERE/'boundary_search_summary.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2))
