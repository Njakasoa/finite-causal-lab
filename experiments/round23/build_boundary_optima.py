"""Exact maximal optimal support for the archived boundary profile."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,signal
from itertools import combinations
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram,rref
from experiments.round19.analyze_obstruction import solve

def build():
 c=json.loads((ROOT/'experiments/round23_algebraic/boundary_case.json').read_text())['certificates'][0];d=c['instance'];h=list(map(F,c['potential']));K=list(map(F,d['K']));delta=list(map(F,d['delta']));n=len(K);N=len(d['orbits'])
 sums=[sum(F(a)*x for a,x in zip(o['counts'],h)) for o in d['orbits']]
 A=[list(map(F,row)) for row in d['A']]+[[F(o['counts'][j])*sums[i] for i,o in enumerate(d['orbits'])] for j in range(n)]
 b=list(map(F,d['b']))+[d['T']*K[j]*h[j]-K[j]*delta[j] for j in range(n)]
 bounds=[]
 for j in range(N):
  cost=[F(i==j) for i in range(N)];lp=LinearProgram(A,b);w,value,_=lp.maximize(cost)
  dual=solve([[row[i] for row in A] for i in lp.last_basis],[cost[i] for i in lp.last_basis])
  assert all(sum(x*row[i] for x,row in zip(dual,A))>=cost[i] for i in range(N))
  assert sum(x*y for x,y in zip(dual,b))==value==w[j]
  bounds.append(dict(orbit=j,maximum=value,witness=w,dual=dual))
 ids=[v['orbit'] for v in bounds if v['maximum']>0]
 interior=[sum(v['witness'][j] for v in bounds)/N for j in range(N)]
 reduced,rb,pivots=rref([[row[j] for j in ids] for row in A],b)
 free=[i for i in range(len(ids)) if i not in pivots];assert len(free)==2
 parametrization=[[F(0)]*3 for _ in ids]
 for j,pivot in enumerate(pivots):parametrization[pivot]=[rb[j]]+[-reduced[j][i] for i in free]
 for j,i in enumerate(free):parametrization[i][j+1]=F(1)
 vertices=set()
 for first,second in combinations(parametrization,2):
  a,b1,c1=first;d,b2,c2=second;det=b1*c2-c1*b2
  if not det:continue
  u=(-a*c2+c1*d)/det;v=(-b1*d+a*b2)/det
  if all(a+b*u+c*v>=0 for a,b,c in parametrization):vertices.add((u,v))
 assert len(vertices)>=3
 return dict(schema='finite-causal-lab/round23-boundary-optima/v1',source='experiments/round23_algebraic/boundary_case.json',energy=c['energy'],A=A,b=b,bounds=bounds,maximal_support=ids,interior_weights=interior,dimension=len(ids)-len(pivots),reduced_matrix=reduced,reduced_rhs=rb,pivots=pivots,free_orbits=[ids[i] for i in free],parametrization=parametrization,vertices=sorted(vertices))

if __name__=='__main__':
 signal.alarm(480);doc=build();p=Path(sys.argv[1]);p.write_text(json.dumps(doc,default=str,sort_keys=True,indent=2)+'\n');print(json.dumps({k:doc[k] for k in ('maximal_support','dimension','energy')}))
