"""Exact primal/dual controls for Claude's mode-symmetric three-round family."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram
from experiments.round19.analyze_obstruction import solve

def build():
 edges=[e for e in product(range(4),repeat=3) if e.count(3)<=1]
 A=[[F(e[t]==i and e.count(3)==layer) for e in edges] for layer in (0,1) for t in range(3) for i in range(4)]
 b=[F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1) for layer in (0,1) for t in range(3) for i in range(4)]
 cases=[]
 for raw in [(0,0,0),(-1,0,1),(-2,-1,3),(-3,1,2),(-1,-1,2),(-2,1,1),(-11,-5,16),(-16,5,11),(-3,-1,4),(-4,1,3)]:
  d=list(map(F,raw));a,z,c=d
  if 11*z<5*a:u=[-3*c/16,-3*c/16,3*c/8];E=27*c*c/16;branch='lower_pooled'
  elif 5*c<11*z:u=[3*a/8,-3*a/16,-3*a/16];E=27*a*a/16;branch='upper_pooled'
  else:u=[a/3-2*z/15,3*z/5,c/3-2*z/15];E=sum(x*x for x in d)+F(6,5)*z*z;branch='interior'
  h=(u+[F(0)])*3;delta=(d+[F(0)])*3;sums=[sum(h[4*t+e[t]] for t in range(3)) for e in edges]
  inverse=[[F(e[t]==i)*sums[j] for j,e in enumerate(edges)] for t in range(3) for i in range(4)]
  lp=LinearProgram(A+inverse,b+[3*x-y for x,y in zip(h,delta)]);w,_,_=lp.maximize([F(0)]*len(edges))
  cost=[3*sum(h[4*t+e[t]]**2 for t in range(3))-s*s for e,s in zip(edges,sums)]
  lp=LinearProgram(A,b);_,value,_=lp.maximize(cost);dual=solve([[row[j] for row in A] for j in lp.last_basis],[cost[j] for j in lp.last_basis])
  assert value==E and all(sum(x*row[j] for x,row in zip(dual,A))>=cost[j] for j in range(len(edges)))
  cases.append(dict(d=d,q_seed=2+3*max(abs(int(x)) for x in d),branch=branch,potential=h,energy=E,weights=w,dual=dual))
 return dict(schema='finite-causal-lab/mode-symmetric-three-round/v1',edges=edges,cases=cases)

if __name__=='__main__':signal.alarm(480);p=Path(sys.argv[1]);d=build();p.write_text(json.dumps(d,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(cases=len(d['cases']),cells=len(d['edges']))))
