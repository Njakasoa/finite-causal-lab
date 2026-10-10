"""Exact basic-feasible enumeration of centrally symmetric ternary couplings."""
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
import sys,json,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round19.analyze_obstruction import solve
from experiments.round23_algebraic.verify_closures import rank

def build():
 orbits=[e for e in product((-1,0,1),repeat=3) if e<=tuple(-x for x in e)]
 cols=[[F(1)]+[F(x*x) for x in e] for e in orbits];b=[F(1)]+[F(2,3)]*3
 vertices={};bases=0
 for ids in combinations(range(len(orbits)),4):
  A=[[cols[j][i] for j in ids] for i in range(4)]
  if rank(A)<4:continue
  try:w=solve(A,b)
  except (ValueError,ZeroDivisionError,AssertionError):continue
  if len(w)!=4 or min(w)<0 or any(sum(A[i][j]*w[j] for j in range(4))!=b[i] for i in range(4)):continue
  bases+=1
  cov=tuple(sum(wt*orbits[j][s]*orbits[j][t] for j,wt in zip(ids,w)) for s,t in ((0,1),(0,2),(1,2)))
  vertices.setdefault(cov,dict(ids=ids,weights=w))
 return dict(orbits=orbits,feasible_bases=bases,covariances=[dict(cov=k,**v) for k,v in sorted(vertices.items())])
if __name__=='__main__':
 signal.alarm(480);d=build();Path(sys.argv[1]).write_text(json.dumps(d,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(orbits=len(d['orbits']),feasible_bases=d['feasible_bases'],projected_points=len(d['covariances']))));print([r['cov'] for r in d['covariances']])
