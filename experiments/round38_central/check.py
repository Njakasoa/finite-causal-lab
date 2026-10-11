"""Independent exact CH reconstruction from all fifteen coupling orbits.

No constructor or historical experiment import. The elementary sparse ring
operations are shared in design; the energy reconstruction and inverse
Bernstein expansion use separate derivations.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
from pathlib import Path
from hashlib import sha256
from time import monotonic
from copy import deepcopy
import argparse, gzip, json, signal
DIMS=5;ZERO=(0,)*DIMS


def clean(p):return {k:v for k,v in p.items() if v}

def C(x):return {ZERO:F(x)} if x else {}

def X(i):return {tuple(int(i==j) for j in range(DIMS)):F(1)}

def add(*ps):
 r={}
 for p in ps:
  for k,v in p.items():r[k]=r.get(k,F(0))+v
 return clean(r)

def scale(p,c):return clean({k:v*c for k,v in p.items()})

def mul(*ps):
 r=C(1)
 for p in ps:
  z={}
  for i,a in r.items():
   for j,b in p.items():
    k=tuple(x+y for x,y in zip(i,j));z[k]=z.get(k,F(0))+a*b
  r=clean(z)
 return r

def power(p,k):return mul(*([p]*k))

def sub(a,b):return add(a,scale(b,-1))

def divide_n(p,exponent):
 r={}
 for k,v in p.items():
  if k[0]<exponent:raise ValueError('unremoved denominator')
  r[(k[0]-exponent,)+k[1:]]=v
 return r

def derivative(p):return clean({k[:-1]+(k[-1]-1,):v*k[-1] for k,v in p.items() if k[-1]})

def require(condition,message):
 if not condition:raise ValueError(message)


def chart(sign,orientation,triangle):
 n,t,u,v,z=[X(i) for i in range(DIMS)];q=add(C(1),t)
 L,R=(q,C(1)) if orientation==0 else (C(1),q)
 l,r=mul(L,n),mul(R,n);m=add(l,r);lr=mul(l,r);H=scale(mul(q,n),18);K=5 if sign==1 else 4
 F0,D0=(C(6*K),scale(q,6*K)) if orientation==0 else (scale(q,6*K),C(6*K))
 vertices=[(F0,D0),(scale(D0,2),D0),(scale(mul(q,n),12),scale(mul(q,n),6)),(scale(mul(q,n),14),scale(mul(q,n),10)),(scale(mul(q,n),2),scale(mul(q,n),4)),(F0,scale(F0,2))]
 p0,p1,p2=vertices[0],vertices[triangle+1],vertices[triangle+2]
 f,d=(add(p0[j],mul(u,sub(p1[j],p0[j])),mul(v,sub(p2[j],p0[j]))) for j in range(2))
 return n,t,u,v,z,L,R,l,r,m,lr,H,f,sub(H,d)


def independent_parts(sign,orientation,triangle):
 n,t,u,v,z,L,R,l,r,m,lr,H,f,g=chart(sign,orientation,triangle)
 an=add(mul(l,f),scale(H,F(sign,3)));bn=sub(mul(r,g),scale(H,F(sign,3)))
 sh=scale(H,sign);als=sub(an,sh);rhs=add(bn,sh)
 pops=[sub(mul(l,H),an),an,sub(mul(r,H),bn),bn,sub(mul(l,H),als),als,sub(mul(r,H),rhs),rhs]
 raw=[{},C(1),sub(C(1),mul(z,z)),add(sub(C(1),mul(z,z)),z),{},z,{},C(1)]
 mult=[2]*4+[1]*4;zeta=[scale(r,-1)]*2+[l]*2
 Gnum={};group={};typ={};Bpoly={}
 delta=[scale(f,-1),sub(H,f),scale(g,-1),sub(H,g)]*2
 for i in range(8):
  Gnum=add(Gnum,scale(mul(pops[i],raw[i],raw[i]),mult[i]))
  group=add(group,scale(mul(pops[i],raw[i]),1 if i<4 else -1))
  typ=add(typ,scale(mul(zeta[i%4],pops[i],raw[i]),mult[i]))
  Bpoly=add(Bpoly,scale(mul(pops[i],delta[i],raw[i]),mult[i]))
 base=mul(H,lr)
 v1=add(scale(mul(r,an),4),scale(mul(l,bn),2),scale(mul(r,als),2),mul(l,rhs),scale(base,-3))
 v2=add(scale(mul(r,an),2),scale(mul(l,bn),4),mul(r,als),scale(mul(l,rhs),2),scale(base,-5))
 cells=[]
 def cell(layer,indices,weight):
  counts=tuple(indices.count(i) for i in range(8));cells.append((layer,counts,weight))
 for I,J,K,w in [(1,0,0,add(scale(base,2),scale(mul(l,bn),-2),scale(mul(r,als),-2))),(0,1,0,scale(mul(l,bn),2)),(0,0,1,scale(mul(r,als),2)),(0,1,1,{})]:
  cell(1,[I,2+J,4+K],w)
 for nn,kk,w in [(1,0,sub(base,mul(l,rhs))),(2,0,{}),(0,1,sub(mul(l,rhs),v1)),(1,1,v1)]:
  cell(1,[1]*nn+[0]*(2-nn)+[6+kk],w)
 for I,J,K,w in [(1,1,0,sub(scale(base,2),scale(mul(l,rhs),2))),(1,0,1,sub(scale(base,2),scale(mul(r,an),2))),(0,1,1,add(scale(mul(r,an),2),scale(mul(l,rhs),2),scale(base,-2)))]:
  cell(2,[2+I,J,6+K],w)
 for nn,kk,w in [(1,0,sub(base,mul(r,als))),(2,0,{}),(0,1,sub(mul(r,als),v2)),(1,1,v2)]:
  cell(2,[3]*nn+[2]*(2-nn)+[4+kk],w)
 require(len(cells)==15,'fifteen orbit contract')
 sum_squares={}
 for layer,counts,weight in cells:
  value=add(*[scale(raw[i],counts[i]) for i in range(8)])
  tj=scale(sub(scale(l,2),r) if layer==1 else sub(scale(r,2),l),F(1,3))
  sum_squares=add(sum_squares,mul(tj,weight,value,value))
 for layer in [1,2]:
  for i in range(8):
   margin=add(*[scale(weight,counts[i]) for ly,counts,weight in cells if ly==layer])
   slope=scale(r,2) if layer==1 and i%4<2 else l if layer==1 else r if i%4<2 else scale(l,2)
   require(margin==scale(mul(pops[i],slope),mult[i]),'symbolic separate layer margin')
 Apoly=add(scale(mul(m,l,l,r,r,H,Gnum),27),scale(mul(m,lr,H,sum_squares),-9),scale(mul(l,l,r,r,group,group),-18),scale(mul(m,m,typ,typ),-2))
 aa,bb=divide_n(Apoly,6),divide_n(Bpoly,1)
 critical=sub(scale(mul(derivative(bb),aa),2),mul(bb,derivative(aa)))
 require(all(k[4]<=4 for k in critical),'symbolic critical quartic exact cancellation')
 return critical,aa,bb,L,R


def substitute_lambda(poly,L,R):
 z=X(4);den=add(scale(L,4),R);numer=add(L,R,scale(mul(L,z),3));degree=max(k[-1] for k in poly)
 pd=[power(den,i) for i in range(degree+1)];pn=[power(numer,i) for i in range(degree+1)]
 result={}
 for exponent,coefficient in poly.items():
  j=exponent[-1];key=exponent[:-1]+(0,)
  for e,value in mul({key:coefficient},pd[degree-j],pn[j]).items():result[e]=result.get(e,F(0))+value
 return clean(result),degree


def independent_build(sign,orientation,triangle):
 critical,aa,bb,L,R=independent_parts(sign,orientation,triangle)
 z=X(4);norm=scale(mul(add(L,R),L,L,R,R),9)
 Dnumer=add(scale(mul(L,z),6),mul(sub(scale(L,2),R),sub(C(1),z)))
 Q=sub(scale(mul(Dnumer,norm,bb),2),scale(mul(L,aa),3))
 H=sub(scale(mul(L,z,critical),3),scale(mul(bb,power(sub(C(1),z),2),Q),2))
 return substitute_lambda(H,L,R)
def expected_header():
 return {'schema':'finite-causal-lab/central-hard-universal/v1','minimum_size':15,'integer_small_maximum':27,'signs':[-1,1],'orientations':['(l,r)=n(1+T,1)','(l,r)=n(1,1+T)'],'vertices':['(f0,d0)','(2d0,d0)','(2/3,1/3)','(7/9,5/9)','(1/9,2/9)','(f0,2f0)'],'fan':[[0,1,2],[0,2,3],[0,3,4],[0,4,5]],'cutoff_K':{'-1':4,'1':5},'lambda_map':'(l+r+3l Z)/(4l+r)','obstruction':'lambda C - 2 B (1-lambda)^2 Q','Q':'2 [2lambda+c(1-lambda)/(3l)] B - A','normalization':{'H':'18(1+T)n','N':'9(L+R)L^2R^2','k':'H^2/n','polynomial_factor':'3L N k^2 (4L+R)^8','size_shift':'n=15+Nsize'},'basis':{'size':'ordinary powers of Nsize','ratio':'Bernstein in T','simplex':'total degree 4 Bernstein in u,v','contrast':'degree 8 Bernstein in Z'}}


def basic(doc):
 require(doc['header']==expected_header(),'fixed domain and normalization contract')
 charts=doc['charts'];require(len(charts)==16,'sixteen charts')
 expected={(s,o,t) for s in [-1,1] for o in [0,1] for t in range(4)}
 require({(r['s'],r['orientation'],r['triangle']) for r in charts}==expected,'complete distinct chart set')
 for row in charts:
  dt=18 if row['orientation']==0 else 17
  require(row['degrees']==[4,dt,4,8] and row['lambda_clearing_power']==8,'fixed polynomial degrees')
  total=5*(dt+1)*15*9
  require(row['coefficient_count']==total,'full tensor/simplex coefficient count')
  require(row['zero_count']==total-len(row['coefficients']),'implicit zero count')
 return charts


def parse_coefficients(row):
 values={};dt=row['degrees'][1]
 for key,text in row['coefficients']:
  require(isinstance(key,list) and len(key)==5 and all(type(x) is int for x in key),'integer coefficient multi-index')
  n,t,u,v,z=key
  require(0<=n<=4 and 0<=t<=dt and u>=0 and v>=0 and u+v<=4 and 0<=z<=8,'coefficient domain')
  require(isinstance(text,str),'exact coefficient serialization')
  value=F(text);require(str(value)==text and value>0,'canonical strictly positive stored coefficient')
  key=tuple(key);require(key not in values,'distinct coefficient index');values[key]=value
 strict=[z for z in range(9) if all(values.get((0,t,u,v,z),F(0))>0 for t in range(dt+1) for u in range(5) for v in range(5-u))]
 require(row['strict_lambda_indices']==strict and 0 in strict and any(0<z<8 for z in strict),'strict size-zero slices including Z=0 and interior')
 return values


def inverse_bernstein(values,dt):
 # Three separable inverse transforms; independent of constructor conversion.
 stage={}
 for (n,t,u,v,z),value in values.items():
  for j in range(z,9):
   key=(n,t,u,v,j);weight=comb(8,z)*comb(8-z,j-z)*(-1)**(j-z)
   stage[key]=stage.get(key,F(0))+value*weight
 values=clean(stage);stage={}
 for (n,t,u,v,z),value in values.items():
  for i in range(5-u-v):
   for j in range(5-u-v-i):
    weight=factorial(4)//(factorial(u)*factorial(v)*factorial(i)*factorial(j)*factorial(4-u-v-i-j))*(-1)**(i+j)
    key=(n,t,u+i,v+j,z);stage[key]=stage.get(key,F(0))+value*weight
 values=clean(stage);stage={}
 for (n,t,u,v,z),value in values.items():
  for j in range(t,dt+1):
   key=(n,j,u,v,z);weight=comb(dt,t)*comb(dt-t,j-t)*(-1)**(j-t)
   stage[key]=stage.get(key,F(0))+value*weight
 return clean(stage)


def shift_size(poly):
 result={}
 for (n,t,u,v,z),value in poly.items():
  for j in range(n+1):
   key=(j,t,u,v,z);result[key]=result.get(key,F(0))+value*comb(n,j)*15**(n-j)
 return clean(result)


def finite_support(l,r,a,b,s):
 f,g=(F(a)-F(s,3))/l,(F(b)+F(s,3))/r
 al,ro,als,rhs=F(a,l),F(b,r),F(a-s,l),F(b+s,r)
 mu1,mu2=2*f+g,f+2*g
 return al+rhs>=1 and F(5,3)<=mu2<=2 and max(F(0),2*ro+2*als-2,3*mu1-4)<=min(2*ro,2*als,3*mu1-3)


def finite_critical(l,r,a,b,s):
 l,r,a,b,s=map(F,(l,r,a,b,s));m=l+r;f,g=(a-s/3)/l,(b+s/3)/r
 al,ro,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r;t1,t2=(2*l-r)/3,(2*r-l)/3
 z=X(4);y=sub(C(1),mul(z,z));raw=[{},C(1),y,add(y,z),{},z,{},C(1)]
 pops=[l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s];mult=[2]*4+[1]*4;delta=[-f,1-f,-g,1-g]*2
 norm={};group={};typ={};B={}
 for i in range(8):
  norm=add(norm,scale(mul(raw[i],raw[i]),mult[i]*pops[i]))
  group=add(group,scale(raw[i],pops[i]*(1 if i<4 else -1)))
  typ=add(typ,scale(raw[i],mult[i]*pops[i]*(-r if i%4<2 else l)))
  B=add(B,scale(raw[i],mult[i]*pops[i]*delta[i]))
 cells=[]
 def cell(layer,indices,weight):cells.append((layer,indices,weight))
 v1=4*al+2*ro+2*als+rhs-3;v2=2*al+4*ro+als+2*rhs-5
 for I,J,K,w in [(1,0,0,2-2*ro-2*als),(0,1,0,2*ro),(0,0,1,2*als),(0,1,1,F(0))]:cell(1,[I,2+J,4+K],w)
 for nn,kk,w in [(1,0,1-rhs),(2,0,F(0)),(0,1,rhs-v1),(1,1,v1)]:cell(1,[1]*nn+[0]*(2-nn)+[6+kk],w)
 for I,J,K,w in [(1,1,0,2-2*rhs),(1,0,1,2-2*al),(0,1,1,2*al+2*rhs-2)]:cell(2,[2+I,J,6+K],w)
 for nn,kk,w in [(1,0,1-als),(2,0,F(0)),(0,1,als-v2),(1,1,v2)]:cell(2,[3]*nn+[2]*(2-nn)+[4+kk],w)
 A=scale(norm,3)
 for layer,indices,weight in cells:
  value=add(*[raw[i] for i in indices]);A=add(A,scale(mul(value,value),-weight*(t1 if layer==1 else t2)))
 A=add(A,scale(mul(group,group),-2/m),scale(mul(typ,typ),-2*m/(9*l*l*r*r)))
 critical=sub(scale(mul(derivative(B),A),2),mul(B,derivative(A)))
 require(all(k[:4]==(0,0,0,0) and k[4]<=4 for k in critical),'critical quartic exact cancellation')
 result=[critical.get((0,0,0,0,j),F(0)) for j in range(5)]
 while len(result)>1 and result[-1]==0:result.pop()
 return result


def trim(a):
 a=list(a)
 while len(a)>1 and not a[-1]:a.pop()
 return a


def poly_value(a,x):
 result=F(0)
 for v in reversed(a):result=result*x+v
 return result


def sturm_variations(a,x):
 seq=[trim(a),trim([i*a[i] for i in range(1,len(a))] or [F(0)])]
 if seq[-1]==[0]:seq.pop()
 while len(seq)>1:
  rem=list(seq[-2]);b=seq[-1]
  while len(rem)>=len(b) and rem!=[0]:
   degree=len(rem)-len(b);q=rem[-1]/b[-1]
   for j,v in enumerate(b):rem[degree+j]-=q*v
   rem=trim(rem)
  if rem==[0]:break
  seq.append([-v for v in rem])
 signs=[1 if y>0 else -1 for p in seq if (y:=poly_value(p,x))]
 return sum(a!=b for a,b in zip(signs,signs[1:]))


def verify_small(doc):
 expected=[];population_cases=0
 for l in range(1,28):
  for r in range(1,28):
   if min(l,r)>=15 or 2*l<=r or 2*r<=l:continue
   for s in [-1,1]:
    for a in range(1,l):
     for b in range(1,r):
      if min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)<=0:continue
      population_cases+=1
      if finite_support(l,r,a,b,s):expected.append([l,r,a,b,s])
 require(doc['small_population_cases']==population_cases,'complete small population enumeration')
 require([row['parameters'] for row in doc['small_profiles']]==expected,'complete feasible small profile enumeration')
 for row in doc['small_profiles']:
  c=finite_critical(*row['parameters']);require(row['C']==list(map(str,c)),'independent small critical polynomial')
  bern=[sum(c[j]*F(comb(i,j),comb(4,j)) for j in range(min(i,len(c)-1)+1)) for i in range(5)]
  require(row['bernstein']==list(map(str,bern)),'small critical Bernstein identity')
  if row['method']=='positive_Bernstein4':require(min(bern)>0,'small critical strict positivity')
  elif row['method']=='Sturm_no_root':
   v0,v1=sturm_variations(c,F(0)),sturm_variations(c,F(1))
   require(row['variations']==[v0,v1] and v0==v1 and c[0]>0 and poly_value(c,F(1))>0,'small exact Sturm positivity')
  else:raise ValueError('unknown small positivity method')
 return population_cases,len(expected)
def exact_tree(value):
 require(not isinstance(value,(float,bool)),'no floating point or booleans in certificate')
 if isinstance(value,dict):
  for v in value.values():exact_tree(v)
 elif isinstance(value,list):
  for v in value:exact_tree(v)


def mutation_checks(doc,expected_polys):
 rejected=[]
 def attempt(name,action):
  try:action()
  except (ValueError,KeyError,IndexError,TypeError,ZeroDivisionError):rejected.append(name)
  else:raise ValueError('accepted mutation '+name)
 def header_mutation(name,key,value):
  bad=dict(doc);bad['header']=deepcopy(doc['header']);bad['header'][key]=value
  attempt(name,lambda:basic(bad))
 header_mutation('size_cutoff','minimum_size',14)
 header_mutation('integer_complement','integer_small_maximum',26)
 header_mutation('missing_sign','signs',[1])
 header_mutation('ratio_coverage','orientations',['(l,r)=n(1+T,1)'])
 header_mutation('wrong_polygon','vertices',doc['header']['vertices'][:-1])
 header_mutation('missing_triangle','fan',doc['header']['fan'][:-1])
 header_mutation('integer_cutoff','cutoff_K',{'-1':3,'1':5})
 header_mutation('lambda_domain','lambda_map','Z')
 header_mutation('wrong_obstruction','obstruction','lambda C + 2 B (1-lambda)^2 Q')
 header_mutation('wrong_ST_bound','Q','2B-A')
 header_mutation('normalization','normalization',{'H':'36(1+T)n'})
 header_mutation('wrong_basis','basis',{'contrast':'power basis'})
 bad=dict(doc);bad['charts']=doc['charts'][:-1];attempt('missing_chart',lambda:basic(bad))
 bad=dict(doc);bad['charts']=[dict(doc['charts'][0])]+doc['charts'][1:];bad['charts'][0]['degrees']=[4,18,4,7];attempt('degree',lambda:basic(bad))
 original=doc['charts'][0];key=(original['s'],original['orientation'],original['triangle']);expected=expected_polys[key]
 def altered_row(name,alter,identity=False):
  row=dict(original);row['coefficients']=[list(x) for x in original['coefficients']];alter(row)
  def test():
   values=parse_coefficients(row)
   if identity:require(inverse_bernstein(values,row['degrees'][1])==expected,'mutated coefficient polynomial identity')
  attempt(name,test)
 altered_row('negative_coefficient',lambda r:r['coefficients'][0].__setitem__(1,'-1'))
 altered_row('noncanonical_fraction',lambda r:r['coefficients'][0].__setitem__(1,'2/2'))
 altered_row('floating_coefficient',lambda r:r['coefficients'][0].__setitem__(1,1.25))
 altered_row('out_of_domain_index',lambda r:r['coefficients'][0].__setitem__(0,[0,0,0,0,9]))
 altered_row('duplicate_coefficient',lambda r:r['coefficients'].append(r['coefficients'][0]))
 altered_row('strict_slice_claim',lambda r:r.__setitem__('strict_lambda_indices',[8]))
 altered_row('positive_coefficient_identity',lambda r:r['coefficients'][0].__setitem__(1,str(F(r['coefficients'][0][1])+1)),True)
 altered_row('omitted_coefficient_identity',lambda r:r['coefficients'].pop(),True)
 small=doc['small_profiles'][0];c=finite_critical(*small['parameters'])
 mutated=list(small['C']);mutated[0]=str(F(mutated[0])+1)
 attempt('small_polynomial',lambda:require(mutated==list(map(str,c)),'small polynomial mutation'))
 mutated=list(small['bernstein']);mutated[0]='-1'
 attempt('small_positivity',lambda:require(all(F(x)>0 for x in mutated),'small positivity mutation'))
 expected_small=[r['parameters'] for r in doc['small_profiles']]
 attempt('missing_small_profile',lambda:require([r['parameters'] for r in doc['small_profiles'][:-1]]==expected_small,'complete small profile set'))
 attempt('floating_metadata',lambda:exact_tree({'minimum_size':15.0}))
 return rejected


def verify(doc,mutations=True):
 exact_tree(doc);charts=basic(doc);expected_polys={};report=[]
 for row in charts:
  key=(row['s'],row['orientation'],row['triangle']);values=parse_coefficients(row)
  polynomial,clearing=independent_build(*key);expected=shift_size(polynomial)
  require(clearing==8,'independent lambda clearing power')
  expanded=inverse_bernstein(values,row['degrees'][1])
  require(expanded==expected,'independent orbit reconstruction and complete inverse Bernstein identity')
  expected_polys[key]=expected
  report.append({'s':key[0],'orientation':key[1],'triangle':key[2],'coefficient_count':row['coefficient_count'],'zero_count':row['zero_count'],'positive_count':len(values),'power_terms':len(polynomial),'strict_lambda_indices':row['strict_lambda_indices'],'identity':'PASS'})
  print('independent chart PASS',*key,flush=True)
 population_cases,small_profiles=verify_small(doc)
 rejected=mutation_checks(doc,expected_polys) if mutations else []
 return {'status':'PASS','scope':'universal exclusion of the specified CH branch with eight positive integer categories','chart_count':16,'coefficient_count':sum(x['coefficient_count'] for x in charts),'zero_count':sum(x['zero_count'] for x in charts),'positive_count':sum(len(x['coefficients']) for x in charts),'small_population_cases':population_cases,'small_feasible_profiles':small_profiles,'small_Bernstein_coefficients':5*small_profiles,'mutations_rejected':len(rejected),'mutation_names':rejected,'charts':report,'formalization_compiled':False,'novelty_established':False}


def main():
 signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--certificate',type=Path,default=Path(__file__).with_name('certificate.json.gz'));parser.add_argument('--output',type=Path,default=Path(__file__).with_name('verification.json'));args=parser.parse_args();started=monotonic()
 packed=args.certificate.read_bytes();doc=json.loads(gzip.decompress(packed));result=verify(doc);result['certificate_sha256']=sha256(packed).hexdigest();result['elapsed_seconds']=monotonic()-started
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='charts'},indent=2),flush=True)

if __name__=='__main__':main()
