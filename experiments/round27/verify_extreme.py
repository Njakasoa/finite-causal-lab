"""Independent rational margins, eigenvector, complete dual and integer seeds."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,sys

def verify(doc):
 assert doc['schema']=='finite-causal/extreme-layer-v1';out=[]
 for c in doc['cases']:
  m,T,r,q=c['parameters'];l=m-r;k,h=divmod(T*r,m);assert k in(0,T-1)
  sizes=c['sizes'];z=list(map(F,c['charges']));types=c['types'];assert sum(sizes)==m and min(sizes)>0 and sum(s for s,t in zip(sizes,types)if t)==r
  a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r)
  for i in range(3):assert (z[i]+(dh if types[i]else dl)).denominator==1
  assert sum(s*x for s,x in zip(sizes,z))==0 and sum(s*x for s,x,t in zip(sizes,z,types)if t)==0
  N=T*sum(s*x*x for s,x in zip(sizes,z));fl,fh=dl%1,dh%1;assert N==F(c['N0'])==T*(l*fl*(1-fl)+r*fh*(1-fh))
  D=F(0)
  frac={};mass={k:m-h,k+1:h}
  for j in mass:
   frac[j]=((T-j)*dl+j*dh)%1;D+=mass[j]*frac[j]*(1-frac[j])
  assert D==F(c['D']);lam=T-D/N;assert lam==F(c['eigenvalue'])>0
  margins={(j,t,i):F(0)for j in mass for t in range(T)for i in range(3)};action=[[T*x for x in z]for t in range(T)];seen=set();V=F(0)
  for edge,w in c['cells']:
   edge=tuple(edge);w=F(w);assert edge not in seen and w>0;seen.add(edge);j=sum(types[i]for i in edge);assert j in mass and mass[j]>0;S=sum(z[i]for i in edge);V+=w*S*S
   for t,i in enumerate(edge):margins[j,t,i]+=w;action[t][i]-=w*S/sizes[i]
  assert V==D
  for j in mass:
   for t in range(T):
    for i in range(3):assert margins[j,t,i]==F(mass[j]*sizes[i]*(j if types[i]else T-j),T*(r if types[i]else l))
  assert all(action[t][i]==lam*z[i]for t in range(T)for i in range(3))
  checked=0;dual_cost=F(0)
  for j in mass:
   fj=frac[j]
   y=[T*x*x/lam**2+(2*fj-1)*x/lam**2-fj*(1-fj)/(T*lam**2)for x in z]
   dual_cost+=sum(margins[j,t,i]*y[i]for t in range(T)for i in range(3))
   for e in product(range(3),repeat=T):
    if sum(types[i]for i in e)!=j or not mass[j]:continue
    S=sum(z[i]for i in e);quadratic=(T*sum(z[i]**2 for i in e)-S*S)/lam**2
    assert sum(y[i]for i in e)>=quadratic;checked+=1
  E=N/lam;assert dual_cost==E==F(c['energy'])
  p=F(r,m);beta=F(h,m);cc=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));assert cc*cc*E/(2*m)==F(c['coefficient'])
  mapping=c['vertex_categories'];assert len(mapping)==m
  assert [mapping.count(i)for i in range(3)]==sizes and [types[i]for i in mapping]==[0]*l+[1]*r
  sq=c['seed']['q'];assert sq>=2*m*T and (sq-q)%c['period']==0
  aa=(m-h)*sq+r*(k+1-T);ddl=F((T-k)*aa,T*l);ddh=F(k*aa,T*r)
  allm=[[0]*m for _ in range(T)];lower=[[0]*m for _ in range(T)];seed_seen=set()
  for e,w in c['seed']['cells']:
   assert tuple(e)not in seed_seen;seed_seen.add(tuple(e));assert isinstance(w,int)and w>0 and len(e)==T and all(0<=i<m for i in e)
   j=sum(i>=l for i in e);assert j in(k,k+1)
   for t,i in enumerate(e):allm[t][i]+=w;lower[t][i]+=w*(j==k)
  for t in range(T):
   for i in range(m):assert allm[t][i]==sq+int(i>=l) and lower[t][i]-(ddh if i>=l else ddl)==z[mapping[i]]
  out.append(dict(parameters=c['parameters'],energy=str(E),coefficient=c['coefficient'],dual_cells=checked,seed_q=sq))
 return dict(status='PASS',cases=out)
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
