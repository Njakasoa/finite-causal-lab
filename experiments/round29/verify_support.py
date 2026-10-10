"""Check all orbit moments and sparse inverse-energy witnesses, without builders."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import comb
import json,sys

def rank(rows):
 a=[list(map(F,row))for row in rows];r=0
 for col in range(len(a[0])):
  p=next((i for i in range(r,len(a))if a[i][col]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];z=a[r][col];a[r]=[x/z for x in a[r]]
  for i in range(r+1,len(a)):
   z=a[i][col]
   if z:a[i]=[x-z*y for x,y in zip(a[i],a[r])]
  r+=1
  if r==len(a):break
 return r

def compositions(n,k):
 if k==1:yield(n,);return
 for j in range(n+1):
  for rest in compositions(n-j,k-1):yield(j,)+rest

def verify(doc):
 assert doc['schema']=='finite-causal/constant-support-v1';results=[]
 for rec in doc['cases']:
  m,T,r,q=rec['parameters'];l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1;Kmark=l*fl+r*fh;assert Kmark.denominator==1;b,e=divmod(int(T*r*fh),T);sizes=[[l-int(Kmark)+j,int(Kmark)-j,r-j,j]for j in(b,b+1)];groups=[T-e,e];active=[4*g+i for g in range(2)for i in range(4)if groups[g]*sizes[g][i]];assert rec['active_categories']==active
  v=len(active);g=sum(t>0 for t in groups);K=[groups[i//4]*sizes[i//4][i%4]for i in active];delta=[[-fl,1-fl,-fh,1-fh][i%4]for i in active];z=[-r if i%4<2 else l for i in active];pot=list(map(F,rec['potential']));assert len(pot)==v and sum(n*x*y for n,x,y in zip(K,pot,z))==0 and sum(n*x*y for n,x,y in zip(K,delta,z))==0
  for group in range(2):assert sum(sizes[i//4][i%4]*x for i,x in zip(active,pot)if i//4==group)==0
  layers=[k]+([k+1]if h else []);expected=set();group_ids=[[i for i,a in enumerate(active)if a//4==s]for s in range(2)if groups[s]];tvals=[t for t in groups if t]
  for rows in product(*(compositions(t,len(ids))for t,ids in zip(tvals,group_ids))):
   c=[0]*v
   for row,ids in zip(rows,group_ids):
    for value,i in zip(row,ids):c[i]=value
   j=sum(c[i]for i,a in enumerate(active)if a%4>=2)
   if j in layers:expected.add((j,tuple(c)))
  orbs=rec['orbits'];actual={(o['layer'],tuple(o['counts']))for o in orbs};assert actual==expected and len(actual)==len(orbs)
  source=list(map(F,rec['source_weights']));final=list(map(F,rec['final_weights']));assert len(source)==len(final)==len(orbs) and min(source)>=0 and min(final)>=0
  marg=[];rhs=[];ranks=[]
  for j in layers:
   mass=m-h if j==k else h;u=[F((T-j)*mass,T*l),F(j*mass,T*r)];layerrows=[]
   for i,a in enumerate(active):
    row=[F(o['counts'][i])if o['layer']==j else F(0)for o in orbs];marg.append(row);rhs.append(K[i]*u[int(a%4>=2)]);layerrows.append(row)
   ranks.append(rank(layerrows));assert ranks[-1]<=v-g
  forced=[[F(o['counts'][i])*sum(c*x for c,x in zip(o['counts'],pot))for o in orbs]for i in range(v)];A=marg+forced;target=rhs+[n*(T*x-d)for n,x,d in zip(K,pot,delta)];rr=rank(A);assert rr==rec['rank']<=rec['support_bound']==len(layers)*(v-g)+(v-g-1)<=17 and rec['potential_dimension']==v-g-1 and rec['margin_ranks']==ranks
  def check(weights):
   assert all(sum(x*w for x,w in zip(row,weights))==b for row,b in zip(A,target))
   eigen=F(T)-F(h*(m-h),T*r*l)
   for i in range(v):assert T*K[i]*z[i]-sum(w*o['counts'][i]*sum(c*y for c,y in zip(o['counts'],z))for o,w in zip(orbs,weights))==eigen*K[i]*z[i]
  check(source);check(final)
  energy=sum(n*x*d for n,x,d in zip(K,pot,delta));N=sum(n*d*d for n,d in zip(K,delta));assert energy==F(rec['energy']) and N==F(rec['norm'])==T*(l*fl*(1-fl)+r*fh*(1-fh))
  if rec['kind']=='uniform_energy':
   for o,w in zip(orbs,source):
    count=1
    for t,ids in zip(tvals,group_ids):
     rest=t
     for i in ids:c=o['counts'][i];count*=comb(rest,c)*sizes[active[i]//4][active[i]%4]**c;rest-=c
    j=o['layer'];assert w==F((m-h if j==k else h)*count,comb(T,j)*r**j*l**(T-j))
  else:
   assert rec['kind']=='scalar_optimal'and fl==fh and energy==N/T
   assert all(not w or sum(c*d for c,d in zip(o['counts'],delta))==0 for o,w in zip(orbs,source))
  w=source[:]
  for step in rec['steps']:
   direction=[F(0)]*len(w);ids=[]
   for i,x in step['direction']:assert isinstance(i,int)and 0<=i<len(w)and i not in ids and w[i]>0;ids.append(i);direction[i]=F(x)
   assert min(direction)<0<max(direction)and all(sum(a*d for a,d in zip(row,direction))==0 for row in A);theta=F(step['theta']);assert theta==min(x/d for x,d in zip(w,direction)if d>0)>0
   previous=sum(x>0 for x in w);w=[x-theta*d for x,d in zip(w,direction)];assert min(w)>=0 and sum(x>0 for x in w)<previous
  assert w==final and sum(x>0 for x in final)<=rr
  if rec['kind']=='scalar_optimal':
   tight=[z for z,o in enumerate(orbs)if sum(c*x for c,x in zip(o['counts'],pot))==0]
   face_rank=rank([[row[z]for z in tight]for row in A]);assert face_rank==rec['optimal_face_rank'] and face_rank<=16
   assert sum(x>0 for x in final)<=16
  else:assert rec['optimal_face_rank'] is None
  p=F(r,m);beta=F(h,m);c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta))
  results.append(dict(parameters=rec['parameters'],scope=rec['kind'],optimal_face_rank=rec['optimal_face_rank'],energy=str(energy),coefficient_if_global=str(c*c*energy/(2*m))if rec['kind']=='scalar_optimal'else None,source_support=sum(x>0 for x in source),final_support=sum(x>0 for x in final),rank=rr,potential_dimension=v-g-1,margin_ranks=ranks,orbits=len(orbs),steps=len(rec['steps'])))
 return dict(status='PASS',cases=results,scope='exact finite controls of support reduction; global optimality only for scalar_optimal cases')
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
