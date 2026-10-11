"""Bounded exact CP feasibility search for the fixed CR55 seven-column support."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm
import json,signal,time
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent

def elimination(columns):
 a=[[F(c[i]) for c in columns]+[F(i==j) for j in range(8)] for i in range(8)]
 piv=[]
 for j in range(len(columns)):
  p=next((i for i in range(len(piv),8) if a[i][j]),None)
  if p is None:continue
  r=len(piv);a[r],a[p]=a[p],a[r];z=a[r][j];a[r]=[v/z for v in a[r]]
  for i in range(8):
   if i!=r:
    z=a[i][j];a[i]=[v-z*w for v,w in zip(a[i],a[r])]
  piv.append(j)
 return a,piv

def solve(columns,margins,table,piv):
 values=[sum(row[7+j]*margins[j] for j in range(8)) for row in table]
 if any(values[len(piv):]):return None
 assert len(piv)==6
 free=next(j for j in range(7) if j not in piv)
 u=[F(0)]*7;d=[F(0)]*7;d[free]=1
 for i,j in enumerate(piv):u[j]=values[i];d[j]=-table[i][free]
 lower=max(-x/y for x,y in zip(u,d) if y>0)
 upper=min(-x/y for x,y in zip(u,d) if y<0)
 if any(y==0 and x<=0 for x,y in zip(u,d)) or lower>=upper:return None
 t=(lower+upper)/2;weights=[x+t*y for x,y in zip(u,d)]
 assert min(weights)>0
 assert all(sum(w*c[i] for w,c in zip(weights,columns))==margins[i] for i in range(8))
 return dict(weights=list(map(str,weights)),free_column=free,open_interval=list(map(str,(lower,upper))),direction=list(map(str,d)))

def main():
 signal.alarm(540);started=time.monotonic()
 columns=json.loads((ROOT/'experiments/round55_rank5/candidate.json').read_text())['columns']
 table,piv=elimination(columns);tested=0;profiles=0
 for m in range(5,61):
  for r in range(1,m):
   l=m-r;k=4*r//m;h=4*r-k*m;D=m-h
   if k not in(1,2) or h==0:continue
   period=lcm(4*l//gcd((4-k)*D,4*l),4*r//gcd(k*D,4*r))
   for q in range(period):
    tested+=1;aq=D*q+r*(k-3);dl=F((4-k)*aq,4*l);dh=F(k*aq,4*r)
    fl=dl-dl.numerator//dl.denominator;fh=dh-dh.numerator//dh.denominator
    K=l*fl+r*fh;J=4*r*fh
    assert K.denominator==J.denominator==1
    if J%4!=2:continue
    a=int(J//4);b=int(K)-a
    n=[l-b,b,r-a,a,l-b+1,b-1,r-a-1,a+1]
    if min(n)<=0:continue
    profiles+=1
    ul=F((4-k)*D,4*l);uh=F(k*D,4*r)
    if k==1:ul=1-ul;uh=1-uh
    margins=[2*pop*(uh if i%4>=2 else ul) for i,pop in enumerate(n)]
    solution=solve(columns,margins,table,piv)
    if solution:
     out=dict(status='FOUND_STRICTLY_POSITIVE_CP_MARGINS',scope='Only layer2 margins on the CR55 support, not energy stationarity or global optimality',max_m=60,tested_residues=tested,tested_positive_profiles=profiles,m=m,l=l,r=r,T=4,k=k,h=h,q_residue=q,q_period=period,fL=str(fl),fH=str(fh),K=int(K),J=int(J),populations=n,margins=list(map(str,margins)),solution=solution,elapsed_seconds=time.monotonic()-started)
     (HERE/'candidate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out));return
 out=dict(status='NO_STRICT_CP_MARGINS_WITHIN_BOUND',max_m=60,tested_residues=tested,tested_positive_profiles=profiles,elapsed_seconds=time.monotonic()-started)
 (HERE/'candidate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
