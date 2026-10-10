"""Exact three-category scalar witnesses for extreme central layers."""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm
from pathlib import Path
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round25.build_controls import seed

def build_case(m,T,r,q):
 l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r)
 assert k in (0,T-1)
 active_high=k==T-1;size=r if active_high else l;f=(dh if active_high else dl)%1;assert 0<f<1
 marked=int(size*f);sizes=[size-marked,marked,m-size];charges=[-f,1-f,F(0)];types=[int(active_high),int(active_high),int(not active_high)]
 N=T*sum(s*x*x for s,x in zip(sizes,charges));D=F(0);cells=[]
 for j,mass in [(k,m-h),(k+1,h)]:
  if not mass:continue
  active=j if active_high else T-j;mu=active*f;lo=int(mu);eta=mu-lo;D+=mass*eta*(1-eta)
  for e in product(range(3),repeat=T):
   if sum(types[i]for i in e)!=j:continue
   K=e.count(1)
   prob=(1-eta)if K==lo else eta if K==lo+1 else F(0)
   if prob:cells.append([e,F(mass)*prob/(comb(T,j)*comb(active,K))])
 lam=T-D/N;E=N/lam;p=F(r,m);beta=F(h,m);c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta))
 period=lcm(F((T-k)*(m-h),T*l).denominator,F(k*(m-h),T*r).denominator)
 sq=q
 while sq<2*m*T:sq+=period
 mapping=[]
 for hi in (0,1):
  for i,s in enumerate(sizes):
   if types[i]==hi:mapping.extend([i]*s)
 delta=[[charges[i]for i in mapping]for _ in range(T)]
 return dict(parameters=[m,T,r,q],sizes=sizes,charges=charges,types=types,cells=cells,N0=N,D=D,eigenvalue=lam,energy=E,coefficient=c*c*E/(2*m),period=period,seed=seed(m,T,r,sq,delta),vertex_categories=mapping)
def build():
 return dict(schema='finite-causal/extreme-layer-v1',cases=[build_case(m,T,r,q)for m,T,r,q in [(5,2,1,2),(5,2,4,3),(7,3,1,3),(7,3,6,4),(9,4,1,3),(9,4,8,3),(11,5,1,3),(11,5,10,3)]])
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
