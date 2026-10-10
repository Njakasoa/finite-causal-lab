"""Deterministic rational controls for UR and SE; no optimizer."""
from fractions import Fraction as F
from itertools import product
from math import comb,lcm
from pathlib import Path
import json,sys

def frac(x):return x-x.numerator//x.denominator

def parameters(m,T,r,q):
 l=m-r;k=T*r//m;h=T*r-k*m;a=(m-h)*q+r*(k+1-T)
 dl=F((T-k)*a,T*l);dh=F(k*a,T*r)
 return l,k,h,dl,dh

def radius(m,T,r,q):
 l,k,h,dl,dh=parameters(m,T,r,q);fl,fh=frac(dl),frac(dh);K=int(l*fl+r*fh);H=int(T*r*fh);base=H//T;extra=H%T
 js=[base+int(t<extra) for t in range(T)]
 delta=[[1-fl]*(K-j)+[-fl]*(l-K+j)+[1-fh]*j+[-fh]*(r-j) for j in js]
 cells=[]
 for e in product(range(m),repeat=T):
  j=sum(i>=l for i in e)
  if j in (k,k+1):
   mass=m-h if j==k else h
   if mass:cells.append([list(e),F(mass,comb(T,j)*r**j*l**(T-j))])
 p=F(r,m);beta=F(h,m);alpha=(beta*(1-beta)/(T*p*(1-p))-1)/(T-1);W=F(m,l*r)*T*frac(r*fh)*(1-frac(r*fh));N=T*(l*fl*(1-fl)+r*fh*(1-fh))
 between=[[F(j-r*fh,r) if i>=l else -F(j-r*fh,l) for i in range(m)] for j in js]
 potential=[[(x-y)/(T-1)+y/(T-1+alpha) for x,y in zip(row,b)] for row,b in zip(delta,between)]
 return dict(parameters=[m,T,r,q],cells=cells,delta=delta,potential=potential,N0=N,W=W,alpha=alpha,E0=(N-W)/(T-1)+W/(T-1+alpha))

def seed(m,T,r,q,delta):
 l,k,h,dl,dh=parameters(m,T,r,q);lower=[[int((dh if i>=l else dl)+row[i]) for i in range(m)] for row in delta];upper=[[q+int(i>=l)-lower[t][i] for i in range(m)] for t in range(T)];counts={}
 for j,degrees in [(k,lower),(k+1,upper)]:
  A=sum(degrees[0]);high=[sum(row[l:]) for row in degrees];slots=[]
  for row in degrees:slots.append([[i for i in range(l) for _ in range(row[i])],[i for i in range(l,m) for _ in range(row[i])]])
  pos=[[0,0] for t in range(T)]
  for _ in range(A):
   chosen=set(sorted(range(T),key=lambda t:(-high[t],t))[:j]);e=[]
   for t in range(T):
    hi=int(t in chosen);i=slots[t][hi][pos[t][hi]];pos[t][hi]+=1;high[t]-=hi;e.append(i)
   e=tuple(e);counts[e]=counts.get(e,0)+1
  assert not any(high)
 return dict(q=q,cells=[[list(e),n]for e,n in sorted(counts.items())])

def scalar(m,T,r,q):
 l,k,h,dl,dh=parameters(m,T,r,q);f=frac(dl);assert f==frac(dh) and 0<f<1 and (T*f).denominator==(l*f).denominator==(r*f).denominator==1
 sizes=[int(l*(1-f)),int(l*f),int(r*(1-f)),int(r*f)];charge=[-f,1-f,-f,1-f];cells=[]
 for e in product(range(4),repeat=T):
  j=sum(i>=2 for i in e)
  if j in (k,k+1) and sum(i%2 for i in e)==T*f:
   mass=m-h if j==k else h
   if mass:cells.append([list(e),F(mass,comb(T,j)*comb(T,int(T*f)))])
 p=F(r,m);beta=F(h,m);c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));delta=[[charge[i] for i,n in enumerate(sizes) for _ in range(n)]for t in range(T)]
 period=lcm(F((T-k)*(m-h),T*l).denominator,F(k*(m-h),T*r).denominator);sq=q
 while sq<2*m*T:sq+=period
 return dict(parameters=[m,T,r,q],fraction=f,sizes=sizes,charges=charge,cells=cells,coefficient=c*c*f*(1-f)/2,period=period,seed=seed(m,T,r,sq,delta))

def build():
 cases=[(2,3,1,0),(3,3,1,0),(3,4,1,0),(3,4,2,1),(4,3,1,1),(4,3,3,2),(4,4,2,0),(5,3,2,4),(5,4,2,3),(6,3,2,1),(6,4,1,2),(6,4,5,2)]
 return dict(schema='finite-causal/round25-controls-v1',radius=[radius(*c) for c in cases],scalar=[scalar(16,4,6,9),scalar(50,5,15,6)])
if __name__=='__main__':Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
