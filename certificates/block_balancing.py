"""Independent rational checker for block balancing, without generator imports."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys


def require(test,message):
 if not test:raise ValueError(message)


def read_cells(rows,T,m,integer=False):
 B={}
 for e,w in rows:
  e=tuple(e);w=F(w)
  require(len(e)==T and all(type(i) is int and 0<=i<m for i in e),'cell index')
  require(e not in B and w>0 and (not integer or w.denominator==1),'cell weight')
  B[e]=w
 return B


def design_check(B,m,T,r,u):
 l=m-r;k=T*r//m
 margins=[[F(0)]*m for _ in range(T)];lower=[[F(0)]*m for _ in range(T)]
 for e,w in B.items():
  layer=sum(i>=l for i in e);require(layer in (k,k+1),'central support')
  for t,i in enumerate(e):margins[t][i]+=w;lower[t][i]+=w*(layer==k)
 require(margins==[[F(1)]*m for _ in range(T)],'design margins')
 require(lower==[u]*T,'layer degrees')


def profile_check(delta,m,T,r,q,dstar):
 l=m-r
 require(len(delta)==m*T,'profile shape')
 require(all(sum(delta[t*m:(t+1)*m])==0 for t in range(T)),'mode centering')
 require(sum(delta[t*m+i] for t in range(T) for i in range(l,m))==0,'high centering')
 for t in range(T):
  for i in range(m):
   d=dstar[i]+delta[t*m+i]
   require(d.denominator==1 and 0<=d<=q+(i>=l),'integer profile bounds')


def energy_check(B,delta,h,E,m,T):
 require(len(h)==len(delta) and all(sum(h[t*m:(t+1)*m])==0 for t in range(T)),'inverse tangent')
 applied=[T*x for x in h]
 for e,w in B.items():
  vertices=[t*m+i for t,i in enumerate(e)];s=sum(h[v] for v in vertices)
  for v in vertices:applied[v]-=w*s
 require(applied==delta,'inverse equation')
 require(sum(x*y for x,y in zip(delta,h))==E,'energy value')


def verify(data):
 require(data['kind']=='block_balancing_v1','schema');cases=data['cases']
 require({(c['m'],c['T'],c['r']) for c in cases}=={(3,2,1),(3,2,2),(4,3,1),(5,3,2),(5,4,2),(4,5,1)} and len(cases)==6,'coverage')
 count=0;strict=0
 for c in cases:
  m,T,r,q=(c[k] for k in ('m','T','r','q'));l=m-r;k,hh=divmod(T*r,m)
  a=(m-hh)*q+r*(k+1-T);u=[F((T-k)*(m-hh),T*l)]*l+[F(k*(m-hh),T*r)]*r
  ds=[F((T-k)*a,T*l)]*l+[F(k*a,T*r)]*r
  B=read_cells(c['initial_B'],T,m);d=list(map(F,c['initial_delta']));h=list(map(F,c['initial_inverse']));E=F(c['initial_energy'])
  design_check(B,m,T,r,u);profile_check(d,m,T,r,q,ds);energy_check(B,d,h,E,m,T)
  A=read_cells(c['seed']['cells'],T,m,True);margin=[[F(0)]*m for _ in range(T)];lower=[[F(0)]*m for _ in range(T)]
  for e,w in A.items():
   j=sum(i>=l for i in e);require(j in (k,k+1),'seed support')
   for t,i in enumerate(e):margin[t][i]+=w;lower[t][i]+=w*(j==k)
  require(margin==[[q+(i>=l) for i in range(m)] for _ in range(T)],'seed margins')
  require(lower==[[ds[i]+d[t*m+i] for i in range(m)] for t in range(T)],'seed profile')
  for step in c['steps']:
   t,i,j=(step[x] for x in ('mode','i','j'));require(0<=t<T and 0<=i<m and 0<=j<m and (i>=l)==(j>=l),'same block')
   I=t*m+i;J=t*m+j;gap=d[I]-d[J];theta=F(step['theta']);require(gap>=2 and theta==1/gap,'balancing coefficient')
   other={}
   for e,w in B.items():
    ee=list(e)
    if ee[t]==i:ee[t]=j
    elif ee[t]==j:ee[t]=i
    other[tuple(ee)]=w
   mixed={e:(1-theta)*B.get(e,0)+theta*other.get(e,0) for e in B.keys()|other.keys()}
   oldnorm=sum(x*x for x in d);d[I]-=1;d[J]+=1
   require(oldnorm-sum(x*x for x in d)==2*(gap-1),'norm drop')
   newE=F(step['energy']);energy_check(mixed,d,list(map(F,step['inverse'])),newE,m,T)
   require(newE<=E,'energy monotonicity');strict+=newE<E
   B=mixed;E=newE;design_check(B,m,T,r,u);profile_check(d,m,T,r,q,ds);count+=1
  require(d==list(map(F,c['final_delta'])),'final profile')
  for t in range(T):
   for start,end in ((0,l),(l,m)):
    block=d[t*m+start:t*m+end];require(max(block)-min(block)<=1,'balanced endpoint')
 return dict(verified=True,cases=len(cases),balancing_steps=count,strict_energy_decreases=strict)

if __name__=='__main__':signal.alarm(590);print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),sort_keys=True,indent=2))
