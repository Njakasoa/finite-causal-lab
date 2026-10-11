"""Construct exact corner polynomials on the population-shifted rare domain."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import comb
import json,signal,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round36'))
from gap_bernstein import C,X,add,scale,mul

def neg(p):return scale(p,-1)
def power(p,n):return mul(*([p]*n))
def sub(a,b):return add(a,neg(b))
def build(triangle):
 l,r,u,v=[X(i)for i in range(4)];m=add(l,r);lr=mul(l,r);H=scale(lr,6)
 fbase=scale(r,10);gbase=scale(l,8)
 if triangle==0:
  fn=add(fbase,mul(u,sub(mul(sub(scale(r,3),C(4)),l),fbase)),mul(v,sub(scale(lr,2),fbase)))
  gn=add(gbase,mul(v,sub(scale(lr,2),gbase)))
 else:
  fn=add(fbase,mul(v,sub(scale(lr,2),fbase)))
  gn=add(gbase,mul(u,sub(mul(sub(scale(l,3),C(5)),r),gbase)),mul(v,sub(scale(lr,2),gbase)))
 K=add(mul(l,fn),mul(r,gn));A=sub(scale(mul(m,H),2),scale(K,3))
 B=sub(scale(mul(lr,H),3),mul(m,add(mul(r,fn),mul(l,gn))))
 D=sub(scale(mul(lr,A,B),3),scale(mul(power(m,3),H,H),2))
 n1=scale(mul(lr,sub(gn,fn),sub(mul(m,K),mul(add(mul(l,l),neg(lr),mul(r,r)),H))),6)
 n2=mul(m,sub(gn,fn),sub(scale(mul(lr,A,add(H,neg(fn),neg(gn))),3),scale(mul(m,H,H),2)))
 xn=add(scale(mul(sub(H,fn),D),2),mul(H,n1),scale(mul(r,n2),-2))
 zn=add(scale(mul(sub(H,gn),D),2),mul(H,n1),scale(mul(l,n2),2))
 un=add(scale(mul(sub(H,fn),D),2),scale(mul(H,n1),-2),scale(mul(r,n2),-2))
 wn=add(scale(mul(sub(H,gn),D),2),scale(mul(H,n1),-2),scale(mul(l,n2),2))
 c=sub(scale(l,2),r);h=sub(scale(r,2),l);om=sub(scale(lr,9),mul(m,m))
 Y=add(mul(add(scale(mul(lr,fn),-3),neg(mul(r,H))),xn),mul(sub(scale(mul(lr,gn),3),mul(l,H)),zn),mul(sub(scale(mul(lr,fn),3),scale(mul(r,H),2)),un),mul(add(scale(mul(lr,gn),-3),scale(mul(l,H),-2)),wn))
 base=add(scale(mul(om,Y),2),scale(mul(m,lr,H,H,D),72))
 U1=[add(scale(mul(lr,fn),6),scale(mul(r,H),2)),add(scale(mul(lr,add(H,neg(gn),scale(fn,-2))),6),scale(mul(m,H),2))]
 L1=[neg(U1[0]),add(scale(mul(lr,add(scale(fn,2),gn,neg(H))),3),scale(mul(m,H),2))]
 U2=[sub(scale(mul(lr,gn),6),scale(mul(l,H),2)),sub(scale(mul(lr,add(H,neg(fn),scale(gn,-2))),6),scale(mul(m,H),2))]
 L2=[neg(U2[0]),sub(scale(mul(lr,add(fn,scale(gn,2),neg(H))),3),scale(mul(m,H),2))]
 rows=[]
 for side,pair in [('min',(U1,L2)),('max',(L1,U2))]:
  for i,j in product(range(2),repeat=2):
   raw=add(base,scale(mul(m,c,xn,pair[0][i]),-3),scale(mul(m,h,zn,pair[1][j]),3))
   # Want positive polynomials in both cases: minus minimum, plus maximum.
   if side=='min':raw=neg(raw)
   shift=tuple(min(k[t]for k in raw)for t in range(4))
   assert shift[2:]==(0,0)
   reduced={tuple(k[t]-shift[t]for t in range(4)):v for k,v in raw.items()}
   rows.append(dict(side=side,i=i,j=j,monomial_factor=shift,poly=reduced))
 return rows

def substitute(poly,region):
 n,t=X(0),X(1)
 if region=='center':l=add(C(5),scale(n,2),t);r=add(C(4),n,scale(t,2))
 elif region=='right':l=add(C(5),scale(t,3),scale(n,2));r=add(C(4),n)
 else:l=add(C(5),n);r=add(C(4),scale(t,6),scale(n,2))
 cache={};out={}
 for k,a in poly.items():
  key=k[:2]
  if key not in cache:cache[key]=mul(power(l,k[0]),power(r,k[1]))
  part={ (e[0],e[1],k[2],k[3]):a*b for e,b in cache[key].items()}
  out=add(out,part)
 return out

def bernstein(poly,region):
 dn=max(k[0]for k in poly);dt=max(k[1]for k in poly);du=max(k[2]+k[3]for k in poly)
 out=[]
 for n,t,a in product(range(dn+1),range(dt+1),range(du+1)):
  for b in range(du+1-a):
   value=F(0)
   for (ni,ti,ui,vi),co in poly.items():
    if ni!=n or ui>a or vi>b:continue
    if region=='center':
     if ti!=t:continue
     fac=F(1)
    else:
     if ti>t:continue
     fac=F(comb(t,ti),comb(dt,ti))
    value+=co*fac*F(comb(a,ui)*comb(b,vi),comb(du,ui+vi)*comb(ui+vi,ui))
   out.append(((n,t,a,b),value))
 return (dn,dt,du),out

def encode(poly):return [[list(k),str(v)]for k,v in sorted(poly.items())]
if __name__=='__main__':
 signal.alarm(470);folder=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).resolve().parent
 folder.mkdir(parents=True,exist_ok=True)
 allrows=[];generic=[]
 for triangle in range(2):
  for row in build(triangle):
   generic.append(dict(triangle=triangle,**{k:v for k,v in row.items()if k!='poly'},power=encode(row['poly'])))
   for region in ('center','right','left'):
    poly=substitute(row['poly'],region);degrees,values=bernstein(poly,region)
    bad=[(list(k),str(v))for k,v in values if v<0]
    item=dict(triangle=triangle,region=region,side=row['side'],i=row['i'],j=row['j'],degrees=degrees,coefficients=len(values),minimum=str(min(v for k,v in values)),negative=bad)
    allrows.append(item)
    print(triangle,region,row['side'],row['i'],row['j'],degrees,len(poly),len(bad),flush=True)
 (folder/'corner_polynomials.json').write_text(json.dumps(generic,indent=2,sort_keys=True)+'\n')
 (folder/'corner_attempt.json').write_text(json.dumps(dict(scope='symbolic attempt; negative Bernstein coefficients are not counterexamples',rows=allrows),indent=2,sort_keys=True)+'\n')
