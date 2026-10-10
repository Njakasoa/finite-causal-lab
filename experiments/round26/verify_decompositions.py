"""Independent checker of integer-table decompositions and layer marginals."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,sys

def verify(doc):
 assert doc['schema']=='finite-causal/cube-decompositions-v1';corners=list(product(range(2),repeat=3));out=[]
 for rec in doc['cases']:
  m,T,r,q=rec['parameters'];l=m-r;k,h=divmod(T*r,m);mass=(m-h)*q+r*(k+1-T);dl=F((T-k)*mass,T*l);dh=F(k*mass,T*r);f=F(rec['f']);assert dl%1==dh%1==f and 0<f<1
  a=int(r*f);eta=r*f-a;C=T*eta;L=T*f;assert C==rec['C']and L==rec['L']and eta==F(rec['eta'])and C.denominator==L.denominator==1
  assert [row['layer']for row in rec['layers']]==[k,k+1];sizes=[]
  for layer in rec['layers']:
   j=layer['layer'];x=list(map(F,layer['target']));vs=layer['vertices'];ws=list(map(F,layer['weights']));assert len(vs)==len(ws)and sum(ws)==1 and min(ws)>=0
   assert len(set(tuple(v)for v in vs))==len(vs)
   for v in vs:
    assert len(v)==8 and all(isinstance(z,int)and z>=0 for z in v)
    assert [sum(v)]+[sum(z*c[i]for z,c in zip(v,corners))for i in range(3)]==[T,C,j,L]
   assert all(sum(w*v[i]for w,v in zip(ws,vs))==x[i]for i in range(8))
   for i,(g,hi,up)in enumerate(corners):
    modes=C if g else T-C;size=(a+g if up else r-a-g)if hi else(m*f-a-g if up else l-m*f+a+g)
    expected=F(modes*(j if hi else T-j),T*(r if hi else l))*size;assert x[i]==expected
   odd=sum(z for z,c in zip(x,corners)if sum(c)%2);assert odd==F(layer['odd_mass'])
   assert odd>=int(C+j+L)%2 and T-odd>=int(T-C-j-L)%2
   formula=F(T,2)*(1-(1-2*eta)*(1-F(2*j,T))*(1-2*f))+2*eta*(1-eta)*(F(j,r)+F(T-j,l));assert odd==formula
   assert layer['positive']==sum(w>0 for w in ws)<=5;sizes.append(dict(layer=j,vertices=len(vs),positive=layer['positive'],odd_mass=str(odd)))
  out.append(dict(parameters=rec['parameters'],layers=sizes))
 return dict(status='PASS',cases=out)
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
