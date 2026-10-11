"""Exact algebraic field, root interval, primal masses, stationarity and dual.
Full labeled IG lift and global-profile audit are separate review obligations.
"""
from fractions import Fraction as F
from itertools import product,permutations
from pathlib import Path
from math import gcd,lcm
import sys,json,time,signal,argparse
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT))
from experiments.round51.exact_rejection import add,scale,mul,der,val,divrem,interval,solve,trim

def field(poly):return [F(v)for v in poly]
def modp(poly,p):
 a=[int(v)%p for v in poly]
 while len(a)>1 and not a[-1]:a.pop()
 return a

def remainder(a,b,p):
 a=modp(a,p);b=modp(b,p)
 while any(a)and len(a)>=len(b):
  j=len(a)-len(b);v=a[-1]*pow(b[-1],-1,p)%p
  for k,x in enumerate(b):a[k+j]=(a[k+j]-v*x)%p
  a=modp(a,p)
 return a

def modular_gcd(a,b,p):
 while any(b):a,b=b,remainder(a,b,p)
 return a

def modular_power(a,n,f,p):
 out=[1]
 while n:
  if n&1:out=remainder(mul(out,a),f,p)
  a=remainder(mul(a,a),f,p);n//=2
 return modp(out,p)

def irreducible(f,p):
 if int(f[-1])%p==0:return False
 x=[0,1];xp=x
 for k in range(1,len(f)):
  xp=modular_power(xp,p,f,p)
  delta=add(xp,[0,-1])
  if k in(2,3)and len(modular_gcd(modp(f,p),modp(delta,p),p))!=1:return False
 return not any(modp(delta,p))

def main():
 signal.alarm(540);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification.json');args=parser.parse_args();start=time.monotonic();d=json.loads((HERE/'algebra.json').read_text());f=field(d['theta_polynomial']);D=field(d['determinant']);vs=[field(p)for p in d['potential_numerators']];N=field(d['energy_numerator']);tn=field(d['tau_numerator']);td=field(d['tau_denominator']);M=[[field(p)for p in row]for row in d['M0']];E=[[F(v)for v in row]for row in d['E']];b=list(map(F,d['b']))
 primes=[p for p in range(2,102)if all(p%j for j in range(2,int(p**.5)+1))];prime=next((p for p in primes if irreducible(f,p)),None);assert prime is not None
 lo,hi=F(2651617505,10**11),F(2651617507,10**11);sturm=[f,der(f)]
 while True:
  rem=divrem(sturm[-2],sturm[-1])[1]
  if not any(rem):break
  sturm.append(scale(rem,-1))
 def changes(t):
  signs=[1 if val(p,t)>0 else-1 for p in sturm if val(p,t)]
  return sum(a!=b for a,b in zip(signs,signs[1:]))
 assert changes(lo)-changes(hi)==1 and val(f,lo)*val(f,hi)<0
 def pos(poly):assert interval(poly,lo,hi)[0]>0
 def rem(poly):return divrem(poly,f)[1]
 def eq(poly):assert not any(rem(poly))
 pos(D);pos(td);x,y,z,u,w=vs;assert not any(y)
 for v in (x,z,u,w,add(x,scale(z,-1)),add(x,scale(u,-1)),add(x,scale(w,-1))):pos(v)
 for v in (x,z,u,w):pos(add(scale(D,F(1,2)),scale(v,-1)))
 for _,_,p in d['hard']:pos(field(p))
 for _,_,base,direction in d['soft']:pos(add(scale(td,F(base)),scale(tn,F(direction))))
 eq(add(mul(x,w),scale(mul(z,u),-1)))
 for i in range(5):
  residual=scale(mul(D,td),-b[i])
  for j in range(5):residual=add(residual,add(mul(mul(M[i][j],vs[j]),td),scale(mul(tn,vs[j]),E[i][j])))
  eq(residual)
 # Reduced costs: hard four off-cube + three off-line, soft four off-cube + three off-line.
 slacks=[mul(z,u),mul(z,add(x,scale(u,-1))),mul(u,add(x,scale(z,-1))),add(mul(x,add(z,u)),scale(mul(z,u),-1)),mul(z,u),mul(x,add(x,scale(w,-1))),mul(x,x),mul(z,x),mul(z,w),mul(x,w),add(mul(z,add(x,w)),mul(x,w)),mul(z,u),mul(z,z),add(mul(z,z),scale(mul(z,u),2))]
 for p in slacks:pos(p)
 # Exact PD of full 5x5 quotient: positive leading minors of td*M0+tn*E.
 A=[[rem(add(mul(td,M[i][j]),scale(tn,E[i][j])))for j in range(5)]for i in range(5)];minors=[]
 for size in range(1,6):
  det=[F(0)]
  for perm in permutations(range(size)):
   term=[F((-1)**sum(perm[i]>perm[j]for i in range(size)for j in range(i+1,size)))]
   for i in range(size):term=rem(mul(term,A[i][perm[i]]))
   det=rem(add(det,term))
  pos(det);minors.append(det)
 # Inverse D in Q[theta]/f from linear algebra (multiplication matrix).
 powers=[[F(0)]*i+[F(1)]for i in range(6)];cols=[rem(mul(D,p))for p in powers];matrix=[[col[i]if i<len(col)else F(0)for col in cols]for i in range(6)];inv=solve(matrix,[1,0,0,0,0,0]);energy=rem(mul(N,inv));assert len(energy)>1
 # Prove energy generates degree6: powers 1,E,...,E5 independent.
 ep=[[F(1)]]
 for _ in range(6):ep.append(rem(mul(ep[-1],energy)))
 matrix=[[p[i]if i<len(p)else F(0)for p in ep[:6]]for i in range(6)];coeff=solve(matrix,[-(ep[6][i]if i<len(ep[6])else 0)for i in range(6)]);minimal=coeff+[F(1)]
 factor=lcm(*(q.denominator for q in minimal));integers=[int(q*factor)for q in minimal];factor=gcd(*integers);integers=[q//factor for q in integers]
 out=dict(status='PASS_EXACT_ALGEBRAIC_CANDIDATE',scope='Exact projected saddle and full quotient PD; labeled lift/global PB review separate.',theta_interval=[str(lo),str(hi)],theta_polynomial=list(map(int,f)),irreducibility_prime=prime,isolated_roots=1,positive_hard_masses=7,positive_soft_masses=7,stationarity_identities=5,positive_leading_minors=[[str(v)for v in p]for p in minors],energy_field_representation=list(map(str,energy)),energy_minimal_polynomial=integers,energy_degree=6,dual_off_support_checks=len(slacks),elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in('positive_leading_minors','energy_field_representation')},indent=2))
if __name__=='__main__':main()
