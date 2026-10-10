"""Independent rational-polynomial checker; no optimizer or builder imports."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,signal
P=[20736,-5184,111168,-44064,3529]
Q=[10539100307773,-159772253787,896156307,-2209761,2025]

def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return a

def rem(a,b):
 a=trim(a);b=trim(b)
 while len(a)>=len(b) and any(a):
  k=len(a)-len(b);s=F(a[-1])/b[-1]
  for i,x in enumerate(b):a[k+i]-=s*x
  a=trim(a)
 return a

def norm(a):
 r=rem(list(map(F,a)),P)
 return tuple(r+[F(0)]*(4-len(r)))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 c=[F(0)]*7
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return norm(c)
def scale(a,s):return tuple(F(s)*x for x in a)
def total(rows):
 v=norm([0])
 for row in rows:v=add(v,row)
 return v

def evaluate(p,x):
 v=0
 for c in reversed(p):v=v*x+c
 return v

def interval(p,lo,hi):
 # Independent power enclosure, valid here since lo>0.
 low=high=F(0)
 for i,c in enumerate(p):
  a,b=c*lo**i,c*hi**i;low+=min(a,b);high+=max(a,b)
 return low,high

def nonnegative(p,lo,hi):return not any(p) or interval(p,lo,hi)[0]>0

def finite_rem(a,b,p):
 a=trim([x%p for x in a])
 while len(a)>=len(b) and any(a):
  s=a[-1]*pow(b[-1],-1,p)%p;k=len(a)-len(b)
  for i,v in enumerate(b):a[k+i]=(a[k+i]-s*v)%p
  a=trim(a)
 return a

def irreducible(p,prime):
 assert p[-1]%prime
 assert all(evaluate(p,x)%prime for x in range(prime))
 for a,b in product(range(prime),repeat=2):assert any(finite_rem(p,[a,b,1],prime))

def verify(doc):
 assert doc['schema']=='finite-causal-lab/asymmetric-quartic-review/v1'
 assert doc['parameter_polynomial']==P and doc['energy_polynomial']==Q
 lo,hi=map(F,doc['parameter_interval'])
 assert F(3519,1000)<lo<hi<F(3520,1000)
 assert evaluate(P,lo)>0>evaluate(P,hi)
 assert interval([i*P[i] for i in range(1,5)],F(3519,1000),F(3520,1000))[1]<0
 assert doc['irreducibility']==dict(parameter_prime=17,energy_prime=2)
 irreducible(P,17);irreducible(Q,2)
 def read(rows):
  assert all(len(row)==4 for row in rows)
  return [norm(row) for row in rows]
 h=read(doc['potential']);w=read(doc['weights']);dual=read(doc['dual']);slacks=read(doc['slacks']);energy=read([doc['energy']])[0]
 edges=list(product(range(4),repeat=3));edges=[e for e in edges if e.count(3)<=1]
 assert doc['edges']==list(map(list,edges))
 assert len(h)==12 and len(w)==len(slacks)==54 and len(dual)==24
 delta=[-10,0,10,0,-11,0,11,0,-14,0,14,0]
 zero=norm([0]);one=norm([1])
 for t in range(3):assert total(h[4*t:4*t+4])==zero
 assert all(nonnegative(a,lo,hi) for a in w)
 margins=[]
 for layer in (0,1):
  for t in range(3):
   for i in range(4):
    b=F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1)
    margins.append(b)
    assert total(w[j] for j,e in enumerate(edges) if e.count(3)==layer and e[t]==i)==scale(one,b)
 sums=[total(h[4*t+e[t]] for t in range(3)) for e in edges]
 for t,i in product(range(3),range(4)):
  lh=sub(scale(h[4*t+i],3),total(mul(w[j],sums[j]) for j,e in enumerate(edges) if e[t]==i))
  assert lh==scale(one,delta[4*t+i])
 for j,e in enumerate(edges):
  cost=sub(scale(total(mul(h[4*t+e[t]],h[4*t+e[t]]) for t in range(3)),3),mul(sums[j],sums[j]))
  dual_value=total(dual[12*e.count(3)+4*t+e[t]] for t in range(3))
  assert slacks[j]==sub(dual_value,cost)
  assert nonnegative(slacks[j],lo,hi)
  assert mul(w[j],slacks[j])==zero
 assert total(scale(a,b) for a,b in zip(h,delta))==energy
 assert total(scale(a,b) for a,b in zip(dual,margins))==energy
 result=zero
 for c in reversed(Q):result=add(mul(result,energy),scale(one,c))
 assert result==zero
 elo,ehi=interval(energy,lo,hi)
 assert 282<elo<ehi<283
 statedlo,statedhi=map(F,doc['energy_interval'])
 # Builder uses a distinct Horner enclosure; overlap is necessary, precision optional.
 assert statedlo<statedhi and max(elo,statedlo)<min(ehi,statedhi)
 assert doc['positive_cells']==sum(any(a) for a in w)==18
 assert doc['tight_cells']==sum(not any(a) for a in slacks)
 # CP feasibility at q0=44. Layer-zero degrees sum to42 each mode.
 q0=44;base=(q0-2)//3
 degrees=[[base+delta[4*t+i] for i in range(3)]+[0] for t in range(3)]
 assert all(sum(row)==q0-2 and all(0<=d<=q0 for d in row[:3]) and row[3]==0 for row in degrees)
 return dict(status='PASS',cells=54,positive_cells=18,tight_cells=doc['tight_cells'],parameter_degree=4,energy_degree=4,energy_interval=[str(elo),str(ehi)],cp_seed_q=44,scope='fixed CP profile; not the global IG constant')


def verify_unique(doc):
 # A full column rank modulo a prime proves full rank in Q[v]/P.
 # The evaluation sends P to zero and all rational denominators to units.
 prime=103
 roots=[r for r in range(prime) if evaluate(P,r)%prime==0]
 assert roots
 v=roots[0]
 def residue(row):
  out=0
  for i,a in enumerate(map(F,row)):
   assert a.denominator%prime
   out=(out+a.numerator*pow(a.denominator,-1,prime)*pow(v,i,prime))%prime
  return out
 edges=doc['edges'];h=[residue(row) for row in doc['potential']]
 ids=[j for j,s in enumerate(doc['slacks']) if not any(map(F,s))]
 assert len(ids)==20
 matrix=[[int(edges[j][t]==i and edges[j].count(3)==layer) for j in ids] for layer,t,i in product(range(2),range(3),range(4))]
 for t,i in product(range(3),range(4)):
  matrix.append([int(edges[j][t]==i)*sum(h[4*k+edges[j][k]] for k in range(3))%prime for j in ids])
 rank=0
 for col in range(len(ids)):
  pivot=next((k for k in range(rank,len(matrix)) if matrix[k][col]%prime),None)
  if pivot is None:continue
  matrix[rank],matrix[pivot]=matrix[pivot],matrix[rank]
  pivotinv=pow(matrix[rank][col]%prime,-1,prime)
  matrix[rank]=[a*pivotinv%prime for a in matrix[rank]]
  for k in range(rank+1,len(matrix)):
   fac=matrix[k][col]%prime
   matrix[k]=[(a-fac*b)%prime for a,b in zip(matrix[k],matrix[rank])]
  rank+=1
 assert rank==20
 return dict(status='PASS',prime=prime,parameter_residue=v,column_rank=rank,unique=True)


def verify_rational(doc):
 assert doc['schema']=='finite-causal-lab/irrational-profile-rational-bounds/v1'
 edges=[e for e in product(range(4),repeat=3) if e.count(3)<=1]
 assert doc['edges']==list(map(list,edges))
 w=list(map(F,doc['weights']));h=list(map(F,doc['potential']));dual=list(map(F,doc['dual']))
 assert len(w)==54 and len(h)==12 and len(dual)==24
 assert all(a>=0 for a in w)
 b=[]
 for layer,t,i in product(range(2),range(3),range(4)):
  target=F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1)
  b.append(target)
  assert sum(w[j] for j,e in enumerate(edges) if e.count(3)==layer and e[t]==i)==target
 delta=[-10,0,10,0,-11,0,11,0,-14,0,14,0]
 for t,i in product(range(3),range(4)):
  assert 3*h[4*t+i]-sum(w[j]*sum(h[4*s+e[s]] for s in range(3)) for j,e in enumerate(edges) if e[t]==i)==delta[4*t+i]
 for e in edges:
  cost=3*sum(h[4*t+e[t]]**2 for t in range(3))-sum(h[4*t+e[t]] for t in range(3))**2
  assert sum(dual[12*e.count(3)+4*t+e[t]] for t in range(3))>=cost
 upper=sum(a*d for a,d in zip(h,delta));lower=2*upper-sum(a*rhs for a,rhs in zip(dual,b))
 assert list(map(F,doc['bounds']))==[lower,upper]
 assert doc['precision_bits']==100 and 0<=upper-lower<F(1,2**100)
 return dict(status='PASS',rational_cells=54,dual_inequalities=54,precision_bits=100)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('certificate',type=Path);a=p.parse_args();signal.alarm(480)
 print(json.dumps(verify(json.loads(a.certificate.read_text())),indent=2,sort_keys=True))
