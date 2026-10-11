"""Exact count-model audit of Claude49's correction-free extreme obstruction."""
from pathlib import Path
from fractions import Fraction as F
from copy import deepcopy
import argparse,json,signal,time
from count_model import build,cell_row
N=8

def const(v):return {(0,)*N:F(v)} if v else {}
def var(i):
 k=[0]*N;k[i]=1;return {tuple(k):F(1)}
def add(*ps):
 out={}
 for p in ps:
  for k,v in p.items():out[k]=out.get(k,F(0))+v
 return {k:v for k,v in out.items() if v}
def scale(p,c):return {k:v*c for k,v in p.items() if v*c}
def mul(*ps):
 out=const(1)
 for p in ps:
  new={}
  for k,v in out.items():
   for l,w in p.items():
    j=tuple(a+b for a,b in zip(k,l));new[j]=new.get(j,F(0))+v*w
  out={k:v for k,v in new.items() if v}
 return out
def sub(p,q):return add(p,scale(q,-1))
def lift(p):return {k+(0,0):v for k,v in p.items()}
def dot(p,q):return add(*(mul(a,b) for a,b in zip(p,q)))
def audit(s):
 al,r,p,q,la,nu,X,theta=[var(i) for i in range(N)];one=const(1);T=add(p,q);cp=sub(scale(q,2),p);hp=sub(scale(p,2),q);eps=sub(one,r);aux=add(al,scale(q,s));als=sub(al,scale(p,s));rs=add(r,scale(q,s));sig4=scale(sub(aux,scale(eps,3)),2)
 o=build(s,'high');M=[[lift(x) for x in row] for row in o['M']];b=list(map(lift,o['b']));tau=lift(o['tau']);v=[X,mul(X,sub(one,mul(la,nu))),mul(la,X),mul(nu,X),X]
 zrow=sub(dot(M[2],v),mul(r,dot(M[1],v)));rhs=sub(b[2],mul(r,b[1]));assert rhs==scale(mul(p,r,eps),6)
 directions=[[(1,'cube',(1,0,0)),(-1,'cube',(0,1,0)),(-1,'cube',(0,0,1)),(1,'cube',(0,1,1)),(1,'line',(0,1)),(-1,'line',(1,1))],[(-1,'line',(1,0)),(1,'line',(2,0)),(1,'line',(0,1)),(-1,'line',(1,1))]]
 for cells,expected in zip(directions,[mul(tau,X,sub(r,nu)),{}]):
  actual={}
  for sign,kind,indices in cells:
   row=cell_row(1,kind,indices);value=add(*(scale(x,c) for x,c in zip(v,row)))
   actual=add(actual,scale(mul(tau,sub(const(row[2]),scale(r,row[1])),value),-sign))
  assert actual==expected
 residual=add(zrow,mul(tau,theta,X,sub(r,nu)),scale(mul(T,rhs),-3))
 Sz=add(mul(X,add(const(4),scale(eps,2),scale(aux,-2),scale(mul(nu,als),-2))),mul(sub(one,nu),sub(const(6),scale(eps,8)),la,X))
 phi=add(mul(cp,add(scale(mul(r,X),2),scale(mul(r,la,X),4),scale(mul(theta,nu,X),-1))),mul(hp,add(Sz,scale(mul(r,nu,la,X),8))),scale(mul(p,r),-6))
 W=add(mul(cp,r),scale(mul(hp,sub(const(3),aux)),F(2,3)))
 fact=add(mul(sub(scale(X,3),const(2)),W),scale(mul(cp,X,add(mul(r,sub(one,scale(la,4))),mul(theta,nu))),-1),scale(mul(hp,add(mul(X,add(scale(sub(one,nu),F(1,2)),scale(mul(nu,als),2),mul(sub(const(F(1,4)),la),add(const(6),scale(eps,-8),scale(nu,2))))),scale(sig4,F(2,3)))),-1))
 assert phi==fact,'Phi signed decomposition'
 claimed=scale(mul(T,sub(mul(eps,phi),mul(cp,r,sub(scale(als,2),theta),sub(one,nu),X))),3)
 assert residual==claimed,'normalized physical residual identity'
 u=[mul(q,al),p,mul(p,r),scale(mul(q,als),-1),scale(mul(p,rs),-1)];w=[scale(al,-2),const(2),scale(r,2),scale(als,-1),rs]
 assert sub(u[2],mul(r,u[1]))=={} and sub(w[2],mul(r,w[1]))=={}
 # Directly verify the true soft cube111 mass and both secondary identities.
 assert sig4==lift(o['soft_weights'][3])
 mu2=add(al,scale(r,2),scale(p,F(-s,3)),scale(q,F(2*s,3)))
 assert mu2==add(const(2),scale(als,F(1,3)),scale(sig4,F(1,3)))
 v0=add(scale(al,6),scale(r,3),scale(p,-2*s),scale(q,s),const(-3))
 assert add(one,scale(v0,-1),scale(als,2))==add(one,scale(al,-3),scale(sig4,F(-1,2)))
 assert add(scale(cp,2),scale(hp,4))==scale(p,6)
 # Mutation tests exercise the actual identities, not a saved digest alone.
 rejected=[]
 for name,changed in [('wrong correction sign',add(fact,scale(mul(cp,X,theta,nu),2))),('lost soft mass term',add(fact,scale(mul(hp,sig4),F(2,3)))),('wrong threshold X',add(fact,W)),('lost hard mass term',scale(mul(T,eps,phi),3))]:
  target=claimed if name=='lost hard mass term' else phi
  if changed!=target:rejected.append(name)
  else:raise AssertionError(name)
 return dict(s=s,identities=11,mutations_rejected=rejected,residual_terms=len(residual),scope='Generic rational polynomial identities from category-count model45 adapted to twoA; no sampled substitution used.')

def main():
 signal.alarm(120);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_name('verification.json'));args=parser.parse_args();rows=[audit(s) for s in (-1,1)]
 result=dict(status='PASS',records=rows,polynomial_identities=22,mutations=8,scope='Algebra of the manual extreme obstruction independently reconstructed. Sign proof requires positive populations, nonnegative specified masses, lambda<=1/4, 0<=nu<=1 and X>0; then stationarity forces X>=2/3.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
