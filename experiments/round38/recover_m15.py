"""Targeted exact wall recovery after one numerical discovery; all failures retained."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round29_canonical.explore import build
from experiments.round21_escape.search import instance,matrix,LinearProgram,rref
from experiments.round19.analyze_obstruction import solve
from experiments.round29_canonical.build import solve_certificate,finish

def recover(names,pars=(15,3,7,21)):
 old=build(*pars);doc=instance(*pars,sorted(old['groups'],key=lambda g:-g[0]))
 walls={'x_u':[-1,1,0,0,1,-1,0,0],'z_w':[0,0,-1,1,0,0,1,-1],'y':[-1,0,1,0,1,0,-1,0]}
 hint=list(map(F,[0,F(3465,10000),0,F(3624,10000),0,F(3458,10000),0,F(3624,10000)]))
 if 'x_u'in names:hint[5]=hint[1]
 cost=[3*sum(F(c)*v*v for c,v in zip(o['counts'],hint))-sum(F(c)*v for c,v in zip(o['counts'],hint))**2 for o in doc['orbits']]
 lp=LinearProgram(doc['A'],doc['b']);ref,_,_=lp.maximize(cost)
 cs,_,_=rref(doc['gauges']+[[F(x)for x in walls[n]]for n in names],[F(0)]*(len(doc['gauges'])+len(names)))
 M=matrix(doc,ref);n=len(doc['K']);k=len(cs)
 KKT=[row+[c[i]for c in cs]for i,row in enumerate(M)]+[row+[F(0)]*k for row in cs]
 p=solve(KKT,[a*d for a,d in zip(doc['K'],doc['delta'])]+[F(0)]*k)[:n]
 out=dict(walls=names,potential=p,reference=ref)
 try:out.update(status='certified_saddle',certificate=finish(solve_certificate(doc,p)))
 except (ValueError,AssertionError,ArithmeticError)as exc:out.update(status='not_certified',error=repr(exc))
 return out
if __name__=='__main__':
 signal.alarm(470);rows=[]
 for names in [('y','z_w'),('y','x_u'),('z_w',),('x_u',),('y',)]:
  try:r=recover(names,tuple(map(int,sys.argv[2:])) if len(sys.argv)>2 else (15,3,7,21))
  except (ValueError,AssertionError,ArithmeticError)as exc:r=dict(walls=names,status='not_certified',error=repr(exc))
  rows.append(r);print(names,r['status'],r.get('error',''))
 Path(sys.argv[1]).write_text(json.dumps(dict(scope='targeted exact recovery, not universal',rows=rows),default=str,indent=2,sort_keys=True)+'\n')
