"""Exact targeted recovery on common-mode contrast walls; failures retained."""
from fractions import Fraction as F
from pathlib import Path
import sys,json,signal,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round29_canonical.explore import build
from experiments.round21_escape.search import instance,matrix,LinearProgram,rref
from experiments.round19.analyze_obstruction import solve
from experiments.round29_canonical.build import solve_certificate,finish

def attempt(parameters,ratio,restrict_ratio=False):
 initial=build(*parameters);doc=instance(*parameters,sorted(initial['groups'],key=lambda g:-g[0]))
 assert len(doc['K'])==8 and [g[0] for g in doc['groups']]==[2,1]
 walls=[list(map(F,[-1,1,0,0,1,-1,0,0])),list(map(F,[0,0,-1,1,0,0,1,-1])),list(map(F,[-1,0,1,0,1,0,-1,0]))]
 hint=list(map(F,[0,ratio,0,1,0,ratio,0,1]))
 if restrict_ratio:walls.append(list(map(F,[-1,1,ratio,-ratio,0,0,0,0])))
 cost=[doc['T']*sum(F(c)*v*v for c,v in zip(o['counts'],hint))-sum(F(c)*v for c,v in zip(o['counts'],hint))**2 for o in doc['orbits']]
 lp=LinearProgram(doc['A'],doc['b']);reference,_,_=lp.maximize(cost)
 constraints,_,_=rref(doc['gauges']+walls,[F(0)]*(len(doc['gauges'])+len(walls)))
 M=matrix(doc,reference);n=len(doc['K']);p=len(constraints)
 KKT=[row+[c[i]for c in constraints]for i,row in enumerate(M)]+[row+[F(0)]*p for row in constraints]
 rhs=[F(k)*d for k,d in zip(doc['K'],doc['delta'])]+[F(0)]*p
 potential=solve(KKT,rhs)[:n]
 common=dict(parameters=parameters,ratio=ratio,restrict_ratio=restrict_ratio,potential=potential,recovery_walls=walls,reference=reference)
 try:
  certificate=finish(solve_certificate(doc,potential))
  return dict(status='certified_saddle',**common,certificate=certificate)
 except (ValueError,AssertionError,ArithmeticError)as exc:
  cost=[doc['T']*sum(F(c)*v*v for c,v in zip(o['counts'],potential))-sum(F(c)*v for c,v in zip(o['counts'],potential))**2 for o in doc['orbits']]
  _,maximum,_=lp.maximize(cost);energy=sum(k*d*v for k,d,v in zip(doc['K'],doc['delta'],potential))
  return dict(status='not_certified',error=repr(exc),restricted_stationary_energy=energy,dual_value=2*energy-maximum,**common)
if __name__=='__main__':
 signal.alarm(470);start=time.monotonic();rows=[]
 parameters=tuple(map(int,sys.argv[2:])) if len(sys.argv)>2 else (40,3,25,19)
 for ratio,restrict in [(F(1,3),False),(F(2,3),False),(F(3,2),False),(F(3),False),(F(1,2),True),(F(1),True),(F(2),True)]:
  row=attempt(parameters,ratio,restrict);rows.append(row)
  print(ratio,restrict,row['status'],row.get('error',''),flush=True)
 out=dict(scope='targeted exact wall recovery; not a universal proof, no numerical solver',parameters=parameters,rows=rows,elapsed_seconds=time.monotonic()-start)
 Path(sys.argv[1]).write_text(json.dumps(out,default=str,indent=2,sort_keys=True)+'\n')
