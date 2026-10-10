"""Independent exact verification of IT witnesses, including large memories."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys
signal.alarm(470)

def require(ok,msg):
 if not ok:raise ValueError(msg)
def rational(x):
 require(type(x)in(str,int),'inexact scalar');return F(x)
def frac(x):return x-x.numerator//x.denominator

def verify(doc):
 require(doc['schema']=='finite-causal-lab/three-round-integer-type-boundary/v1','schema')
 require(len(doc['cases'])==7,'seven controls')
 results=[]
 for row in doc['cases']:
  m,T,r,q=(row[k]for k in('m','T','r','q_seed'));require(all(type(x)is int for x in(m,T,r,q)),'integer parameters')
  require(r>=1 and T==3 and m==3*r and q>=2*m*T,'IT parameters/seed');l=m-r;k,h=divmod(T*r,m)
  a=(m-h)*q+r*(k+1-T);b=h*q+r*(T-k)
  dL=F((T-k)*a,T*l);dH=F(k*a,T*r)
  require(k==1 and h==0 and dL==dH==q-F(1,3),'relaxed degrees')
  require(frac(dL)==frac(dH)==F(2,3)and row['period']==1,'fractions/period')
  counts=row['high_mark_counts'];require(len(counts)==3 and all(type(x)is int for x in counts),'mark counts')
  require(sum(counts)==2*r and max(counts)-min(counts)<=1,'balanced canonical counts')
  pops=row['populations'];expected=[[ai,2*r-ai,r-ai,ai]for ai in counts]
  require(pops==expected and all(n>=0 for ns in pops for n in ns),'populations')
  # Check the CP marginals of both finite layers: endpoint slopes do not erase the upper finite layer.
  totals=[0,0];high_totals=[0,0]
  for ns in pops:
   layer_sum=[0,0]
   for c,n in enumerate(ns):
    high=c//2;marked=c%2;degree=q-1+marked;upper=q+high-degree
    require(0<=degree<=a and 0<=upper<=b,'CP cell degree bounds')
    layer_sum[0]+=n*degree;layer_sum[1]+=n*upper
    totals[0]+=n*degree;totals[1]+=n*upper
    if high:high_totals[0]+=n*degree;high_totals[1]+=n*upper
   require(layer_sum==[a,b],'CP mode sums')
  require(totals==[T*a,T*b]and high_totals==[k*a,(k+1)*b],'CP total/type sums')
  marginal=[[F(0)]*4 for _ in range(3)];moment=[[F(0)]*4 for _ in range(3)]
  delta=[F(-2,3),F(1,3),F(-2,3),F(1,3)];p=list(map(rational,row['potential']))
  require(p==[x/3 for x in delta],'dual potential')
  seen=set();mass=F(0)
  for cell in row['weights']:
   i,j=cell['high_mode'],cell['unmarked_mode'];require(type(i)is int and type(j)is int and 0<=i<3 and 0<=j<3,'mode indices')
   require((i,j)not in seen,'duplicate type');seen.add((i,j));cs=cell['categories'];require(len(cs)==3 and all(type(c)is int and 0<=c<4 for c in cs),'categories')
   require([t for t,c in enumerate(cs)if c//2]==[i]and[t for t,c in enumerate(cs)if c%2==0]==[j],'one high/one unmarked')
   w=rational(cell['mass']);require(w>0,'positive orbit mass');mass+=w
   label_count=1
   for t,c in enumerate(cs):label_count*=pops[t][c]
   require(label_count>0 and type(cell['labels'])is int and cell['labels']==label_count,'orbit cardinality')
   require(rational(cell['per_label'])*label_count==w,'uniform labelled lift')
   charge_sum=sum(delta[c]for c in cs);potential_sum=sum(p[c]for c in cs)
   require(charge_sum==potential_sum==0,'zero cell charge sum')
   for t,c in enumerate(cs):marginal[t][c]+=w;moment[t][c]+=w*potential_sum
  require(mass==m and marginal==pops,'all category/layer marginals')
  for t,ns in enumerate(pops):
   require(sum(n*delta[c]for c,n in enumerate(ns))==0,'mode gauge')
   for c,n in enumerate(ns):require(3*n*p[c]-moment[t][c]==n*delta[c],'full stationarity')
  N=sum(n*delta[c]**2 for ns in pops for c,n in enumerate(ns));energy=sum(n*delta[c]*p[c]for ns in pops for c,n in enumerate(ns))
  require(N==2*r and energy==N/3==rational(row['energy']),'sharp global N/3 bound')
  c_IG=F(1,3);require(c_IG*c_IG*energy/(2*m)==rational(row['coefficient'])==F(1,81),'coefficient')
  results.append(dict(r=r,types=len(seen),categories=sum(n>0 for ns in pops for n in ns),energy=str(energy),CP_seed=q))
 return results

def mutations(doc):
 cases=[]
 def add(name,fn):
  d=deepcopy(doc);fn(d);cases.append((name,d))
 add('parameters',lambda d:d['cases'][0].__setitem__('m',4))
 add('population',lambda d:d['cases'][0]['populations'][0].__setitem__(0,2))
 add('mass',lambda d:d['cases'][0]['weights'][0].__setitem__('mass','2'))
 add('missing_type',lambda d:d['cases'][0]['weights'].pop())
 add('labelled_probability',lambda d:d['cases'][1]['weights'][0].__setitem__('per_label','1'))
 add('potential',lambda d:d['cases'][0]['potential'].__setitem__(0,'-1/9'))
 add('energy',lambda d:d['cases'][0].__setitem__('energy','1'))
 add('coefficient',lambda d:d['cases'][0].__setitem__('coefficient','1/27'))
 add('period',lambda d:d['cases'][0].__setitem__('period',2))
 add('float',lambda d:d['cases'][0]['weights'][0].__setitem__('mass',1.0))
 rejected=[]
 for name,bad in cases:
  try:verify(bad)
  except(ValueError,TypeError,KeyError,IndexError,ZeroDivisionError):rejected.append(name)
  else:raise ValueError('accepted mutation '+name)
 return rejected

if __name__=='__main__':
 p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('boundary_certificate.json');doc=json.loads(p.read_text())
 print(json.dumps(dict(status='PASS',cases=verify(doc),rejected=mutations(doc)),indent=2))
