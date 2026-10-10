"""Separate checker: Cramer enumeration of every moment-polytope vertex."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json,sys

def det3(A):return sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]-A[1][(i+2)%3]*A[2][(i+1)%3])for i in range(3))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def verify(doc):
 assert doc['schema']=='finite-causal/exchangeable-sectors-v1';out=[]
 for rec in doc['cases']:
  m,T,r=rec['parameters'];l=m-r;k,h=divmod(T*r,m);nh,nl=rec['marked'];theta=[F(nh,r),F(nl,l)];assert all(0<z<1 for z in theta)
  x=list(map(F,rec['potential']));var=[r*theta[0]*(1-theta[0]),l*theta[1]*(1-theta[1])];v=[T*z for z in var]
  K=[[F(T*T*var[i])if i==j else F(0)for j in range(2)]for i in range(2)];counts=[];checked=0
  assert [z['layer']for z in rec['layers']]==[j for j,w in[(k,m-h),(k+1,h)]if w]
  for layer in rec['layers']:
   j=layer['layer'];mass=m-h if j==k else h;assert layer['mass']==mass
   points=list(product(range(j+1),range(T-j+1)));assert layer['points']==[list(p)for p in points]
   w=list(map(F,layer['weights']));assert len(w)==len(points)and min(w)>=0 and sum(w)==1
   mu=[j*theta[0],(T-j)*theta[1]];assert [sum(t*p[i]for p,t in zip(points,w))for i in range(2)]==mu
   cost=[sum(x[i]*(p[i]-mu[i])for i in range(2))**2 for p in points];value=dot(w,cost);vertices=set()
   for ids in combinations(range(len(points)),3):
    A=[[F(1)]*3]+[[F(points[t][i])for t in ids]for i in range(2)];d=det3(A)
    if not d:continue
    rhs=[F(1),*mu];weights=[]
    for col in range(3):
     B=[row[:]for row in A]
     for i in range(3):B[i][col]=rhs[i]
     weights.append(det3(B)/d)
    if min(weights)<0:continue
    full=[F(0)]*len(points)
    for t,z in zip(ids,weights):full[t]=z
    vertices.add(tuple(full))
   assert vertices
   for z in vertices:assert dot(z,cost)>=value;checked+=1
   counts.append(len(vertices))
   for a in range(2):
    for b in range(2):K[a][b]-=mass*sum(t*(p[a]-mu[a])*(p[b]-mu[b])for t,p in zip(w,points))
  assert counts==rec['moment_vertices']
  assert [dot(row,x)for row in K]==v
  E=dot(v,x);assert E==F(rec['energy'])>0
  if rec['cp_q']is not None:
   q=rec['cp_q'];a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r);assert dh%1==theta[0]and dl%1==theta[1]
  out.append(dict(parameters=rec['parameters'],energy=str(E),cp_fraction_checked=rec['cp_q']is not None,moment_vertices=checked,positive_counts=[sum(F(z)>0 for z in layer['weights'])for layer in rec['layers']]))
 return dict(status='PASS',cases=out)
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
