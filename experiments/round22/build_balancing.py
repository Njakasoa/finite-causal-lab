"""Exact pair-balancing witnesses with a changing, nonsymmetric design."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round21_escape.build_profiles import coefficients,construct_layer,profile_checks,threshold,construct_profile
from experiments.round19.explore_attainment import profiles,frac
from experiments.round19.analyze_obstruction import solve


def inverse(B,m,T,delta):
 n=m*T;L=[[F(T if i==j else 0) for j in range(n)] for i in range(n)]
 for e,w in B.items():
  vertices=[t*m+i for t,i in enumerate(e)]
  for i in vertices:
   for j in vertices:L[i][j]-=w
 A=L+[[F(int(i//m==t)) for i in range(n)] for t in range(T)]
 h=solve(A,delta+[F(0)]*T)
 assert all(sum(x*y for x,y in zip(row,h))==v for row,v in zip(A,delta+[F(0)]*T))
 return h,sum(x*y for x,y in zip(delta,h))


def swapped(B,mode,i,j):
 result={}
 for e,w in B.items():
  ee=list(e)
  if ee[mode]==i:ee[mode]=j
  elif ee[mode]==j:ee[mode]=i
  result[tuple(ee)]=w
 return result


def build():
 out=[]
 for m,T,r,s in ((3,2,1,1),(3,2,2,1),(4,3,1,1),(5,3,2,4),(5,4,2,1),(4,5,1,1)):
  l,k,h,u,v,P=coefficients(m,T,r);q=s+P*((2*m*T-s+P-1)//P)
  groups=next(profiles(m,T,r,frac(u[0]*q+v[0]),frac(u[-1]*q+v[-1])))
  rows=[]
  for number,_,cats in groups:rows.extend([[val for mul,val,high in cats for _ in range(mul)]]*number)
  rows=[row[:] for row in rows];ids=next(list(range(start,end)) for start,end in ((0,l),(l,m)) if end-start>=2 and 0<u[start]<1)
  rows[0][ids[0]]+=3;rows[0][ids[-1]]-=3
  Q=threshold(m,T,r,rows);q=s+P*((Q-s+P-1)//P);assert not profile_checks(m,T,r,rows,q=q)
  degrees=[[int(P*x) for x in u] for _ in range(T)]
  raw=construct_layer(degrees,r,k)+construct_layer([[P-v for v in row] for row in degrees],r,k+1)
  B={}
  for e in product(range(m),repeat=T):
   j=sum(i>=l for i in e)
   if j not in (k,k+1):continue
   mass=m-h if j==k else h
   if not mass:continue
   B[e]=F(raw.get(e,0),2*P)+F(mass,2*comb(T,j)*l**(T-j)*r**j)
  initial=[x for row in rows for x in row];delta=initial[:];hh,E=inverse(B,m,T,delta)
  record=dict(m=m,T=T,r=r,q=q,initial_delta=initial,initial_B=[[list(e),w] for e,w in sorted(B.items())],initial_inverse=hh,initial_energy=E,seed=construct_profile(m,T,r,q,rows),steps=[])
  while True:
   choice=None
   for t in range(T):
    for start,end in ((0,l),(l,m)):
     indices=list(range(t*m+start,t*m+end));i=max(indices,key=lambda i:delta[i]);j=min(indices,key=lambda i:delta[i])
     if delta[i]-delta[j]>=2:choice=(t,i,j);break
    if choice:break
   if choice is None:break
   t,i,j=choice;gap=delta[i]-delta[j];theta=1/gap
   other=swapped(B,t,i%m,j%m);B={e:(1-theta)*w+theta*other[e] for e,w in B.items()}
   delta[i]-=1;delta[j]+=1;hh,nextE=inverse(B,m,T,delta);assert nextE<=E
   record['steps'].append(dict(mode=t,i=i%m,j=j%m,theta=theta,inverse=hh,energy=nextE));E=nextE
  record['final_delta']=delta;out.append(record)
 return dict(kind='block_balancing_v1',cases=out)

if __name__=='__main__':
 signal.alarm(590);data=build();Path(sys.argv[1]).write_text(json.dumps(data,default=str,sort_keys=True,indent=2)+'\n')
 print(json.dumps(dict(cases=len(data['cases']),steps=sum(len(c['steps']) for c in data['cases']))))
