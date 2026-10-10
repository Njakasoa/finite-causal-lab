"""Independent full-cell verification of category compression, stdlib exact."""
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import json,signal,sys


def check(test,msg):
 if not test:raise ValueError(msg)


def verify(data):
 check(data['kind']=='category_compression_v1','schema');cases=data['cases']
 check(len(cases)==6 and {(c['m'],c['T'],c['r']) for c in cases}=={(3,2,1),(3,2,2),(4,3,1),(5,3,2),(5,4,2),(4,5,1)},'coverage')
 total=0
 for c in cases:
  m,T,r=(c[n] for n in ('m','T','r'));l=m-r;k,h=divmod(T*r,m)
  cats=c['categories'];d=len(cats);delta=list(map(F,c['delta']))
  check(len(delta)==m*T and sorted(v for vs in cats for v in vs)==list(range(m*T)),'partition')
  check(all(vs and len({(v//m,v%m>=l,delta[v]) for v in vs})==1 for vs in cats),'homogeneous category')
  check(all(sum(vs[0]//m==t for vs in cats)<=4 for t in range(T)) and d<=4*T,'category bound')
  check(all(sum(delta[t*m:(t+1)*m])==0 for t in range(T)) and sum(delta[t*m+i] for t in range(T) for i in range(l,m))==0,'centering')
  W={};B={}
  for orbit,weight in c['orbits']:
   e=tuple(orbit);w=F(weight)
   check(len(e)==T and all(type(j) is int and 0<=j<d and cats[j][0]//m==t for t,j in enumerate(e)),'orbit')
   check(e not in W and w>0,'orbit weight');W[e]=w
   for vertices in product(*(cats[j] for j in e)):
    B[vertices]=w/prod(len(cats[j]) for j in e)
  check(len(W)<=4**T,'orbit bound')
  margin=[F(0)]*(m*T);low=margin[:];L=[[F(T if i==j else 0) for j in range(m*T)] for i in range(m*T)]
  for vertices,w in B.items():
   layer=sum(v%m>=l for v in vertices);check(layer in (k,k+1),'support')
   for v in vertices:
    margin[v]+=w;low[v]+=w*(layer==k)
    for z in vertices:L[v][z]-=w
  check(margin==[F(1)]*(m*T),'margins')
  u=[F((T-k)*(m-h),T*l)]*l+[F(k*(m-h),T*r)]*r
  check(low==u*T,'layer degrees')
  Q=[[sum(L[v][z] for v in a for z in b) for b in cats] for a in cats]
  f=[sum(delta[v] for v in vs) for vs in cats]
  check(Q==[[F(x) for x in row] for row in c['Q']],'compressed quadratic form')
  check(f==list(map(F,c['f'])),'compressed charge')
  x=list(map(F,c['potential']));check(len(x)==d,'potential shape')
  full=[F(0)]*(m*T)
  for i,vs in enumerate(cats):
   for v in vs:full[v]=x[i]
  check(all(sum(a*b for a,b in zip(row,full))==y for row,y in zip(L,delta)),'full inverse')
  E=F(c['energy']);check(sum(a*b for a,b in zip(f,x))==E>=0,'energy')
  source={};aggregate={};lookup={v:i for i,vs in enumerate(cats) for v in vs}
  sh=list(map(F,c['source_potential']));check(len(sh)==m*T,'source potential')
  applied=[T*v for v in sh];sm=[F(0)]*(m*T);sl=sm[:]
  for cell,weight in c['source_B']:
   check(len(cell)==T and all(type(i) is int and 0<=i<m for i in cell),'source cell')
   vertices=tuple(t*m+i for t,i in enumerate(cell));w=F(weight)
   check(vertices not in source and w>0,'source weight');source[vertices]=w
   orbit=tuple(lookup[v] for v in vertices);aggregate[orbit]=aggregate.get(orbit,F(0))+w
   layer=sum(i>=l for i in cell);check(layer in (k,k+1),'source support')
   for v in vertices:
    sm[v]+=w;sl[v]+=w*(layer==k);applied[v]-=w*sum(sh[z] for z in vertices)
  check(sm==[F(1)]*(m*T) and sl==u*T,'source degrees')
  check(aggregate==W,'orbit aggregation')
  check(applied==delta and sum(a*b for a,b in zip(sh,delta))==F(c['source_energy']),'source inverse')
  check(E<=F(c['source_energy']),'symmetrization monotonicity');total+=len(B)
 return dict(verified=True,cases=len(cases),full_cells=total,max_categories=max(len(c['categories']) for c in cases),quantifier_elimination_executed=False)

if __name__=='__main__':signal.alarm(590);print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),sort_keys=True,indent=2))
