"""A concrete cyclic replication and three integer balancing transfers."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import comb
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round25.build_controls import seed

def build():
 m,T,r,q=5,3,2,31;l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r);fl=dl%1;fh=dh%1
 n=[[-1,0,0,1,1],[1,0,0,0,0],[1,0,0,0,0]];delta=[[F(v)-(fh if i>=l else fl)for i,v in enumerate(row)]for row in n]
 cells=[]
 for e in product(range(m),repeat=T):
  j=sum(i>=l for i in e)
  if j in(k,k+1):cells.append([list(e),F(m-h if j==k else h,comb(T,j)*r**j*l**(T-j))])
 def index(c,i):return c*l+i if i<l else T*l+c*r+i-l
 big=[[0]*(T*m)for _ in range(T)]
 for t in range(T):
  for c in range(T):
   for i in range(m):big[t][index(c,i)]=n[(t+c)%T][i]
 steps=[]
 for t in range(T):
  for block in [range(T*l),range(T*l,T*m)]:
   while True:
    i=max(block,key=lambda i:big[t][i]);j=min(block,key=lambda j:big[t][j]);gap=big[t][i]-big[t][j]
    if gap<=1:break
    steps.append(dict(mode=t,vertices=[i,j],theta=F(1,gap)));big[t][i]-=1;big[t][j]+=1
 return dict(schema='finite-causal/cyclic-replication-v1',parameters=[m,T,r,q],integers=n,delta=delta,cells=cells,seed=seed(m,T,r,q,delta),steps=steps,final_integers=big,final_profile_optimal_energy=F(288,107),optimal_energy_reference='experiments/round27/exchangeable_certificate.json')
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
