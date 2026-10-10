"""Rational witnesses for the all-memory T3,h0,k1 family."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys
signal.alarm(470)

def build(r):
 m=3*r;base,rem=divmod(2*r,3);a=[base+int(i<rem)for i in range(3)]
 populations=[[ai,2*r-ai,r-ai,ai]for ai in a];weights=[]
 for i in range(3):
  for j in range(3):
   w=r-a[i]if i==j else r-a[3-i-j]
   if not w:continue
   cats=[2*int(t==i)+int(t!=j)for t in range(3)]
   labels=1
   for t,c in enumerate(cats):labels*=populations[t][c]
   weights.append(dict(high_mode=i,unmarked_mode=j,categories=cats,mass=str(F(w)),labels=labels,per_label=str(F(w,labels))))
 return dict(m=m,T=3,r=r,q_seed=18*r+1,period=1,high_mark_counts=a,populations=populations,
             potential=['-2/9','1/9','-2/9','1/9'],weights=weights,energy=str(F(2*r,3)),coefficient='1/81')

if __name__=='__main__':
 doc=dict(schema='finite-causal-lab/three-round-integer-type-boundary/v1',cases=[build(r)for r in(1,2,3,4,7,10,10**30+1)])
 p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('boundary_certificate.json');p.write_text(json.dumps(doc,indent=2)+'\n')
