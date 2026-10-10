"""Exact elementary polynomial calculations for the three-mode candidate."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,math,signal,sys

def trim(p):
 p=list(p)
 while len(p)>1 and not p[-1]:p.pop()
 return p

def add(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def neg(a):return [-x for x in a]
def evaluate(p,x):
 y=0
 for a in reversed(p):y=y*x+a
 return y

def determinant(A):
 n=len(A);dp={0:[1]}
 for mask in range(1<<n):
  if mask not in dp:continue
  i=mask.bit_count()
  if i==n:continue
  for j in range(n):
   if mask>>j&1:continue
   v=mul(dp[mask],A[i][j]);v=neg(v) if (mask>>(j+1)).bit_count()%2 else v
   new=mask|1<<j;dp[new]=add(dp.get(new,[0]),v)
 return dp[(1<<n)-1]

def remainder(a,b,p):
 a=trim([x%p for x in a]);b=trim([x%p for x in b])
 while len(a)>=len(b) and any(a):
  shift=len(a)-len(b);c=a[-1]*pow(b[-1],-1,p)%p
  for i,x in enumerate(b):a[i+shift]=(a[i+shift]-c*x)%p
  a=trim(a)
 return a

def irreducible_quartic(q,p):
 if q[-1]%p==0:return False
 if any(evaluate(q,x)%p==0 for x in range(p)):return False
 return all(any(remainder(q,[a,b,1],p)) for a,b in product(range(p),repeat=2))

def build():
 P=[20736,-5184,111168,-44064,3529]
 # R(v,E)= -288 +(144E-44064)v +(7058-18E)v²-Ev³.
 R=[[-288],[-44064,144],[7058,-18],[0,-1]]
 rows=[]
 for shift in range(3):rows.append([[0]]*shift+[[x] for x in reversed(P)]+[[0]]*(2-shift))
 for shift in range(4):rows.append([[0]]*shift+list(reversed(R))+[[0]]*(3-shift))
 resultant=determinant(rows);g=math.gcd(*resultant);resultant=[x//g for x in resultant]
 if resultant[-1]<0:resultant=neg(resultant)
 primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
 proofs={name:next((p for p in primes if irreducible_quartic(q,p)),None) for name,q in [('parameter',P),('energy',resultant)]}
 lo,hi=F(7,2),F(4)
 assert evaluate(P,lo)>0>evaluate(P,hi)
 for _ in range(160):
  mid=(lo+hi)/2
  if evaluate(P,mid)>0:lo=mid
  else:hi=mid
 v=(lo+hi)/2;H=144-18*v-v*v;p=(756-84*v)/H;d=-2/v;z=(1008-189*v)/H;E=(44100-7056*v)/H+2/v
 return dict(parameter_polynomial=P,energy_polynomial=resultant,irreducible_primes=proofs,parameter_interval=[str(lo),str(hi)],approximate=dict(v=float(v),potential=[float((p+d)/2),float((p-d)/2),float(z)],energy=float(E)))
if __name__=='__main__':signal.alarm(480);d=build();Path(sys.argv[1]).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n');print(json.dumps(d,indent=2))
