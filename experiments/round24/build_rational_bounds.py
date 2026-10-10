"""Rational feasible approximants and global dual bounds for the quartic profile."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import argparse,json,signal
ROOT=Path(__file__).resolve().parents[2]

def build():
 doc=json.loads((ROOT/'experiments/round24_asymmetric/quartic_review.json').read_text())
 lo,hi=map(F,doc['parameter_interval']);v=(lo+hi)/2;theta=v-3;H=144-18*v-v*v
 p=(756-84*v)/H;d=-2/v;z=(1008-189*v)/H;x=(p+d)/2;y=(p-d)/2
 h=[-x,0,x,0,-y,0,y,0,-z,0,z,0];delta=[-10,0,10,0,-11,0,11,0,-14,0,14,0]
 edges=[e for e in product(range(4),repeat=3) if e.count(3)<=1]
 weights=[]
 for e in edges:
  w=F(0)
  if e.count(3)==0:
   if sorted(e)==[0,1,2]:w+=(1-theta)/6
   if e in ((0,0,2),(2,2,0),(1,1,1)):w+=theta/3
  else:
   low=[i for i in e if i!=3]
   if sum(low)==2:w+=F(1,3)
  weights.append(w)
 dual=[sum(F(c)*v**i for i,c in enumerate(row)) for row in doc['dual']]
 costs=[3*sum(h[4*t+e[t]]**2 for t in range(3))-sum(h[4*t+e[t]] for t in range(3))**2 for e in edges]
 correction=max([F(0)]+[costs[j]-sum(dual[12*e.count(3)+4*t+e[t]] for t in range(3)) for j,e in enumerate(edges)])
 dual=[a+correction/3 for a in dual]
 b=[F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1) for layer in (0,1) for t in range(3) for i in range(4)]
 upper=sum(a*b for a,b in zip(h,delta));lower=2*upper-sum(a*b for a,b in zip(dual,b))
 assert 0<=upper-lower<F(1,2**100)
 return dict(schema='finite-causal-lab/irrational-profile-rational-bounds/v1',parameter=str(v),edges=list(map(list,edges)),weights=list(map(str,weights)),potential=list(map(str,h)),dual=list(map(str,dual)),bounds=[str(lower),str(upper)],rounding_correction=str(correction),precision_bits=100)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('output',type=Path);a=p.parse_args();signal.alarm(480)
 a.output.write_text(json.dumps(build(),indent=2,sort_keys=True)+'\n')
