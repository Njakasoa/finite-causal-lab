"""Independent certificate checker using gauge-fixed category potentials."""
from fractions import Fraction as F
from pathlib import Path
from copy import deepcopy
import json,signal,sys

def no_float(v):
 if isinstance(v,dict):return all(no_float(x)for x in v.values())
 if isinstance(v,list):return all(no_float(x)for x in v)
 return not isinstance(v,float)

def positive_definite(M):
 A=[list(row)for row in M]
 for i in range(len(A)):
  assert A[i][i]>0
  pivot=A[i][i]
  for j in range(i+1,len(A)):
   for k in range(i+1,len(A)):A[j][k]-=A[j][i]*A[i][k]/pivot
 return True

def projected(v,l,r,a,b,s):
 x,y,z,u,w=v;m=l+r;alpha=a/l;rho=b/r;als=(a-s)/l;rhs=(b+s)/r
 P=l*r*(y-alpha*x+rho*z+als*u-rhs*w)/(3*m)
 A0=-(P+a*x)/l;H0=(P-b*z)/r;S0=(2*P-(a-s)*u)/l;R0=(-2*P-(b+s)*w)/r
 return [A0,A0+x,H0,H0+z,S0,S0+u,R0,R0+w]

def check(d):
 assert no_float(d)
 assert d['schema']=='finite-causal/outer-endpoint-exclusion/v1'
 assert d['scope']=='two orientations of one target; strict HO branches only, no global rationality claim'
 assert d['original_class']==[13,3,5,39,60]
 assert len(d['cases'])==2
 for case,expected in zip(d['cases'],([8,5,3,1,1],[5,8,1,3,-1])):
  assert case['parameters']==expected
  l,r,a,b,s=map(F,expected);m=l+r;c=2*l-r;h=2*r-l
  f=(3*a-s)/(3*l);g=(3*b+s)/(3*r);alpha=a/l;rho=b/r;als=(a-s)/l;rhs=(b+s)/r
  assert 2*f+g<=1 and f+2*g<=1
  lo=max(F(0),2-2*rho-2*als);hi=min(4*alpha,2-2*rho,2-2*als)
  assert list(map(F,case['interval']))==[lo,hi] and lo<hi
  pop=[2*(l-a),2*a,2*(r-b),2*b,l-a+s,a-s,r-b-s,b+s]
  delta=[-f,1-f,-g,1-g,-f,1-f,-g,1-g]
  basis=[projected([F(int(i==j))for i in range(5)],l,r,a,b,s)for j in range(5)]
  assert all(sum(pop[i]*v[i]for i in range(4))==0 and sum(pop[i]*v[i]for i in range(4,8))==0 for v in basis)
  ends=[]
  assert len(case['endpoints'])==2
  for endpoint,tau in zip(case['endpoints'],(lo,hi)):
   assert F(endpoint['tau'])==tau
   cells=[(v['layer'],list(map(F,v['counts'])),F(v['weight']))for v in endpoint['cells']]
   assert len(cells)==14 and all(w>=0 for layer,co,w in cells)
   assert all(len(co)==8 and sum(co)==3 for layer,co,w in cells)
   for layer in (1,2):
    target=[pop[i]*(2*c/(3*l)if i in(0,1,4,5)else c/(3*r))for i in range(8)]
    if layer==2:target=[pop[i]-target[i]for i in range(8)]
    assert [sum(w*co[i]for j,co,w in cells if j==layer)for i in range(8)]==target
   taup=max(F(0),4*rho+als-1);assert 2*alpha+taup+2*rhs<=2
   # Fixed ordered supports and the masses forced by their margins.
   expected_support=[(1,[1,2],0,tau),(1,[0,3],0,2-tau-2*als),(1,[0,2],1,2-tau-2*rho),(1,[0,3],1,tau+2*rho+2*als-2),
    (1,[0,0],2,1-(4*alpha-tau)-rhs),(1,[1,0],2,4*alpha-tau),(1,[0,0],3,rhs),
    (2,[0,2],2,2-2*alpha-taup-2*rhs),(2,[1,2],2,2*alpha),(2,[0,3],2,taup),(2,[0,2],3,2*rhs),
    (2,[2,2],0,1-(4*rho-taup)-als),(2,[3,2],0,4*rho-taup),(2,[2,2],1,als)]
   for (layer,counts,w),(j,As,S,mass)in zip(cells,expected_support):
    co=[F(0)]*8
    for i in As:co[i]+=1
    co[4+S]+=1
    assert layer==j and co==counts and w==mass*(c if j==1 else h)/3
   def bilinear(v,u):
    return 3*sum(pop[i]*v[i]*u[i]for i in range(8))-sum(w*sum(co[i]*v[i]for i in range(8))*sum(co[i]*u[i]for i in range(8))for j,co,w in cells)
   M=[[bilinear(v,u)for u in basis]for v in basis]
   bvec=[sum(pop[i]*delta[i]*v[i]for i in range(8))for v in basis]
   assert M==[list(map(F,row))for row in endpoint['M']]
   assert bvec==list(map(F,endpoint['b']))
   assert positive_definite(M)
   p=list(map(F,endpoint['p']));assert len(p)==5
   assert [sum(row[j]*p[j]for j in range(5))for row in M]==bvec
   assert F(endpoint['phi'])==p[0]*p[1]+p[2]*p[3]
   ends.append((M,p,bvec))
  assert F(case['endpoints'][0]['phi'])>0
  for i in range(5):
   for j in range(5):
    derivative=(ends[1][0][i][j]-ends[0][0][i][j])/(hi-lo)
    assert derivative==(-c/3 if(i,j)in((0,1),(1,0),(2,3),(3,2))else F(0))
 return dict(status='PASS',orientations=2,endpoints=4,positive_definite_checks=4,full_matrix_coefficients=100,category_margins=64,variation_coefficients=50,positive_left_derivatives=2,scope='strict HO exclusion only; no global energy computed')
if __name__=='__main__':
 signal.alarm(470);raw=json.loads(Path(sys.argv[1]).read_text());out=check(raw);mut=[]
 for name,fn in [
 ('schema',lambda d:d.__setitem__('schema','bad')),
 ('claim',lambda d:d.__setitem__('scope','universal irrationality')),
 ('float',lambda d:d.__setitem__('extra',0.1)),
 ('profile',lambda d:d['cases'][0]['parameters'].__setitem__(2,4)),
 ('interval',lambda d:d['cases'][0]['interval'].__setitem__(0,'1')),
 ('mass',lambda d:d['cases'][0]['endpoints'][0]['cells'][0].__setitem__('weight','1')),
 ('matrix',lambda d:d['cases'][0]['endpoints'][0]['M'][0].__setitem__(0,'1')),
 ('potential',lambda d:d['cases'][0]['endpoints'][0]['p'].__setitem__(0,'0')),
 ('quadric',lambda d:d['cases'][0]['endpoints'][0].__setitem__('phi','-1'))]:
  item=deepcopy(raw);fn(item)
  try:check(item)
  except (AssertionError,KeyError,IndexError,TypeError):mut.append(name)
  else:raise AssertionError(name)
 out['mutations_rejected']=mut;print(json.dumps(out,indent=2,sort_keys=True))
