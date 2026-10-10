"""Exact global witnesses in interior layers, justified by RP and EP."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round27.build_exchangeable import build_case
from experiments.round25.build_controls import seed

def build():
 out=[]
 for m,T,r,q in [(12,4,4,0),(8,5,3,4),(8,6,3,1)]:
  l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r);fl=dl%1;fh=dh%1
  assert (r*fh).denominator==(l*fl).denominator==1 and fl!=fh and 0<k<T-1
  rec=build_case(m,T,r,int(r*fh),int(l*fl),q)
  p=F(r,m);beta=F(h,m);cc=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta))
  delta=[([1-fl]*int(l*fl)+[-fl]*int(l*(1-fl))+[1-fh]*int(r*fh)+[-fh]*int(r*(1-fh)))for _ in range(T)]
  period=lcm(F((T-k)*(m-h),T*l).denominator,F(k*(m-h),T*r).denominator);sq=q
  while sq<2*m*T:sq+=period
  N=T*(l*fl*(1-fl)+r*fh*(1-fh));D=F(0)
  for j,mass in [(k,m-h),(k+1,h)]:f=((T-j)*dl+j*dh)%1;D+=mass*f*(1-f)
  rec.update(coefficient=cc*cc*rec['energy']/(2*m),period=period,delta=delta,seed=seed(m,T,r,sq,delta),N0=N,D=D,arithmetic_bound=N*N/(T*N-D),justification='RP global comparison and EP fixed-profile certificate')
  out.append(rec)
 return dict(schema='finite-causal/global-replication-v1',cases=out)
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
