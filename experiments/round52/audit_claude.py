"""Exact selected audit: reduced transport costs, not all Claude52 assertions."""
from itertools import product
from pathlib import Path
import argparse,json,time,signal
HERE=Path(__file__).resolve().parent

def add(*ps):
 d={}
 for p in ps:
  for k,v in p.items():d[k]=d.get(k,0)+v
 return {k:v for k,v in d.items()if v}
def scale(p,c):return {k:v*c for k,v in p.items()if v*c}
def mul(*ps):
 d={(0,0,0):1}
 for p in ps:
  n={}
  for a,v in d.items():
   for b,w in p.items():
    k=tuple(x+y for x,y in zip(a,b));n[k]=n.get(k,0)+v*w
  d={k:v for k,v in n.items()if v}
 return d
X={(1,0,0):1};Z={(0,1,0):1};U={(0,0,1):1}
X2=mul(X,X);ZU=mul(Z,U);ZX=mul(Z,X);UX=mul(U,X)

def check():
 identities=0
 for case,triangle in product((1,2),('low','high')):
  # y=(k X^2 - zu)/X; all comparisons multiplied by positive X.
  Y=add(scale(X2,0 if case==1 else 2),scale(ZU,-1))
  for i,j,k in product(range(2),repeat=3):
   cost=add(scale(ZX,i*j),scale(UX,i*k),scale(ZU,j*k));dual=scale(ZU,-1+i+j+k)
   expected={(0,0,0):ZU,(1,1,0):mul(Z,add(X,scale(U,-1))),(1,0,1):mul(U,add(X,scale(Z,-1))),(1,1,1):add(mul(X,add(Z,U)),scale(ZU,-1))}.get((i,j,k),{})
   assert add(cost,scale(dual,-1))==expected;identities+=1
  for n,k in product(range(3),range(2)):
   cost=add(scale(mul(X,X2),int(n==2)+n*k),scale(mul(X,Y),-n))
   dual=add(scale(mul(X,ZU),n),scale(mul(X,X2),0 if case==1 else -3+2*k))
   table=({(2,0):1,(1,1):1,(2,1):3}if case==1 else{(0,0):3,(1,0):1,(0,1):1})
   assert add(cost,scale(dual,-1))==scale(mul(X,X2),table.get((n,k),0));identities+=1
  for i,j,k in product(range(2),repeat=3):
   cost=add(scale(ZX,i*j+i*k),scale(X2,j*k))
   dual=scale(ZX,-1+i+j+k)if triangle=='low'else add(scale(X2,-1+j+k),scale(ZX,i))
   table=({(0,0,0):ZX,(0,1,1):add(X2,scale(ZX,-1)),(1,1,1):X2}if triangle=='low'else{(0,0,0):X2,(1,0,0):add(X2,scale(ZX,-1)),(1,1,1):ZX})
   assert add(cost,scale(dual,-1))==table.get((i,j,k),{});identities+=1
  for n,k in product(range(3),range(2)):
   cost=add(scale(mul(X,Z,Z),int(n==2)),scale(mul(Z,Y),n),scale(mul(X,ZU),n*k))
   lam=add(mul(X,Z,Z),scale(mul(Z,Y),2),scale(mul(X,ZX),-2))if case==1 else{}
   dual=add(lam,scale(mul(X,ZX),n),scale(mul(X,ZU),2*k if case==1 else 0))
   if case==1:
    table={(0,0):mul(Z,add(scale(X2,2),scale(ZX,-1),scale(Y,-2))),
           (1,0):mul(Z,add(X2,scale(ZX,-1),scale(Y,-1))),
           (0,1):mul(Z,add(scale(X2,2),scale(ZX,-1),scale(mul(U,add(X,scale(Z,-1))),-2))),
           (1,1):mul(Z,add(X,scale(Z,-1)),add(X,scale(U,-1)))}
   else:
    table={(1,0):mul(Z,add(X2,scale(ZU,-1))),
           (1,1):mul(Z,add(X2,scale(ZU,-1),UX)),
           (2,0):mul(Z,add(ZX,scale(X2,2),scale(ZU,-2))),
           (2,1):add(mul(Z,add(ZX,scale(X2,2),scale(ZU,-2))),scale(mul(X,ZU),2))}
   assert add(cost,scale(dual,-1))==table.get((n,k),{});identities+=1
  # v dot g = 2(Xy+zu) or 2(Xy+zu-2X²).
  assert add(scale(Y,2),scale(ZU,2),scale(X2,0 if case==1 else -4))=={};identities+=1
 return identities

def main():
 signal.alarm(540);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'claude_verification.json');args=p.parse_args();n=check()
 d=dict(status='PASS_SELECTED_IDENTITIES',polynomial_identities=n,supports=4,scope='Reduced transport costs and v dot g only. Mass restrictions and stationarity equations not certified.',omissions=['Claude case2 soft-line21 slack omitted from displayed list; reconstructed positive here.'],unverified=['Lemmas A and B','Full reduced stationarity equations','Claimed margin witness windows','Any universal exclusion'],elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps(d,indent=2))
if __name__=='__main__':main()
