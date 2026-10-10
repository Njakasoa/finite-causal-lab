"""Construct a convex decomposition into integer eight-cell tables."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.search import LinearProgram
from experiments.round26.build_cube import determinant,inverse
CORNERS=list(product(range(2),repeat=3))

def vertices(T,C,j,L):
 rhs=[T,C,j,L];out=set()
 for ids in combinations(range(8),4):
  a=[[1]*4]+[[CORNERS[i][k]for i in ids]for k in range(3)];det=determinant(a)
  if not det:continue
  inv=inverse(a);x=[sum(v*z for v,z in zip(row,rhs))for row in inv]
  if min(x)<0:continue
  if all(v.denominator==1 for v in x):
   full=[0]*8
   for i,v in zip(ids,x):full[i]=int(v)
   out.add(tuple(full));continue
  assert abs(det)==2 and all(v.denominator==2 for v in x)
  for enter in range(8):
   if enter in ids:continue
   col=(1,)+CORNERS[enter];y=[v-sum(z*w for z,w in zip(row,col))for v,row in zip(x,inv)];assert min(y)>=0 and all(v.denominator==1 for v in y)
   full=[0]*8;full[enter]=1
   for i,v in zip(ids,y):full[i]=int(v)
   out.add(tuple(full))
 return sorted(out)

def case(m,T,r,q):
 l=m-r;k=T*r//m;h=T*r%m;a0=(m-h)*q+r*(k+1-T);dl=F((T-k)*a0,T*l);dh=F(k*a0,T*r);f=dl-int(dl);assert f==dh-int(dh)
 a=int(r*f);eta=r*f-a;C=int(T*eta);L=int(T*f);rows=[]
 for j in [k,k+1]:
  target=[]
  for g,high,marked in CORNERS:
   G=C if g else T-C
   if high:size=(a+g)if marked else(r-a-g);target.append(F(G*j,T*r)*size)
   else:size=(m*f-a-g)if marked else(l-m*f+a+g);target.append(F(G*(T-j),T*l)*size)
  vs=vertices(T,C,j,L);A=[[v[i]for v in vs]for i in range(8)];lp=LinearProgram(A,target);weights,value,pivots=lp.maximize([0]*len(vs));assert sum(weights)==1
  rows.append(dict(layer=j,target=target,vertices=vs,weights=weights,positive=sum(w>0 for w in weights),odd_mass=sum(v for v,c in zip(target,CORNERS)if sum(c)%2)))
 return dict(parameters=[m,T,r,q],f=f,eta=eta,C=C,L=L,layers=rows)
if __name__=='__main__':Path(sys.argv[1]).write_text(json.dumps(dict(schema='finite-causal/cube-decompositions-v1',cases=[case(9,3,4,4),case(8,4,3,9),case(10,15,1,8)]),default=str,indent=2,sort_keys=True)+'\n')
