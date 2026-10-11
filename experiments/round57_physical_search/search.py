"""Bounded floating discovery with four strictly positive marking contrasts; NOT a certificate."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json,random,math,time,signal
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def solve(a,b):
 rows=[list(map(float,row))+[float(x)] for row,x in zip(a,b)];n=len(b)
 for j in range(n):
  p=max(range(j,n),key=lambda i:abs(rows[i][j]))
  if abs(rows[p][j])<1e-10:raise ValueError('singular')
  rows[j],rows[p]=rows[p],rows[j];z=rows[j][j];rows[j]=[x/z for x in rows[j]]
  for i in range(n):
   if i!=j:
    z=rows[i][j];rows[i]=[x-z*y for x,y in zip(rows[i],rows[j])]
 return [r[-1] for r in rows]

def rank(a):
 a=[list(map(F,r)) for r in a];n=0
 for j in range(len(a[0])):
  p=next((i for i in range(n,len(a)) if a[i][j]),None)
  if p is None:continue
  a[n],a[p]=a[p],a[n];z=a[n][j];a[n]=[x/z for x in a[n]]
  for i in range(len(a)):
   if i!=n:
    z=a[i][j];a[i]=[x-z*y for x,y in zip(a[i],a[n])]
  n+=1
 return n

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def main():
 signal.alarm(540);start=time.monotonic();rng=random.Random(57001)
 cp=json.loads((ROOT/'experiments/round56_cp/candidate.json').read_text())
 comp=[x for x in product(range(3),repeat=4) if sum(x)==2]
 cells=[a+b for a in comp for b in comp if a[2]+a[3]+b[2]+b[3]==2]
 fixed=json.loads((ROOT/'experiments/round55_rank5/candidate.json').read_text())['columns']
 initial=[cells.index(tuple(fixed[i])) for i in (0,1,3,4,5,6)]
 rows=[0,1,2,3,4,6];A=[[c[i] for c in cells] for i in rows];b=[float(F(cp['margins'][i])) for i in rows]
 hist={};eligible=0;failures=0
 for attempt in range(1,5001):
  x,z,u,w=[rng.randrange(1,998) for _ in range(4)];y=rng.randrange(-997,998)
  h=[0,x,y,y+z,0,u,0,w];v=[rng.randrange(-997,998) for _ in range(8)]
  costs=[dot(c,h)**2 for c in cells];basis=initial[:]
  for iteration in range(201):
   B=[[a[i] for i in basis] for a in A];beta=solve(B,b);lam=solve(list(map(list,zip(*B))),[costs[i] for i in basis])
   reduced=[costs[i]-sum(A[j][i]*lam[j] for j in range(6)) for i in range(34)]
   neg=[i for i in range(34) if i not in basis and reduced[i]<-1e-7]
   if not neg:break
   entering=min(neg);d=solve(B,[a[entering] for a in A]);ratios=[(beta[i]/x,i) for i,x in enumerate(d) if x>1e-9]
   _,leaving=min(ratios,key=lambda z:(round(z[0],9),basis[z[1]]));basis[leaving]=entering
  else:failures+=1;continue
  if min(beta)<1e-8 or any(abs(reduced[i])<1e-7 for i in range(34) if i not in basis):continue
  polys=[]
  costpolys=[[dot(c,h)**2,2*dot(c,h)*dot(c,v),dot(c,v)**2] for c in cells]
  lambdas=[solve(list(map(list,zip(*B))),[costpolys[i][d] for i in basis]) for d in range(3)]
  crossings=[]
  for i in range(34):
   p=[costpolys[i][d]-sum(A[j][i]*lambdas[d][j] for j in range(6)) for d in range(3)];polys.append(p)
   if i in basis:continue
   a0,a1,a2=p;roots=[]
   if abs(a2)<1e-8:
    if a1<-1e-8:roots=[-a0/a1]
   else:
    disc=a1*a1-4*a2*a0
    if disc>1e-8:roots=[(-a1-math.sqrt(disc))/(2*a2),(-a1+math.sqrt(disc))/(2*a2)]
   for t in roots:
    if t>1e-7 and a1+2*a2*t<-1e-7:crossings.append((t,i))
  if not crossings:continue
  t,entering=min(crossings);d=solve(B,[a[entering] for a in A]);direction=[F(-x).limit_denominator(10000) for x in d]+[F(1)]
  if not all(direction):continue
  chosen=[cells[i] for i in basis+[entering]]
  if not all(sum(w*c[i] for w,c in zip(direction,chosen))==0 for i in range(8)):continue
  D=[[sum(w*c[i]*c[j] for w,c in zip(direction,chosen)) for j in range(8)] for i in range(8)]
  r=rank(D);hist[str(r)]=hist.get(str(r),0)+1;eligible+=1
  outside=[p[0]+p[1]*t+p[2]*t*t for i,p in enumerate(polys) if i not in basis+[entering]]
  contrasts=[h[j]-h[i]+t*(v[j]-v[i]) for i,j in ((0,1),(2,3),(4,5),(6,7))]
  if r==5 and min(outside)>1e-6 and min(contrasts)>1e-6:
   out=dict(status='FLOAT_CANDIDATE_REQUIRES_EXACT_VERIFICATION',seed=57001,attempt=attempt,columns=chosen,direction=list(map(str,direction)),h=h,v=v,t=t,root_polynomial=polys[entering],minimum_outside_slack=min(outside),basis_weights=beta,positive_mark_contrasts=contrasts,rank_histogram=hist,elapsed_seconds=time.monotonic()-start)
   (HERE/'candidate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out));return
 out=dict(status='NO_STRICT_RANK5_PHYSICAL_EXPOSURE_IN_BOUNDED_SEARCH',seed=57001,attempts=5000,eligible_flips=eligible,rank_histogram=hist,simplex_failures=failures,elapsed_seconds=time.monotonic()-start)
 (HERE/'candidate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
