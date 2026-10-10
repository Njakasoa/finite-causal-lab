"""Rational feasible masses and exact bounds for the reduced quartic profile."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import argparse,json,signal
HERE=Path(__file__).resolve().parent

def build():
 doc=json.loads((HERE/'certificate.json').read_text())
 lo,hi=map(F,doc['parameter_interval']);v=(lo+hi)/2;theta=v-3;H=144-18*v-v*v
 p=(324-36*v)/H;d=-2/v;z=(432-81*v)/H;x=(p+d)/2;y=(p-d)/2
 h=[-x,0,x,0,-y,0,y,0,-z,0,z,0];delta=[-4,0,4,0,-5,0,5,0,-6,0,6,0]
 edges=[e for e in product(range(4),repeat=3) if e.count(3)<=1]
 weights=[]
 for e in edges:
  w=F(0)
  if e.count(3)==0:
   if sorted(e)==[0,1,2]:w+=(1-theta)/6
   if e in ((0,0,2),(2,2,0),(1,1,1)):w+=theta/3
  elif sum(i for i in e if i!=3)==2:w+=F(1,3)
  weights.append(w)
 dual=[sum(F(c)*v**i for i,c in enumerate(row)) for row in doc['dual']]
 costs=[3*sum(h[4*t+e[t]]**2 for t in range(3))-sum(h[4*t+e[t]] for t in range(3))**2 for e in edges]
 correction=max([F(0)]+[costs[j]-sum(dual[12*e.count(3)+4*t+e[t]] for t in range(3)) for j,e in enumerate(edges)])
 dual=[a+correction/3 for a in dual]
 b=[F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1) for layer in (0,1) for t in range(3) for i in range(4)]
 upper=sum(a*d for a,d in zip(h,delta));lower=2*upper-sum(a*rhs for a,rhs in zip(dual,b))
 assert 0<=upper-lower<F(1,2**100)
 return dict(schema='finite-causal-lab/reduced-irrational-profile-rational-bounds/v1',parameter=str(v),edges=list(map(list,edges)),weights=list(map(str,weights)),potential=list(map(str,h)),dual=list(map(str,dual)),bounds=list(map(str,(lower,upper))),rounding_correction=str(correction),precision_bits=100)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();signal.alarm(480);a.output.write_text(json.dumps(build(),indent=2,sort_keys=True)+'\n')
