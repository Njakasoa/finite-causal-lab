"""Independent full-cell checks; no imports from the constructors or solvers."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,signal,sys

def verify(doc):
 assert doc['schema']=='finite-causal-lab/claude-binary-five-controls/v1'
 edges=[e for e in product(range(2),repeat=5) if sum(e) in (2,3)]
 assert doc['edges']==list(map(list,edges)) and len(doc['cases'])==2
 expected=[([3,3,-2,-2,-2],F(25,4288)),([3,3,3,-2,-7],F(2675,164016))]
 values=[]
 for case,(raw,target) in zip(doc['cases'],expected):
  assert case['high_charge']==raw
  delta=sum(([-F(v,5),F(v,5)] for v in raw),[])
  w=list(map(F,case['weights']));h=list(map(F,case['potential']));y=list(map(F,case['dual']))
  assert len(w)==len(y)==20 and len(h)==10 and min(w)>=0
  margins=[]
  for layer,t,i in product((2,3),range(5),range(2)):
   b=F(2,5) if (layer==2 and i==1) or (layer==3 and i==0) else F(3,5)
   margins.append(b)
   assert sum(w[j] for j,e in enumerate(edges) if sum(e)==layer and e[t]==i)==b
  assert all(h[2*t]+h[2*t+1]==0 for t in range(5))
  sums=[sum(h[2*t+e[t]] for t in range(5)) for e in edges]
  for t,i in product(range(5),range(2)):
   assert 5*h[2*t+i]-sum(w[j]*sums[j] for j,e in enumerate(edges) if e[t]==i)==delta[2*t+i]
  for e,s in zip(edges,sums):
   cost=5*sum(h[2*t+e[t]]**2 for t in range(5))-s*s
   assert sum(y[10*(sum(e)-2)+2*t+e[t]] for t in range(5))>=cost
  E=sum(a*d for a,d in zip(h,delta));assert E==F(case['energy'])==sum(a*b for a,b in zip(y,margins))
  assert F(25,2304)*E==F(case['phi'])==target;values.append(str(target))
 # Verify Claude's integer realization for the new three-value profile.
 seeds=[];block=[(0,1),(0,1),(0,2),(1,2),(2,3),(3,4)];cycle=[tuple(sorted((i,(i+1)%5))) for i in range(5)]
 for Q in (4,5):
  q=5*Q+3;counts={e:0 for e in edges}
  for layer,repetitions in ((2,Q-1),(3,Q)):
   for pair in cycle*repetitions+block:
    e=tuple(int((t in pair)==(layer==2)) for t in range(5));counts[e]+=1
  assert sum(counts.values())==2*q+1
  for t,i in product(range(5),range(2)):
   assert sum(w for e,w in counts.items() if e[t]==i)==q+i
   target=F((q-2)*(3-i),5)+(-1 if i==0 else 1)*F(expected[1][0][t],5)
   assert sum(w for e,w in counts.items() if sum(e)==2 and e[t]==i)==target
  seeds.append(q)
 return dict(status='PASS',cases=2,global_dual_inequalities=40,phi=values,three_value_integer_seeds=seeds)

if __name__=='__main__':
 signal.alarm(480);print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
