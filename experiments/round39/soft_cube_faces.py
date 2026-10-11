"""Exact parametric lower facets of the soft cube, no solver or repository import."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json,signal,sys

def solve(matrix,rhs):
 a=[[F(v)for v in row]+[F(b)]for row,b in zip(matrix,rhs)];n=len(a)
 for j in range(n):
  pivot=next((i for i in range(j,n)if a[i][j]),None)
  if pivot is None:return None
  a[j],a[pivot]=a[pivot],a[j];v=a[j][j];a[j]=[x/v for x in a[j]]
  for i in range(n):
   if i!=j:
    v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[j])]
 return tuple(row[-1]for row in a)

def build():
 vertices=list(product((0,1),repeat=3));cost=[(F(j*k),F(i*(j+k)))for i,j,k in vertices]
 facets={};singular=0;rejected=0;point_only=[];bases=[]
 for indices in combinations(range(8),4):
  matrix=[[1,*vertices[i]]for i in indices]
  p0=solve(matrix,[cost[i][0]for i in indices]);p1=solve(matrix,[cost[i][1]for i in indices])
  if p0 is None:singular+=1;continue
  plane=tuple(zip(p0,p1));slacks=[];lo,hi=F(0),F(1);impossible=False
  for vertex,value in zip(vertices,cost):
   row=(1,*vertex);q=tuple(value[d]-sum(row[j]*plane[j][d]for j in range(4))for d in (0,1));slacks.append(q)
   if q[1]>0:lo=max(lo,-q[0]/q[1])
   elif q[1]<0:hi=min(hi,-q[0]/q[1])
   elif q[0]<0:impossible=True
  if impossible or lo>hi or hi<=0 or lo>=1:rejected+=1;continue
  if lo==hi:point_only.append(dict(basis=indices,parameter=str(lo)));continue
  assert lo==0 and hi==1,'unexpected interior parametric subdivision'
  support=[vertices[i]for i,q in enumerate(slacks)if q==(0,0)]
  key=str(plane)
  if key not in facets:facets[key]=dict(plane=[[str(v)for v in pair]for pair in plane],support=support,slacks=[[str(v)for v in pair]for pair in slacks],bases=[])
  facets[key]['bases'].append(indices)
 assert len(facets)==4 and not point_only
 expected={frozenset(v)for v in (
  ((0,0,0),(1,0,0),(0,1,0),(0,0,1)),
  ((1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1)),
  ((0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)),
  ((1,1,0),(1,0,1),(0,1,1),(1,1,1)))}
 assert {frozenset(row['support'])for row in facets.values()}==expected
 return dict(schema='finite-causal-lab/soft-cube-facets/v1',scope='all lower full dimensional facets for every real 0<lambda<1, not a numerical grid',vertices=vertices,costs=[[str(v)for v in pair]for pair in cost],bases_examined=70,singular_bases=singular,rejected_bases=rejected,valid_bases=sum(len(r['bases'])for r in facets.values()),isolated_parameter_facets=point_only,facets=sorted(facets.values(),key=lambda d:d['plane']))
if __name__=='__main__':
 signal.alarm(30);doc=build();path=Path(sys.argv[1]);path.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in doc.items()if k not in ('vertices','costs','facets')},indent=2))
