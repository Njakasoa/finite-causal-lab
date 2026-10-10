"""Independent exact real quadratic-field controls for the AW argument."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys
signal.alarm(470)

def require(ok,msg):
 if not ok:raise ValueError(msg)

def rational(x):
 require(type(x)in(str,int),'nonexact scalar');return F(x)

def pair(x):
 if type(x)is F:return(x,F(0))
 if type(x)in(str,int):return(rational(x),F(0))
 require(type(x)is list and len(x)==2,'quadratic pair');return tuple(map(rational,x))

def add(x,y):return(x[0]+y[0],x[1]+y[1])
def neg(x):return(-x[0],-x[1])
def sub(x,y):return add(x,neg(y))
def mul(x,y,d):return(x[0]*y[0]+d*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sign(x,d):
 a,b=x
 if not b:return (a>0)-(a<0)
 if not a:return (b>0)-(b<0)
 if (a>0)==(b>0):return 1 if a>0 else -1
 # Compare the two magnitudes without decimal approximations.
 q=a*a-d*b*b
 return ((q>0)-(q<0))*(1 if a>0 else -1)
def dot(x,y,d):
 out=pair(0)
 for a,b in zip(x,y):out=add(out,mul(a,b,d))
 return out

def matvec(A,x,d):return[dot(row,x,d)for row in A]
def quadratic(A,x,d):return dot(x,matvec(A,x,d),d)
def matrix(data):return[[pair(x)for x in row]for row in data]
def pencil(A,Q,t,d):return[[add(a,mul(t,q,d))for a,q in zip(row,s)]for row,s in zip(A,Q)]
def psd_diagonal(A):
 require(all(A[i][j]==pair(0)for i in range(len(A))for j in range(len(A))if i!=j),'diagonal matrix')
 require(all(x[1]==0 and x[0]>=0 for i,row in enumerate(A)for j,x in enumerate(row)if i==j),'PSD at rational endpoint')

def verify(doc):
 require(doc['schema']=='finite-causal-lab/abstract-witness-pencils/v1','schema')
 require(doc['scope']=='abstract PSD pencils, not IG transport instances','scope')
 for name in('interior','endpoint','zero_minimum_endpoint','constant'):
  item=doc[name];A=matrix(item['A']);Q=matrix(item['Q']);lo,hi=map(pair,item['interval'])
  require(lo[1]==hi[1]==0 and lo[0]<hi[0],'rational interval')
  for t in(lo,hi):psd_diagonal(pencil(A,Q,t,2))
 x=doc['interior'];d=rational(x['radicand']);require(d==2,'quadratic field')
 A=matrix(x['A']);Q=matrix(x['Q']);b=list(map(pair,x['b']));t=pair(x['theta']);p=list(map(pair,x['potential']));E=pair(x['energy'])
 lo,hi=map(pair,x['interval']);require(sign(sub(t,lo),d)>0 and sign(sub(hi,t),d)>0,'strict interior')
 require(matvec(pencil(A,Q,t,d),p,d)==b,'full stationarity')
 require(quadratic(Q,p,d)==pair(0),'active costs agree')
 require(dot(b,p,d)==E,'energy')
 coefficients=list(map(rational,x['stationary_polynomial']));require(coefficients==[1,-6,1],'exact derivative numerator')
 z=pair(0)
 for a in reversed(coefficients):z=add(mul(z,t,d),pair(a))
 require(z==pair(0)and t[1]!=0 and E[1]!=0,'nonrational exact critical point/value')
 # The derivative of 1/(1+t)+1/[2(1-t)] has numerator -(1-6t+t²).
 # PSD on the whole interval follows by convexity from its checked endpoints.
 x=doc['endpoint'];require(x['A']==[[1,0],[0,0]]and x['Q']==[[-3,0],[0,1]]and x['b']==[1,0],'endpoint pencil')
 require(rational(x['energy'])==1 and x['irrational_boundary_radicand']==3,'endpoint exact value')
 previous=F(0)
 for item in x['rational_approximants']:
  n=item['bits'];require(type(n)is int and n>0,'approximation precision');t=rational(item['t']);step=F(1,1<<n)
  require(t>previous and t*t<3<(t+step)**2,'dyadic square-root bracket')
  require(t.denominator<=1<<n,'compressed dyadic');previous=t
  require(-3+t*t<0,'strict sublevel on critical affine space')
 x=doc['zero_minimum_endpoint'];require(x['A']==[[1,0],[0,0]]and x['Q']==[[0,0],[0,1]],'zero-minimum pencil')
 p=list(map(pair,x['potential']));require(p==[pair(1),pair(0)]and rational(x['energy'])==1,'rational affine minimizer')
 require(matvec(matrix(x['A']),p,2)==list(map(pair,x['b']))and quadratic(matrix(x['Q']),p,2)==pair(0),'critical affine zero minimum')
 x=doc['constant'];p=list(map(pair,x['rational_potential']));b=list(map(pair,x['b']))
 require(matvec(matrix(x['A']),p,2)==b and matvec(matrix(x['Q']),p,2)==[pair(0)]*3,'constant critical space')
 require(dot(b,p,2)==pair(x['energy']),'constant energy')
 return dict(abstract_pencils=4,quadratic_field_degree=2,endpoint_approximants=4,IG_instances=0)

def mutations(doc):
 cases=[]
 def addcase(name,fn):
  d=deepcopy(doc);fn(d);cases.append((name,d))
 addcase('theta',lambda d:d['interior'].__setitem__('theta',['3','-1']))
 addcase('potential',lambda d:d['interior']['potential'][0].__setitem__(0,'1/3'))
 addcase('energy',lambda d:d['interior'].__setitem__('energy',['3/4','1/3']))
 addcase('polynomial',lambda d:d['interior'].__setitem__('stationary_polynomial',[1,-5,1]))
 addcase('PSD',lambda d:d['interior']['A'][0].__setitem__(0,-2))
 addcase('endpoint_outside',lambda d:d['endpoint']['rational_approximants'][0].__setitem__('t','2'))
 addcase('zero_minimum',lambda d:d['zero_minimum_endpoint'].__setitem__('potential',[1,1]))
 addcase('constant',lambda d:d['constant'].__setitem__('rational_potential',[1,1,'7/5']))
 addcase('scope',lambda d:d.__setitem__('scope','global IG irrational counterexample'))
 addcase('float',lambda d:d['interior']['potential'][0].__setitem__(1,0.25))
 rejected=[]
 for name,bad in cases:
  try:verify(bad)
  except(ValueError,TypeError,KeyError,ZeroDivisionError):rejected.append(name)
  else:raise ValueError('accepted mutation '+name)
 return rejected

if __name__=='__main__':
 p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('witness_controls.json');doc=json.loads(p.read_text())
 print(json.dumps(dict(status='PASS',checks=verify(doc),rejected=mutations(doc)),indent=2))
