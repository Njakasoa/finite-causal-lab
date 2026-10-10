"""Reconstruct two hand calculations from Claude on all 20 binary cells."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round19.analyze_obstruction import solve
from experiments.round21_escape.search import LinearProgram

def build():
 edges=[e for e in product(range(2),repeat=5) if sum(e) in (2,3)]
 A=[[F(e[t]==i and sum(e)==layer) for e in edges] for layer in (2,3) for t in range(5) for i in range(2)]
 b=[F(2,5) if (layer==2 and i==1) or (layer==3 and i==0) else F(3,5) for layer in (2,3) for t in range(5) for i in range(2)]
 cases=[]
 for name,raw,target in [('binary_control',[3,3,-2,-2,-2],F(25,4288)),('three_values',[3,3,3,-2,-7],F(2675,164016))]:
  delta=sum(([-F(v,5),F(v,5)] for v in raw),[]);w=[]
  for e in edges:
   pair=[t for t,i in enumerate(e) if i==(1 if sum(e)==2 else 0)]
   if name=='binary_control':f=F(0) if max(pair)<2 else F(1,6) if min(pair)>=2 else F(1,3)
   else:f=F(1,6) if max(pair)<3 else F(0) if min(pair)>=3 else F(1,3)
   w.append(F(2,5)*f)
  L=[[F(5*(i==j))-sum(wt for e,wt in zip(edges,w) if e[i//2]==i%2 and e[j//2]==j%2) for j in range(10)] for i in range(10)]
  center=[[F(i//2==t) for i in range(10)] for t in range(5)]
  h=solve(L+center,delta+[F(0)]*5)
  E=sum(a*x for a,x in zip(delta,h));phi=F(25,2304)*E
  assert phi==target
  costs=[5*sum(h[2*t+e[t]]**2 for t in range(5))-sum(h[2*t+e[t]] for t in range(5))**2 for e in edges]
  lp=LinearProgram(A,b);_,best,_=lp.maximize(costs)
  dual=solve([[row[j] for row in A] for j in lp.last_basis],[costs[j] for j in lp.last_basis]);assert best==E
  cases.append(dict(name=name,high_charge=raw,potential=h,weights=w,dual=dual,energy=E,phi=phi))
 return dict(schema='finite-causal-lab/claude-binary-five-controls/v1',edges=edges,cases=cases)
if __name__=='__main__':
 signal.alarm(480);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
