"""Symbolic CH positivity attempt on a relaxed polygon with integer cutoffs.

Five variables: n, ratio-strip T, simplex u,v, contrast lambda. The domain
uses 5/3<=mu2<=2, 1<=mu1<=2 and integer cutoffs f,d=1-g.
The initial relaxed polygon attempt is preserved in polynomial_attempt.json.
"""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import comb,factorial
from pathlib import Path
from time import monotonic
import argparse,json,signal
DIMS=5;ZERO=(0,)*DIMS


def clean(p):return {k:v for k,v in p.items() if v}

def C(x):return {ZERO:F(x)} if x else {}

def X(i):return {tuple(int(i==j) for j in range(DIMS)):F(1)}

def add(*ps):
 r={}
 for p in ps:
  for k,v in p.items():r[k]=r.get(k,F(0))+v
 return clean(r)

def scale(p,c):return clean({k:v*c for k,v in p.items()})

def mul(*ps):
 r=C(1)
 for p in ps:
  z={}
  for i,a in r.items():
   for j,b in p.items():
    k=tuple(x+y for x,y in zip(i,j));z[k]=z.get(k,F(0))+a*b
  r=clean(z)
 return r

def power(p,k):return mul(*([p]*k))

def sub(a,b):return add(a,scale(b,-1))

def divide_n(p,exponent):
 r={}
 for k,v in p.items():
  if k[0]<exponent:raise ValueError('unremoved denominator')
  r[(k[0]-exponent,)+k[1:]]=v
 return r

def derivative(p):return clean({k[:-1]+(k[-1]-1,):v*k[-1] for k,v in p.items() if k[-1]})

def build(sign,orientation,triangle,details=False):
 n,t,u,v,z=[X(i) for i in range(DIMS)];q=add(C(1),t)
 l,r=(mul(q,n),n) if orientation==0 else (n,mul(q,n))
 m=add(l,r);lr=mul(l,r);H=scale(mul(q,n),18);K=5 if sign==1 else 4
 F0,D0=(C(6*K),scale(q,6*K)) if orientation==0 else (scale(q,6*K),C(6*K))
 vertices=[(F0,D0),(scale(D0,2),D0),(scale(mul(q,n),12),scale(mul(q,n),6)),(scale(mul(q,n),14),scale(mul(q,n),10)),(scale(mul(q,n),2),scale(mul(q,n),4)),(F0,scale(F0,2))]
 p0,p1,p2=(vertices[0],vertices[triangle+1],vertices[triangle+2])
 f,d=(add(p0[j],mul(u,sub(p1[j],p0[j])),mul(v,sub(p2[j],p0[j]))) for j in range(2));g=sub(H,d)
 y=sub(C(1),power(z,2));yz=mul(y,z);z2=power(z,2);delta=F(2*sign,3)
 an=add(mul(l,f),scale(H,F(sign,3)));bn=sub(mul(r,g),scale(H,F(sign,3)))
 norm=add(scale(an,2),bn,scale(H,sign),scale(mul(r,H,y,y),2),scale(mul(bn,yz),4),mul(add(scale(bn,2),an,scale(H,-sign)),z2))
 Q1=add(mul(lr,add(mul(sub(scale(H,2),scale(add(f,g),2)),y),add(scale(f,6),scale(g,3),scale(H,-3)),scale(mul(f,yz),2))),
        scale(mul(H,sub(mul(add(l,scale(r,2)),y),scale(mul(r,yz),2))),delta))
 Q2=add(mul(lr,add(mul(H,y,y),scale(mul(add(f,g),y),2),mul(sub(scale(H,4),scale(add(f,g),2)),z),sub(scale(add(f,g),2),scale(H,2)),mul(add(scale(f,4),scale(g,6),scale(H,-4)),yz),mul(add(scale(f,3),scale(g,6),scale(H,-5)),z2))),
        scale(mul(H,sub(mul(add(r,scale(l,2)),add(y,scale(z,-1),C(1))),mul(r,yz))),delta))
 group=add(mul(add(mul(l,f),scale(mul(r,g),-1),scale(H,F(-sign,3))),sub(C(1),z)),mul(r,H,y))
 typ=add(mul(lr,add(sub(g,scale(f,2)),scale(mul(H,y),2),mul(sub(scale(g,2),f),z))),scale(mul(sub(l,r),H,sub(C(1),z)),delta))
 t1,t2=scale(sub(scale(l,2),r),F(1,3)),scale(sub(scale(r,2),l),F(1,3))
 Apoly=add(scale(mul(m,l,l,r,r,H,norm),18),scale(mul(m,lr,H,add(mul(t1,Q1),mul(t2,Q2))),-18),scale(mul(l,l,r,r,group,group),-18),scale(mul(m,m,typ,typ),-2))
 Bpoly=add(scale(mul(an,sub(H,f)),2),mul(add(bn,scale(H,sign)),sub(H,g)),scale(mul(H,H,y),F(-2*sign,3)),mul(z,add(scale(mul(bn,sub(H,g)),2),mul(sub(an,scale(H,sign)),sub(H,f)))))
 aa,bb=divide_n(Apoly,6),divide_n(Bpoly,1)
 critical=sub(scale(mul(derivative(bb),aa),2),mul(bb,derivative(aa)))
 return (critical,aa,bb) if details else critical


