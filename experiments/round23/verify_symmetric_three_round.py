"""Independent exact checks for the three-round symmetric family controls."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from copy import deepcopy
import json,signal
ROOT=Path(__file__).resolve().parents[2]

def check(doc):
 assert doc['schema']=='finite-causal-lab/mode-symmetric-three-round/v1'
 edges=list(product(range(4),repeat=3));edges=[e for e in edges if e.count(3)<=1]
 assert [tuple(e) for e in doc['edges']]==edges and len(doc['cases'])==10
 coverage=set();branches=set()
 for c in doc['cases']:
  d=list(map(F,c['d']));assert len(d)==3 and sorted(d)==d and sum(d)==0 and all(x.denominator==1 for x in d)
  coverage.add(tuple(d));q=c['q_seed'];assert isinstance(q,int) and q>=2 and q%3==2
  assert all(0<=F(q-2,3)+x<=q for x in d)
  h=list(map(F,c['potential']));w=list(map(F,c['weights']));p=list(map(F,c['dual']));E=F(c['energy'])
  assert len(w)==54 and min(w)>=0 and len(h)==12 and len(p)==24
  delta=(d+[F(0)])*3;rhs=[]
  for layer in (0,1):
   for t in range(3):
    for i in range(4):
     expected=F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1)
     assert sum(a for e,a in zip(edges,w) if e[t]==i and e.count(3)==layer)==expected;rhs.append(expected)
  for t in range(3):
   assert sum(h[4*t:4*t+4])==0
   for i in range(4):
    inverse=3*h[4*t+i]-sum(a*sum(h[4*s+e[s]] for s in range(3)) for e,a in zip(edges,w) if e[t]==i)
    assert inverse==delta[4*t+i]
  assert sum(x*y for x,y in zip(delta,h))==E==sum(x*y for x,y in zip(rhs,p))
  for e in edges:
   values=[h[4*t+e[t]] for t in range(3)]
   assert sum(p[12*e.count(3)+4*t+e[t]] for t in range(3))>=3*sum(x*x for x in values)-sum(values)**2
  a,b,z=d
  if 11*b<5*a:expected=27*z*z/16;branch='lower_pooled'
  elif 5*z<11*b:expected=27*a*a/16;branch='upper_pooled'
  else:expected=sum(x*x for x in d)+F(6,5)*b*b;branch='interior'
  assert E==expected and c['branch']==branch;branches.add(branch)
 assert len(coverage)==10 and branches=={'lower_pooled','upper_pooled','interior'}
 return dict(status='PASS',cases=10,global_dual_cells=540,branches=sorted(branches))

def run():
 doc=json.loads((ROOT/'experiments/round23/symmetric_three_round.json').read_text());result=check(doc);rejected=[]
 for key in ('energy','weights','dual','potential'):
  d=deepcopy(doc)
  if key=='energy':d['cases'][1][key]='999'
  else:d['cases'][1][key][0]='-999'
  try:check(d)
  except (AssertionError,ValueError,IndexError,KeyError):rejected.append(key)
  else:raise AssertionError('accepted corruption '+key)
 result['corruptions_rejected']=rejected;return result

if __name__=='__main__':signal.alarm(480);print(json.dumps(run(),indent=2,sort_keys=True))
