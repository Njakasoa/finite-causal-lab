"""Compare five-count orbit construction against full category words."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import comb
import json,sys

def verify(doc):
 assert doc['schema']=='finite-causal/uniform-dimension-v1';out=[]
 for rec in doc['cases']:
  m,T,r,q=rec['parameters'];l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1;K=l*fl+r*fh;assert K.denominator==1;b,e=divmod(int(T*r*fh),T);gsize=[T-e,e];assert rec['groups']==gsize and rec['high_counts']==[b,b+1]
  sizes=[[l-int(K)+j,int(K)-j,r-j,j]for j in [b,b+1]];assert sizes==rec['category_sizes'];charges=[-fl,1-fl,-fh,1-fh];assert list(map(F,rec['charges']))==charges
  group=[0]*gsize[0]+[1]*gsize[1];available=[[i for i,v in enumerate(sizes[g])if v]for g in group];allorbits={j:{}for j in (k,k+1)};qforms={j:F(0)for j in (k,k+1)};pot=[]
  for g in range(2):
   raw=list(map(F,[1,3,-2,5]));mean=sum(n*x for n,x in zip(sizes[g],raw))/m;pot.append([x-mean for x in raw])
  for word in product(*available):
   j=sum(i>=2 for i in word)
   if j not in allorbits:continue
   mass=m-h if j==k else h
   if not mass:continue
   labeled=1;counts=[0]*8
   for t,i in enumerate(word):counts[4*group[t]+i]+=1;labeled*=sizes[group[t]][i]
   weight=F(mass*labeled,comb(T,j)*r**j*l**(T-j));c=tuple(counts);allorbits[j][c]=allorbits[j].get(c,F(0))+weight;qforms[j]+=weight*sum(pot[group[t]][i]for t,i in enumerate(word))**2
  total=0
  assert len(rec['layers'])==1+int(h>0) and rec['total_variables']==rec['potential_variables']+rec['margin_dual_variables']==8*(1+len(rec['layers']))<=24
  for layer in rec['layers']:
   j=layer['layer'];mass=m-h if j==k else h;assert layer['mass']==mass
   archived={tuple(o['counts']):F(o['uniform_mass'])for o in layer['orbits']};assert len(archived)==len(layer['orbits']) and archived==allorbits[j];assert sum(archived.values())==mass;total+=len(archived)
   u=[F((T-j)*mass,T*l),F(j*mass,T*r)];rhs=[gsize[g]*sizes[g][z]*u[int(z>=2)]for g in range(2)for z in range(4)];assert rhs==list(map(F,layer['margins']))
   for i in range(8):assert sum(c[i]*w for c,w in archived.items())==rhs[i]
   assert sum(w*sum(c[4*g+i]*pot[g][i]for g in range(2)for i in range(4))**2 for c,w in archived.items())==qforms[j]
  out.append(dict(parameters=rec['parameters'],orbits=total,total_variables=rec['total_variables'],canonical_norm=str(T*(l*fl*(1-fl)+r*fh*(1-fh))),quadratic_forms=[str(qforms[j])for j in(k,k+1)]))
 return dict(status='PASS',cases=out,scope='orbit and quadratic-form identities only; no quantifier elimination executed')
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
