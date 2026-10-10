"""Canonical two-group orbit formulation; no algebraic optimizer invoked."""
from fractions import Fraction as F
from math import factorial,comb
from pathlib import Path
import json,sys,signal

def build_case(m,T,r,q):
 l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1;K=int(l*fl+r*fh);b,e=divmod(int(T*r*fh),T);groups=[(T-e,b),(e,b+1)];sizes=[[l-K+j,K-j,r-j,j]for _,j in groups];types=[0,0,1,1];charges=[-fl,1-fl,-fh,1-fh];layers=[]
 for j,mass in [(k,m-h),(k+1,h)]:
  if not mass:continue
  orbits=[]
  for high0 in range(max(0,j-groups[1][0]),min(j,groups[0][0])+1):
   high1=j-high0;low0=groups[0][0]-high0;low1=groups[1][0]-high1
   for mh0 in range(high0+1):
    for ml0 in range(low0+1):
     for mh1 in range(high1+1):
      for ml1 in range(low1+1):
       c=[low0-ml0,ml0,high0-mh0,mh0,low1-ml1,ml1,high1-mh1,mh1]
       if any(v and not sizes[g][z]for g in range(2)for z,v in enumerate(c[4*g:4*g+4])):continue
       count=1
       for g in range(2):
        mult=factorial(groups[g][0])
        for z,v in enumerate(c[4*g:4*g+4]):mult//=factorial(v)
        count*=mult
        for z,v in enumerate(c[4*g:4*g+4]):count*=sizes[g][z]**v
       weight=F(mass*count,comb(T,j)*r**j*l**(T-j));orbits.append(dict(counts=c,uniform_mass=weight))
  u=[F((T-j)*mass,T*l),F(j*mass,T*r)];margins=[groups[g][0]*sizes[g][z]*u[types[z]]for g in range(2)for z in range(4)]
  layers.append(dict(layer=j,mass=mass,margins=margins,orbits=orbits))
 return dict(parameters=[m,T,r,q],groups=[t for t,_ in groups],high_counts=[j for _,j in groups],category_sizes=sizes,charges=charges,layers=layers,potential_variables=8,margin_dual_variables=8*len(layers),total_variables=8*(1+len(layers)))
def build():return dict(schema='finite-causal/uniform-dimension-v1',cases=[build_case(*p)for p in [(5,3,2,4),(11,3,4,29),(13,5,5,1)]])
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
