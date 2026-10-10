"""Finite exact controls of BX oracles; no KP, ellipsoid or KLL implementation."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round28.build_orbits import build_case
from experiments.round21_escape.search import LinearProgram,rref

def solve(A,b):
 rows,rhs,piv=rref(A,b);x=[F(0)]*len(A[0])
 for row,y,i in zip(rows,rhs,piv):x[i]=y
 return x

def transport(layer,p):
 counts=[o['counts']for o in layer['orbits']];cost=[sum(a*b for a,b in zip(c,p))**2 for c in counts];A=[[F(c[i])for c in counts]for i in range(8)]
 lp=LinearProgram(A,layer['margins']);w,value,_=lp.maximize([-v for v in cost]);basis=lp.last_basis
 dual=solve([[F(x)for x in counts[j]]for j in basis],[cost[j]for j in basis])
 assert all(sum(a*b for a,b in zip(c,dual))<=v for c,v in zip(counts,cost))
 return dict(layer=layer['layer'],counts=counts,weights=w,dual=dual,value=-value)

def evaluate(doc,p):
 layers=[transport(layer,p)for layer in doc['layers']];m,T,r,q=doc['parameters'];K=[doc['groups'][i//4]*doc['category_sizes'][i//4][i%4]for i in range(8)];delta=[doc['charges'][i%4]for i in range(8)]
 value=2*sum(n*d*x for n,d,x in zip(K,delta,p))-T*sum(n*x*x for n,x in zip(K,p))+sum(layer['value']for layer in layers)
 grad=[2*n*(d-T*x)for n,d,x in zip(K,delta,p)]
 for layer in layers:
  for c,w in zip(layer['counts'],layer['weights']):
   s=sum(a*b for a,b in zip(c,p))
   for i in range(8):grad[i]+=2*w*c[i]*s
 return dict(potential=p,layers=layers,value=value,supergradient=grad)

def small(parameters):
 doc=build_case(*parameters);p=[F(i*i-3*i+1,17)for i in range(8)];points=[p,[x+F(i+1,19)for i,x in enumerate(p)],[F(0)]*8,[-x for x in p]]
 return dict(parameters=parameters,evaluations=[evaluate(doc,p)for p in points])

def large(T):
 m,r,q=13,5,1;l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1;K=int(l*fl+r*fh);b,e=divmod(int(T*r*fh),T);groups=[T-e,e];sizes=[[l-K+j,K-j,r-j,j]for j in (b,b+1)];j=k;c=[0]*8;high=[min(j,groups[0]),max(0,j-groups[0])]
 for g in range(2):
  for typ,n in ((0,groups[g]-high[g]),(2,high[g])):
   if n:c[4*g+typ+int(sizes[g][typ]==0)]=n
 p=[F(i*i-3*i+1,17)for i in range(8)];s=sum(v*x for v,x in zip(c,p));eps=F(7,23);dual=[2*s*x-(s*s-eps)/T for x in p]
 return dict(parameters=[m,T,r,q],layer=j,minimizer=c,potential=p,dual=dual,epsilon=eps,minimum=-eps,projection=s,counts_encoded_only=True)

def build():return dict(schema='finite-causal/binary-oracle-v1',cases=[small(p)for p in ([9,3,4,6],[13,5,5,1],[8,4,3,9],[8,8,3,20])],large_pricing=[large(10**12+3),large(10**30+7)])
if __name__=='__main__':signal.alarm(470);Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
