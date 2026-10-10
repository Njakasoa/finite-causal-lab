"""Independent Fraction verifier: reconstruct full cell domains and operators."""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm
from pathlib import Path
import json,sys

def fract(x):return x-x.numerator//x.denominator

def setup(rec):
 m,T,r,q=rec['parameters'];l=m-r;k=T*r//m;h=T*r%m;a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r);p=F(r,m);beta=F(h,m)
 return m,T,r,q,l,k,h,dl,dh,p,beta

def operator(cells,x,m,T):
 y=[[T*v for v in row]for row in x]
 for e,w in cells:
  s=sum(x[t][i]for t,i in enumerate(e))
  for t,i in enumerate(e):y[t][i]-=w*s
 return y

def check(doc):
 assert doc['schema']=='finite-causal/round25-controls-v1';results=[]
 for rec in doc['radius']:
  m,T,r,q,l,k,h,dl,dh,p,beta=setup(rec);assert T>=3
  expected={e for e in product(range(m),repeat=T)if sum(i>=l for i in e)==k or h and sum(i>=l for i in e)==k+1}
  cells=[(tuple(e),F(w))for e,w in rec['cells']];assert len(cells)==len(expected) and set(e for e,w in cells)==expected
  margins=[[[F(0)]*m for t in range(T)]for j in range(2)]
  for e,w in cells:
   j=sum(i>=l for i in e);assert w==F(m-h if j==k else h,comb(T,j)*l**(T-j)*r**j)>0
   for t,i in enumerate(e):margins[j-k][t][i]+=w
  for t in range(T):
   for i in range(m):
    u=F(k*(m-h),T*r)if i>=l else F((T-k)*(m-h),T*l)
    assert margins[0][t][i]==u and margins[1][t][i]==1-u
  d=[list(map(F,row))for row in rec['delta']];v=[list(map(F,row))for row in rec['potential']];assert len(d)==T and all(len(row)==m and sum(row)==0 for row in d)
  assert sum(sum(row[l:])for row in d)==0
  assert all(x in {-fract(dh if i>=l else dl),1-fract(dh if i>=l else dl)}for row in d for i,x in enumerate(row))
  N=sum(x*x for row in d for x in row);assert N==F(rec['N0'])==T*(l*fract(dl)*(1-fract(dl))+r*fract(dh)*(1-fract(dh)))
  assert operator(cells,v,m,T)==d;E=sum(x*y for row,vr in zip(d,v)for x,y in zip(row,vr));assert E==F(rec['E0'])
  alpha=F(rec['alpha']);assert alpha==(beta*(1-beta)/(T*p*(1-p))-1)/(T-1)
  W=F(m,l*r)*sum(sum(row[l:])**2 for row in d);assert W==F(rec['W'])
  assert E==(N-W)/(T-1)+W/(T-1+alpha) and T*E<=F(T-1,T-2)*N<=F(m*T*(T-1),4*(T-2))
  # Verify every vector in a full eigenbasis of U, independently of the profile.
  basis=[]
  for t in range(T):
   for ids in (list(range(l)),list(range(l,m))):
    for i in ids[1:]:
     x=[[F(0)]*m for _ in range(T)];x[t][ids[0]]=-1;x[t][i]=1;basis.append((x,F(T-1)))
  z=[F(int(i>=l))-p for i in range(m)]
  basis.append(([z[:]for _ in range(T)],(T-1)*(1-alpha)))
  for t in range(1,T):
   x=[[F(0)]*m for _ in range(T)];x[0]=z[:];x[t]=[-a for a in z];basis.append((x,T-1+alpha))
  assert len(basis)==T*(m-1)
  for x,ev in basis:assert operator(cells,x,m,T)==[[ev*a for a in row]for row in x]
  results.append(dict(parameters=rec['parameters'],cells=len(cells),basis_vectors=len(basis),energy=str(E)))
 scalars=[]
 for rec in doc['scalar']:
  m,T,r,q,l,k,h,dl,dh,p,beta=setup(rec);f=F(rec['fraction']);assert f==fract(dl)==fract(dh) and 0<f<1
  sizes=rec['sizes'];charges=list(map(F,rec['charges']));assert sizes==[l*(1-f),l*f,r*(1-f),r*f] and charges==[-f,1-f,-f,1-f]
  cells=[(tuple(e),F(w))for e,w in rec['cells']];assert len({e for e,w in cells})==len(cells)
  margins=[[[F(0)]*4 for t in range(T)]for j in range(2)];N=T*sum(n*x*x for n,x in zip(sizes,charges))
  for e,w in cells:
   j=sum(i>=2 for i in e);assert j in (k,k+1) and w>0 and sum(charges[i]for i in e)==0
   for t,i in enumerate(e):margins[j-k][t][i]+=w
  for t in range(T):
   for i in range(4):
    u=F(k*(m-h),T*r)if i>=2 else F((T-k)*(m-h),T*l)
    assert margins[0][t][i]==sizes[i]*u and margins[1][t][i]==sizes[i]*(1-u)
  c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));assert F(rec['coefficient'])==c*c*N/(2*m*T)
  period=lcm(F((T-k)*(m-h),T*l).denominator,F(k*(m-h),T*r).denominator);assert period==rec['period']
  seed=rec['seed'];sq=seed['q'];assert sq>=2*m*T and (sq-q)%period==0
  a=(m-h)*sq+r*(k+1-T);sdl=F((T-k)*a,T*l);sdh=F(k*a,T*r)
  low=[[0]*m for _ in range(T)];allm=[[0]*m for _ in range(T)];seen=set()
  for ee,n in seed['cells']:
   e=tuple(ee);assert e not in seen;seen.add(e);assert isinstance(n,int)and n>0 and len(e)==T and all(0<=i<m for i in e);j=sum(i>=l for i in e);assert j in(k,k+1)
   for t,i in enumerate(e):allm[t][i]+=n;low[t][i]+=n*int(j==k)
  delta=[x for n,x in zip(sizes,charges)for _ in range(n)]
  for t in range(T):
   for i in range(m):assert allm[t][i]==sq+int(i>=l) and low[t][i]==(sdh if i>=l else sdl)+delta[i]
  scalars.append(dict(parameters=rec['parameters'],coefficient=rec['coefficient'],compressed_cells=len(cells),seed_q=sq,seed_cells=len(seed['cells'])))
 return dict(radius=results,scalar=scalars,status='PASS')

if __name__=='__main__':print(json.dumps(check(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
