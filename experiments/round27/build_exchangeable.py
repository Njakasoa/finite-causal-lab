"""Exact two-dimensional sector solver for exchangeable profile controls."""
from fractions import Fraction as F
from itertools import combinations,product
from functools import cmp_to_key
from math import gcd
from pathlib import Path
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round19.analyze_obstruction import solve as base_solve

def solve(A,b):
 try:return base_solve([list(map(F,row))for row in A],list(map(F,b)))
 except AssertionError:return None

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def matvec(A,x):return [dot(row,x)for row in A]
def moment_vertices(points,mu):
 out=set()
 for ids in combinations(range(len(points)),3):
  p0,p1,p2=[points[i]for i in ids]
  if cross([p1[i]-p0[i]for i in range(2)],[p2[i]-p0[i]for i in range(2)])==0:continue
  A=[[1]*3]+[[points[i][j]for i in ids]for j in range(2)]
  w=solve(A,[1,*mu])
  if w is None or min(w)<0:continue
  full=[F(0)]*len(points)
  for i,x in zip(ids,w):full[i]=x
  out.add(tuple(full))
 return sorted(out)
def ray_cmp(a,b):
 ha=int(a[1]<0 or(a[1]==0 and a[0]<0));hb=int(b[1]<0 or(b[1]==0 and b[0]<0))
 if ha!=hb:return ha-hb
 c=cross(a,b);return -1 if c>0 else 1 if c<0 else 0

def build_case(m,T,r,high_marked,low_marked,cp_q=None):
 l=m-r;k,h=divmod(T*r,m);theta=[F(high_marked,r),F(low_marked,l)];assert all(0<x<1 for x in theta)
 variance=[r*theta[0]*(1-theta[0]),l*theta[1]*(1-theta[1])];linear=[T*x for x in variance];layers=[];rays=set()
 for j,mass in[(k,m-h),(k+1,h)]:
  if not mass:continue
  assert 0<j<T
  points=list(product(range(j+1),range(T-j+1)));mu=[j*theta[0],(T-j)*theta[1]];vertices=moment_vertices(points,mu)
  assert vertices
  matrices=[]
  for w in vertices:matrices.append([[sum(wi*(p[a]-mu[a])*(p[b]-mu[b])for p,wi in zip(points,w))for b in range(2)]for a in range(2)])
  layers.append(dict(j=j,mass=mass,points=points,mu=mu,vertices=vertices,matrices=matrices))
  for di in range(-j,j+1):
   for dv in range(j-T,T-j+1):
    g=gcd(di,dv)
    if g:rays.add((dv//g,-di//g))
 rays=sorted(rays,key=cmp_to_key(ray_cmp));sectors=[];best=None
 for a,b in zip(rays,rays[1:]+rays[:1]):
  assert cross(a,b)>0;probe=[a[i]+b[i]for i in range(2)];chosen=[]
  K=[[F(T*T*variance[i])if i==j else F(0)for j in range(2)]for i in range(2)]
  for layer in layers:
   costs=[dot(probe,matvec(V,probe))for V in layer['matrices']];v=min(range(len(costs)),key=costs.__getitem__);assert costs.count(costs[v])==1;chosen.append(v)
   V=layer['matrices'][v]
   for i in range(2):
    for j in range(2):K[i][j]-=layer['mass']*V[i][j]
  candidates=[[F(0),F(0)]]
  for ray in(a,b):
   den=dot(ray,matvec(K,ray));assert den>0;t=max(F(0),dot(linear,ray))/den;candidates.append([t*x for x in ray])
  det=K[0][0]*K[1][1]-K[0][1]*K[1][0]
  if det:
   x=[(linear[0]*K[1][1]-linear[1]*K[0][1])/det,(K[0][0]*linear[1]-K[1][0]*linear[0])/det]
   if cross(a,x)>=0 and cross(x,b)>=0:candidates.append(x)
  for x in candidates:
   value=2*dot(linear,x)-dot(x,matvec(K,x))
   if best is None or value>best[0]:best=(value,x)
  sectors.append(dict(rays=[a,b],chosen=chosen,K=K))
 E,x=best;active=[s for s in sectors if 2*dot(linear,x)-dot(x,matvec(s['K'],x))==E];vectors=[matvec(s['K'],x)for s in active];mix=None
 for number in(1,2,3):
  for ids in combinations(range(len(active)),number):
   A=[[F(1)]*number]+[[vectors[i][j]for i in ids]for j in range(2)];w=solve(A,[1,*linear])
   if w is not None and min(w)>=0:mix=(ids,w);break
  if mix:break
 assert mix is not None
 ids,w=mix;certificate=[]
 for index,layer in enumerate(layers):
  weights=[sum(weight*layer['vertices'][active[i]['chosen'][index]][p]for i,weight in zip(ids,w))for p in range(len(layer['points']))]
  certificate.append(dict(layer=layer['j'],mass=layer['mass'],points=layer['points'],weights=weights))
 return dict(parameters=[m,T,r],marked=[high_marked,low_marked],cp_q=cp_q,potential=x,energy=E,layers=certificate,sector_count=len(sectors),moment_vertices=[len(z['vertices'])for z in layers],mixture_size=len(ids))
def build():
 return dict(schema='finite-causal/exchangeable-sectors-v1',cases=[build_case(15,3,6,2,1,4),build_case(33,3,12,10,5,29),build_case(20,5,7,2,5),build_case(7,3,3,1,2,12)])
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
