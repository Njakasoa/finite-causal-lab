"""Bounded exact circuit discovery in a four-mode 2+2 categorical layer."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import lcm,gcd
from functools import reduce
import json,random,signal,time
HERE=Path(__file__).resolve().parent

def rref(a):
 a=[list(map(F,row))for row in a];p=[]
 for c in range(len(a[0])):
  pivot=next((i for i in range(len(p),len(a))if a[i][c]),None)
  if pivot is None:continue
  i=len(p);a[i],a[pivot]=a[pivot],a[i];q=a[i][c];a[i]=[v/q for v in a[i]]
  for j in range(len(a)):
   if j!=i and a[j][c]:
    q=a[j][c];a[j]=[x-q*y for x,y in zip(a[j],a[i])]
  p.append(c)
 return a,p

def main():
 signal.alarm(540);start=time.monotonic();rng=random.Random(55056)
 comp=[x for x in product(range(3),repeat=4)if sum(x)==2]
 cells=[a+b for a in comp for b in comp if a[2]+a[3]+b[2]+b[3]==2]
 assert len(cells)==34
 for attempt in range(1,5001):
  chosen=sorted(rng.sample(cells,7));mat=[[c[i]for c in chosen]for i in range(8)]
  rows,piv=rref(mat)
  if len(piv)!=6:continue
  free=next(i for i in range(7)if i not in piv);v=[F(0)]*7;v[free]=F(1)
  for i,c in enumerate(piv):v[c]=-rows[i][free]
  if not all(v):continue
  den=lcm(*(x.denominator for x in v));d=[int(x*den)for x in v];g=reduce(gcd,d);d=[x//g for x in d]
  D=[[sum(w*c[i]*c[j]for w,c in zip(d,chosen))for j in range(8)]for i in range(8)]
  _,dp=rref(D)
  if len(dp)==5:
   out=dict(status='FOUND_EXACT_CIRCUIT',scope='Combinatorial four-mode layer only; no CP populations, energy optimum, or degree greater than six certified',groups=[2,2],layer=2,category_order=['L0','L1','H0','H1'],orbit_count=len(cells),seed=55056,attempt=attempt,columns=chosen,direction=d,moment_matrix=D,moment_rank=5,elapsed_seconds=time.monotonic()-start)
   (HERE/'candidate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ['moment_matrix','columns']}));return
 print(json.dumps(dict(status='NO_CANDIDATE_IN_BOUNDED_SEARCH',attempts=5000,elapsed_seconds=time.monotonic()-start)))
if __name__=='__main__':main()