def shift(p,minimum):
 r={}
 for k,v in p.items():
  for j in range(k[0]+1):
   e=(j,)+k[1:];r[e]=r.get(e,F(0))+v*comb(k[0],j)*minimum**(k[0]-j)
 return clean(r)


@lru_cache(maxsize=None)
def triangle_weights(u,v,degree):
 denominator=comb(degree,u+v)*comb(u+v,u)
 return tuple((a,b,F(comb(a,u)*comb(b,v),denominator)) for a in range(u,degree+1) for b in range(v,degree+1-a))


@lru_cache(maxsize=None)
def interval_weights(j,degree):return tuple((i,F(comb(i,j),comb(degree,j))) for i in range(j,degree+1))


def convert(poly,lambda_degree=4,simplex_degree=4):
 degrees=(max(k[0] for k in poly),max(k[1] for k in poly),simplex_degree,lambda_degree)
 result={}
 for (n,t,u,v,z),value in poly.items():
  for nt,ct in interval_weights(t,degrees[1]):
   for nu,nv,cs in triangle_weights(u,v,degrees[2]):
    for nz,cz in interval_weights(z,degrees[3]):
     key=(n,nt,nu,nv,nz);result[key]=result.get(key,F(0))+value*ct*cs*cz
 expected=(degrees[0]+1)*(degrees[1]+1)*(degrees[2]+1)*(degrees[2]+2)//2*(degrees[3]+1)
 return degrees,result,expected


def evaluate(poly,point):
 return sum(v*__import__('math').prod(a**b for a,b in zip(point,k)) for k,v in poly.items())


def main():
 signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--minimum-size',type=int,default=15);parser.add_argument('--lambda-degree',type=int,default=4);parser.add_argument('--simplex-degree',type=int,default=4);parser.add_argument('--single',action='store_true');parser.add_argument('--output',type=Path,default=Path(__file__).with_name('polygon_attempt.json'));args=parser.parse_args()
 started=monotonic();rows=[]
 for sign in (-1,1):
  for orientation in (0,1):
   for triangle in range(4):
    poly=build(sign,orientation,triangle);shifted=shift(poly,args.minimum_size);degrees,coeffs,count=convert(shifted,args.lambda_degree,args.simplex_degree)
    bad=[(list(k),str(v)) for k,v in sorted(coeffs.items()) if v<0]
    item={'s':sign,'orientation':orientation,'triangle':triangle,'terms':len(poly),'degrees':list(degrees),'coefficient_count':count,'negative_count':len(bad),'negative':bad[:30],'minimum':str(min(coeffs.values()))}
    rows.append(item);print(sign,orientation,triangle,len(poly),degrees,len(bad),flush=True)
    if args.single:break
   if args.single:break
  if args.single:break
 result={'status':'ATTEMPT','scope':'unverified symbolic positivity attempt, negative coefficients do not imply a stationary counterexample','minimum_size':args.minimum_size,'lambda_degree':args.lambda_degree,'simplex_degree':args.simplex_degree,'rows':rows,'elapsed_seconds':monotonic()-started}
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print('seconds',result['elapsed_seconds'],flush=True)


if __name__=='__main__':main()
