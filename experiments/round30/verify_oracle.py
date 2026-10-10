"""Independent rational primal/dual checks, no optimizer or builder import."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys,signal

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def compositions(n,k):
 if k==1:yield(n,);return
 for a in range(n+1):
  for tail in compositions(n-a,k-1):yield(a,)+tail

def data(parameters):
 m,T,r,q=parameters;assert m>=2 and T>=2 and 0<r<m;l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);fl=F((T-k)*a,T*l)%1;fh=F(k*a,T*r)%1;marked=l*fl+r*fh;J=T*r*fh;assert marked.denominator==J.denominator==1;b,e=divmod(int(J),T);g=[T-e,e];n=[[l-int(marked)+z,int(marked)-z,r-z,z]for z in (b,b+1)];K=[g[i//4]*n[i//4][i%4]for i in range(8)];delta=[-fl,1-fl,-fh,1-fh]*2
 return m,T,r,l,k,h,g,n,K,delta

def verify(doc):
 assert doc['schema']=='finite-causal/binary-oracle-v1';total=0;cuts=0;tangents=0
 assert len(doc['cases'])==4 and len(doc['large_pricing'])==2
 for case in doc['cases']:
  m,T,r,l,k,h,g,n,K,delta=data(case['parameters']);valid={j:[]for j,mass in [(k,m-h),(k+1,h)]if mass}
  for a,b in product(compositions(g[0],4),compositions(g[1],4)):
   c=a+b;j=sum(c[i]for i in (2,3,6,7))
   if j in valid and not any(c[i] and n[i//4][i%4]==0 for i in range(8)):valid[j].append(c)
  records=[];assert len(case['evaluations'])==4
  for point in case['evaluations']:
   p=list(map(F,point['potential']));assert len(p)==8;grad=[2*K[i]*(delta[i]-T*p[i])for i in range(8)];pi=F(0);assert [s['layer']for s in point['layers']]==list(valid)
   for layer in point['layers']:
    j=layer['layer'];counts=[tuple(c)for c in layer['counts']];assert sorted(counts)==sorted(valid[j]) and len(set(counts))==len(counts);w=list(map(F,layer['weights']));dual=list(map(F,layer['dual']));assert len(w)==len(counts) and len(dual)==8 and min(w)>=0;mass=m-h if j==k else h;b=[K[i]*F((j if i%4>=2 else T-j)*mass,T*(r if i%4>=2 else l))for i in range(8)];assert [sum(z*c[i]for z,c in zip(w,counts))for i in range(8)]==b
    cost=[dot(c,p)**2 for c in counts];slacks=[v-dot(c,dual)for c,v in zip(counts,cost)];assert min(slacks)>=0 and all(z*s==0 for z,s in zip(w,slacks));value=dot(w,cost);assert value==dot(b,dual)==F(layer['value']);pi+=value;total+=len(counts)
    for c,z in zip(counts,w):
     s=dot(c,p);lam=[2*s*x-s*s/T for x in p]
     assert dot(c,lam)==s*s
     for other in counts:assert dot(other,p)**2-dot(other,lam)==(dot(other,p)-s)**2;tangents+=1
     for i in range(8):grad[i]+=2*z*c[i]*s
   value=2*sum(K[i]*delta[i]*p[i]for i in range(8))-T*sum(K[i]*p[i]**2 for i in range(8))+pi
   assert value==F(point['value']) and grad==list(map(F,point['supergradient']));records.append((p,value,grad))
  for p,v,grad in records:
   for other,value,_ in records:assert value<=v+dot(grad,[b-a for a,b in zip(p,other)]);cuts+=1
 large_bits=[]
 for case in doc['large_pricing']:
  m,T,r,l,k,h,g,n,K,delta=data(case['parameters']);c=case['minimizer'];j=case['layer'];assert len(c)==8 and all(isinstance(x,int)and x>=0 for x in c);assert [sum(c[:4]),sum(c[4:])]==g and sum(c[i]for i in (2,3,6,7))==j and j in (k,k+1);assert not any(c[i] and n[i//4][i%4]==0 for i in range(8));p=list(map(F,case['potential']));dual=list(map(F,case['dual']));eps=F(case['epsilon']);s=dot(c,p);assert eps>0 and F(case['projection'])==s
  # Coefficient identity: q(c)=(p.c-s)^2-eps + (s*s-eps)*(sum(c)/T-1).
  assert dual==[2*s*x-(s*s-eps)/T for x in p]
  assert dot(c,p)**2-dot(c,dual)==-eps==F(case['minimum']);assert case['counts_encoded_only'] is True
  large_bits.append(T.bit_length())
 return dict(status='PASS',cases=len(doc['cases']),rational_evaluations=16,orbit_cost_checks=total,tangent_identities=tangents,supergradient_cuts=cuts,large_pricing_certificates=2,large_horizon_bits=large_bits,general_algorithms_executed=False)
if __name__=='__main__':signal.alarm(470);print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
