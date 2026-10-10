"""Independent elimination and matrix identities; no constructor imports."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json,sys

def det(a):
 a=[list(map(F,row))for row in a];d=F(1)
 for j in range(len(a)):
  i=next((i for i in range(j,len(a))if a[i][j]),None)
  if i is None:return F(0)
  if i!=j:a[i],a[j]=a[j],a[i];d=-d
  p=a[j][j];d*=p;a[j]=[x/p for x in a[j]]
  for i in range(j+1,len(a)):
   p=a[i][j];a[i]=[x-p*y for x,y in zip(a[i],a[j])]
 return d

def verify(doc):
 assert doc['schema']=='finite-causal/cube-parity-v1'
 corners=[tuple(x)for x in doc['corners']];assert corners==list(product(range(2),repeat=3))
 assert [tuple(b['ids'])for b in doc['bases']]==list(combinations(range(8),4));counts={0:0,1:0,2:0};exceptional=[]
 for b in doc['bases']:
  ids=b['ids'];a=[[1]*4]+[[corners[i][k]for i in ids]for k in range(3)];d=det(a);assert d==b['determinant'];counts[abs(d)]+=1
  if abs(d)==2:exceptional.append(ids);assert len({sum(corners[i])%2 for i in ids})==1
 assert counts=={0:12,1:56,2:2} and [p['ids']for p in doc['parity_bases']]==exceptional
 rays=0;modular=0
 for p in doc['parity_bases']:
  ids=p['ids'];a=[[1]*4]+[[corners[i][k]for i in ids]for k in range(3)];inv=[list(map(F,row))for row in p['inverse']]
  assert all(sum(a[i][k]*inv[k][j]for k in range(4))==int(i==j)for i in range(4)for j in range(4))
  assert [ray['entering']for ray in p['rays']]==[i for i in range(8)if i not in ids]
  for ray in p['rays']:
   slopes=list(map(F,ray['slopes']));v=(1,)+corners[ray['entering']]
   assert all(sum(a[i][k]*slopes[k]for k in range(4))==-v[i]for i in range(4))
   assert set(slopes)<={F(-1,2),F(1,2)} and min(slopes)<0;rays+=1
  assert [tuple(x['rhs'])for x in p['modular']]==list(product(range(2),repeat=4))
  for rec in p['modular']:
   rhs=rec['rhs'];x=list(map(F,rec['coordinates']));assert all(sum(a[i][k]*x[k]for k in range(4))==rhs[i]for i in range(4))
   integral=all(v.denominator==1 for v in x);assert integral==rec['integral']
   if not integral:
    assert all(v.denominator==2 for v in x)
    for ray in p['rays']:assert all((v+F(s)).denominator==1 for v,s in zip(x,ray['slopes']))
   modular+=1
 bad=doc['counterexample'];w=list(map(F,bad['weights']));assert min(w)>=0
 assert [sum(w)]+[sum(x*c[k]for x,c in zip(w,corners))for k in range(3)]==bad['rhs']==[2,1,1,1]
 assert sum(x for x,c in zip(w,corners)if sum(c)%2==bad['forbidden_parity'])==0 and sum(bad['rhs'][1:])%2==1
 return dict(status='PASS',bases=70,determinant_counts=counts,rays=rays,modular_classes=modular,nonintegral_margins_counterexample=True)
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
