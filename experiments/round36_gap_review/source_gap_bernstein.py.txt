"""Symbolic attempt: Bernstein positivity for the four rare/rare gaps."""
from fractions import Fraction as F
from math import comb
from itertools import product
from pathlib import Path
import json,signal
# Variables: N=r-3>=0, T=l/r-1 in[0,1], u,v on unit triangle.
zero=(0,0,0,0)
def C(x):return {zero:F(x)}if x else{}
def X(i):return {tuple(int(j==i)for j in range(4)):F(1)}
def add(*args):
 d={}
 for a in args:
  for k,v in a.items():d[k]=d.get(k,F(0))+v
 return {k:v for k,v in d.items()if v}
def scale(a,c):return {k:v*c for k,v in a.items()if v*c}
def mul(*args):
 d=C(1)
 for a in args:
  e={}
  for k,v in d.items():
   for j,w in a.items():
    z=tuple(x+y for x,y in zip(k,j));e[z]=e.get(z,F(0))+v*w
  d={k:v for k,v in e.items()if v}
 return d
def build(sign,triangle,lower=F(1,3)):
 r=add(C(3),X(0));t=add(C(1),X(1));m=add(t,C(1))
 f=add(scale(X(2),F(1,2)),scale(X(3),F(1,3)));g=scale(X(3),F(1,3))
 if triangle:f,g=g,f
 K=add(mul(t,f),g);A=add(scale(m,2),scale(K,-3));B=add(scale(t,3),scale(mul(m,add(f,mul(t,g))),-1))
 D=add(scale(mul(r,r,t,A,B),3),scale(mul(m,m,m),-2))
 diff=add(g,scale(f,-1));one_minus=add(C(1),scale(f,-1),scale(g,-1))
 C1=scale(mul(r,t,diff,add(mul(m,K),scale(mul(t,t),-1),t,C(-1))),6*sign)
 R2=mul(m,diff,add(scale(mul(t,A,one_minus,r,r),3),scale(m,-2)))
 low=mul(D,add(C(6-12*lower),scale(f,-6)));high=mul(D,add(C(6-12*lower),scale(g,-6)))
 return [add(low,scale(C1,3),scale(R2,-6)),add(high,scale(C1,3),scale(mul(t,R2),6)),add(low,scale(C1,-6),scale(R2,-6)),add(high,scale(C1,-6),scale(mul(t,R2),6))]

def bernstein(poly):
 degree_t=max((k[1]for k in poly),default=0);degree_uv=max((k[2]+k[3]for k in poly),default=0);degree_n=max((k[0]for k in poly),default=0)
 values=[]
 for n in range(degree_n+1):
  for t in range(degree_t+1):
   for a in range(degree_uv+1):
    for b in range(degree_uv+1-a):
     value=F(0)
     for (ni,ti,ui,vi),c in poly.items():
      if ni==n and ti<=t and ui<=a and vi<=b:
       value+=c*F(comb(t,ti),comb(degree_t,ti))*F(comb(a,ui)*comb(b,vi),comb(degree_uv,ui+vi)*comb(ui+vi,ui))
     values.append(((n,t,a,b),value))
 return values
if __name__=='__main__':
 signal.alarm(470);results=[]
 for sign,triangle in product((-1,1),range(2)):
  for gap,poly in zip(('x','z','u','w'),build(sign,triangle)):
   values=bernstein(poly);bad=[(k,str(v))for k,v in values if v<0]
   results.append(dict(sign=sign,triangle=triangle,gap=gap,coefficients=len(values),negative=bad))
 doc=dict(scope='symbolic positivity attempt, inspect negative coefficients before claiming proof',results=results)
 Path(__file__).with_name('gap_bernstein_attempt.json').write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
 print(json.dumps(dict(total=sum(x['coefficients']for x in results),negative=sum(len(x['negative'])for x in results),failed_blocks=[(x['sign'],x['triangle'],x['gap'],len(x['negative']))for x in results if x['negative']]),indent=2))
