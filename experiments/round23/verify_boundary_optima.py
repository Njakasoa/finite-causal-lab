"""Independent rational polytope certificate checks; no solver imports."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from copy import deepcopy
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round23_algebraic.verify_closures import check as verify_source,rank

def check(doc):
 assert doc['schema']=='finite-causal-lab/round23-boundary-optima/v1'
 source=json.loads((ROOT/doc['source']).read_text())['certificates'][0]
 verify_source(source)
 d=source['instance'];h=list(map(F,source['potential']));N=len(d['orbits']);K=list(map(F,d['K']));delta=list(map(F,d['delta']))
 sums=[sum(F(a)*x for a,x in zip(o['counts'],h)) for o in d['orbits']]
 A=[list(map(F,row)) for row in d['A']]+[[F(o['counts'][j])*sums[i] for i,o in enumerate(d['orbits'])] for j in range(len(K))]
 b=list(map(F,d['b']))+[d['T']*K[j]*h[j]-K[j]*delta[j] for j in range(len(K))]
 assert A==[list(map(F,row)) for row in doc['A']] and b==list(map(F,doc['b']))
 assert doc['energy']==source['energy']
 def feasible(w):return len(w)==N and min(w)>=0 and all(sum(x*y for x,y in zip(row,w))==rhs for row,rhs in zip(A,b))
 bounds=doc['bounds'];assert [a['orbit'] for a in bounds]==list(range(N))
 for j,item in enumerate(bounds):
  w=list(map(F,item['witness']));p=list(map(F,item['dual']));value=F(item['maximum'])
  assert feasible(w) and len(p)==len(b) and w[j]==value==sum(x*y for x,y in zip(p,b))
  assert all(sum(x*row[i] for x,row in zip(p,A))>=F(i==j) for i in range(N))
 ids=[a['orbit'] for a in bounds if F(a['maximum'])>0];assert ids==doc['maximal_support']
 interior=list(map(F,doc['interior_weights']));assert feasible(interior) and all(interior[j]>0 for j in ids) and all(not interior[j] for j in range(N) if j not in ids)
 AJ=[[row[j] for j in ids] for row in A];assert len(ids)-rank(AJ)==doc['dimension']==2
 P=[list(map(F,row)) for row in doc['parametrization']];assert len(P)==len(ids) and all(len(row)==3 for row in P)
 assert all(sum(a*p[0] for a,p in zip(row,P))==rhs and all(sum(a*p[k] for a,p in zip(row,P))==0 for k in (1,2)) for row,rhs in zip(AJ,b))
 free=doc['free_orbits'];assert len(free)==2 and free[0]!=free[1]
 assert P[ids.index(free[0])]==[0,1,0] and P[ids.index(free[1])]==[0,0,1]
 vertices=set()
 for i,j in combinations(range(len(P)),2):
  a,b1,c1=P[i];d,b2,c2=P[j];det=b1*c2-b2*c1
  if det:
   u=(c1*d-c2*a)/det;v=(b2*a-b1*d)/det
   if min(x+y*u+z*v for x,y,z in P)>=0:vertices.add((u,v))
 assert sorted(vertices)==[tuple(map(F,row)) for row in doc['vertices']] and len(vertices)>=3
 trapezoid=[]
 for x,y in ((F(0),F(0)),(F(1,9),F(0)),(F(8,45),F(1,15)),(F(0),F(1,15))):
  u=F(1611388,1233405)-F(30033,27409)*x;v=F(291389,411135)+F(30033,27409)*y
  weights=[a+bb*u+cc*v for a,bb,cc in P]
  assert weights[ids.index(9)]==x and weights[ids.index(14)]==y
  assert all(z>0 for i,z in zip(ids,weights) if i not in (1,9,14,15))
  trapezoid.append((u,v))
 assert set(trapezoid)==vertices
 return dict(status='PASS',optimal_dimension=2,maximal_support=len(ids),vertices=len(vertices),coordinate_dual_bounds=N,energy=source['energy'])

def run():
 doc=json.loads((ROOT/'experiments/round23/boundary_optima.json').read_text());result=check(doc);rejected=[]
 for kind in ('maximum','parameter','missing_vertex','interior'):
  d=deepcopy(doc)
  if kind=='maximum':d['bounds'][0]['maximum']='9'
  elif kind=='parameter':d['parametrization'][0][0]='9'
  elif kind=='missing_vertex':d['vertices'].pop()
  else:d['interior_weights'][0]='-1'
  try:check(d)
  except (AssertionError,ValueError,IndexError,KeyError):rejected.append(kind)
  else:raise AssertionError('corruption accepted '+kind)
 result['corruptions_rejected']=rejected;return result

if __name__=='__main__':signal.alarm(480);print(json.dumps(run(),indent=2,sort_keys=True))
