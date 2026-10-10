"""Independent reduced-profile checker; no builder or optimizer imports."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse,json,signal
P=[20736,-5184,20448,-8064,649]
Q=[12161336473,-999141867,30389427,-406701,2025]
DELTA=[-4,0,4,0,-5,0,5,0,-6,0,6,0]


def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return a

def norm(a):
 a=trim(list(map(F,a)))
 while len(a)>=5 and any(a):
  k=len(a)-5;c=a[-1]/P[-1]
  for i,x in enumerate(P):a[k+i]-=c*x
  a=trim(a)
 return tuple(a+[F(0)]*(4-len(a)))

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,s):return tuple(F(s)*x for x in a)
def mul(a,b):
 c=[F(0)]*7
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return norm(c)
def total(rows):
 out=norm([0])
 for r in rows:out=add(out,r)
 return out

def evaluate(p,x):
 out=0
 for c in reversed(p):out=out*x+c
 return out

def interval(p,lo,hi):
 # Power enclosure, independent from the builder's Horner enclosure.
 lower=upper=F(0)
 for i,c in enumerate(p):
  a,b=c*lo**i,c*hi**i;lower+=min(a,b);upper+=max(a,b)
 return lower,upper

def nonnegative(a,lo,hi):return not any(a) or interval(a,lo,hi)[0]>0

def finite_remainder(a,b,p):
 a=trim([c%p for c in a])
 while len(a)>=len(b) and any(a):
  s=a[-1]*pow(b[-1],-1,p)%p;k=len(a)-len(b)
  for i,x in enumerate(b):a[k+i]=(a[k+i]-s*x)%p
  a=trim(a)
 return a

def irreducible(poly,prime):
 assert poly[-1]%prime
 assert all(evaluate(poly,i)%prime for i in range(prime))
 assert all(any(finite_remainder(poly,[a,b,1],prime)) for a,b in product(range(prime),repeat=2))

def verify_unique(doc):
 cert=doc['uniqueness'];prime=cert['prime'];v=cert['root']
 assert prime==23 and v==8 and evaluate(P,v)%prime==0
 def residue(row):
  out=0
  for i,a in enumerate(map(F,row)):
   assert a.denominator%prime
   out=(out+a.numerator*pow(a.denominator,-1,prime)*pow(v,i,prime))%prime
  return out
 edges=doc['edges'];h=[residue(row) for row in doc['potential']]
 ids=[j for j,s in enumerate(doc['slacks']) if not any(map(F,s))]
 assert cert['tight_ids']==ids and len(ids)==20
 matrix=[[int(edges[j][t]==i and edges[j].count(3)==layer) for j in ids] for layer,t,i in product(range(2),range(3),range(4))]
 for t,i in product(range(3),range(4)):
  matrix.append([int(edges[j][t]==i)*sum(h[4*k+edges[j][k]] for k in range(3))%prime for j in ids])
 rows=cert['minor_rows'];assert len(rows)==len(set(rows))==20 and all(0<=r<36 for r in rows)
 minor=[matrix[r][:] for r in rows];det=1
 for col in range(20):
  pivot=next((r for r in range(col,20) if minor[r][col]%prime),None)
  assert pivot is not None
  if pivot!=col:minor[col],minor[pivot]=minor[pivot],minor[col];det=-det
  value=minor[col][col]%prime;det=det*value%prime;iv=pow(value,-1,prime)
  for r in range(col+1,20):
   factor=minor[r][col]*iv%prime
   for j in range(col,20):minor[r][j]=(minor[r][j]-factor*minor[col][j])%prime
 assert det%prime and cert['rank']==20 and cert['unique'] is True
 return dict(prime=prime,root=v,minor_size=20,determinant=det%prime,unique=True)

def verify(doc):
 assert doc['schema']=='finite-causal-lab/reduced-quartic-profile/v1'
 assert doc['amplitudes']==[4,5,6]
 assert doc['parameter_polynomial']==P and doc['energy_polynomial']==Q
 lo,hi=map(F,doc['parameter_interval'])
 assert F(3597,1000)<lo<hi<F(3598,1000)
 assert evaluate(P,lo)>0>evaluate(P,hi)
 assert interval([i*P[i] for i in range(1,5)],F(3597,1000),F(3598,1000))[1]<0
 assert doc['irreducibility']==dict(parameter_prime=7,energy_prime=2)
 irreducible(P,7);irreducible(Q,2)
 def read(rows):
  assert all(len(r)==4 for r in rows)
  return [norm(r) for r in rows]
 h=read(doc['potential']);w=read(doc['weights']);dual=read(doc['dual']);slacks=read(doc['slacks']);energy=read([doc['energy']])[0]
 edges=[e for e in product(range(4),repeat=3) if e.count(3)<=1]
 assert doc['edges']==list(map(list,edges))
 assert len(h)==12 and len(w)==len(slacks)==54 and len(dual)==24
 zero=norm([0]);one=norm([1])
 for t in range(3):assert total(h[4*t:4*t+4])==zero
 assert all(nonnegative(a,lo,hi) for a in w)
 margins=[]
 for layer,t,i in product(range(2),range(3),range(4)):
  rhs=F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1)
  margins.append(rhs)
  assert total(w[j] for j,e in enumerate(edges) if e.count(3)==layer and e[t]==i)==scale(one,rhs)
 sums=[total(h[4*t+e[t]] for t in range(3)) for e in edges]
 for t,i in product(range(3),range(4)):
  lhs=sub(scale(h[4*t+i],3),total(mul(w[j],sums[j]) for j,e in enumerate(edges) if e[t]==i))
  assert lhs==scale(one,DELTA[4*t+i])
 for j,e in enumerate(edges):
  cost=sub(scale(total(mul(h[4*t+e[t]],h[4*t+e[t]]) for t in range(3)),3),mul(sums[j],sums[j]))
  value=total(dual[12*e.count(3)+4*t+e[t]] for t in range(3))
  assert slacks[j]==sub(value,cost) and nonnegative(slacks[j],lo,hi)
  assert mul(w[j],slacks[j])==zero
 assert total(scale(a,b) for a,b in zip(h,DELTA))==energy
 assert total(scale(a,b) for a,b in zip(dual,margins))==energy
 result=zero
 for c in reversed(Q):result=add(mul(result,energy),scale(one,c))
 assert result==zero
 elo,ehi=interval(energy,lo,hi);assert 52<elo<ehi<53
 ia,ib=map(F,doc['energy_isolating_interval'])
 assert [ia,ib]==[F(52403,1000),F(52404,1000)] and ia<elo<ehi<ib
 assert evaluate(Q,ia)<0<evaluate(Q,ib)
 assert interval([i*Q[i] for i in range(1,5)],ia,ib)[0]>0
 statedlo,statedhi=map(F,doc['energy_interval'])
 assert statedlo<statedhi and max(elo,statedlo)<min(ehi,statedhi)
 assert doc['positive_cells']==sum(any(a) for a in w)==18
 assert doc['tight_cells']==sum(not any(a) for a in slacks)==20
 assert doc['cp_threshold_q']==20 and doc['ig_seed_q']==26
 assert [r['q'] for r in doc['cp_seeds']]==[20,26]
 for seed in doc['cp_seeds']:
  q=seed['q'];assert q%3==2;weights=seed['integer_weights']
  assert len(weights)==54 and all(isinstance(n,int) and n>=0 for n in weights)
  assert sum(weights)==4*q+1
  degrees=[[F(q-2,3)+DELTA[4*t+i] for i in range(3)]+[F(0)] for t in range(3)]
  assert seed['lower_degrees']==degrees
  for t,i in product(range(3),range(4)):
   assert sum(weights[j] for j,e in enumerate(edges) if e[t]==i)==q+int(i==3)
   assert sum(weights[j] for j,e in enumerate(edges) if e.count(3)==0 and e[t]==i)==degrees[t][i]
 assert F(17-2,3)-6<0 and F(20-2,3)-6==0
 return dict(status='PASS',cells=54,positive_cells=18,tight_cells=20,parameter_degree=4,energy_degree=4,energy_interval=list(map(str,(elo,ehi))),cp_threshold_q=20,ig_seed_q=26,uniqueness=verify_unique(doc),scope='fixed CP profile; not the global IG constant')

def verify_rational(doc):
 assert doc['schema']=='finite-causal-lab/reduced-irrational-profile-rational-bounds/v1'
 edges=[e for e in product(range(4),repeat=3) if e.count(3)<=1]
 assert doc['edges']==list(map(list,edges))
 w=list(map(F,doc['weights']));h=list(map(F,doc['potential']));dual=list(map(F,doc['dual']))
 assert len(w)==54 and len(h)==12 and len(dual)==24 and all(a>=0 for a in w)
 margins=[]
 for layer,t,i in product(range(2),range(3),range(4)):
  rhs=F(1,3) if layer==0 and i<3 else F(0) if layer==0 else F(2,3) if i<3 else F(1)
  margins.append(rhs)
  assert sum(w[j] for j,e in enumerate(edges) if e.count(3)==layer and e[t]==i)==rhs
 for t,i in product(range(3),range(4)):
  assert 3*h[4*t+i]-sum(w[j]*sum(h[4*s+e[s]] for s in range(3)) for j,e in enumerate(edges) if e[t]==i)==DELTA[4*t+i]
 for e in edges:
  cost=3*sum(h[4*t+e[t]]**2 for t in range(3))-sum(h[4*t+e[t]] for t in range(3))**2
  assert sum(dual[12*e.count(3)+4*t+e[t]] for t in range(3))>=cost
 upper=sum(a*d for a,d in zip(h,DELTA));lower=2*upper-sum(a*rhs for a,rhs in zip(dual,margins))
 assert list(map(F,doc['bounds']))==[lower,upper]
 assert doc['precision_bits']==100 and 0<=upper-lower<F(1,2**100)
 return dict(status='PASS',rational_cells=54,dual_inequalities=54,precision_bits=100)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('certificate',type=Path);p.add_argument('--rational',type=Path);p.add_argument('--output',type=Path);a=p.parse_args();signal.alarm(480)
 result=dict(algebraic=verify(json.loads(a.certificate.read_text())))
 if a.rational:result['rational']=verify_rational(json.loads(a.rational.read_text()))
 out=json.dumps(result,indent=2,sort_keys=True)+'\n'
 if a.output:a.output.write_text(out)
 print(out,end='')
