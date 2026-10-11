"""Exact algebraic root isolation and transport-slack rejection of a diagnostic.
No claim that its integer populations are realized by an IG class.
"""
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
import json,signal,time,argparse
HERE=Path(__file__).resolve().parent

def output_path():
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'exact_rejection.json');return p.parse_args().output

def trim(a):
 a=list(a)
 while len(a)>1 and not a[-1]:a.pop()
 return a

def add(a,b):return trim([(a[i]if i<len(a)else 0)+(b[i]if i<len(b)else 0)for i in range(max(len(a),len(b)))])
def scale(a,s):return trim([x*s for x in a])
def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 return trim(c)
def der(a):return trim([i*a[i]for i in range(1,len(a))]or[F(0)])
def val(a,t):
 x=F(0)
 for c in reversed(a):x=x*t+c
 return x

def divrem(a,b):
 a=trim(a);b=trim(b);q=[F(0)]*max(1,len(a)-len(b)+1)
 while any(a)and len(a)>=len(b):
  k=len(a)-len(b);v=a[-1]/b[-1];q[k]+=v;a=add(a,[F(0)]*k+scale(b,-v))
 return trim(q),a

def determinant(a):
 n=len(a);out=[F(0)]
 for p in permutations(range(n)):
  term=[F((-1)**sum(p[i]>p[j]for i in range(n)for j in range(i+1,n)))]
  for i in range(n):term=mul(term,a[i][p[i]])
  out=add(out,term)
 return out

def interval(poly,lo,hi):
 low=high=F(0)
 for c in reversed(poly):
  products=(low*lo,low*hi,high*lo,high*hi);low=min(products)+c;high=max(products)+c
 return low,high

def solve(a,b):
 a=[list(map(F,r))+[F(v)]for r,v in zip(a,b)];n=len(b)
 for k in range(n):
  j=next(i for i in range(k,n)if a[i][k]);a[k],a[j]=a[j],a[k];v=a[k][k];a[k]=[x/v for x in a[k]]
  for i in range(n):
   if i!=k:
    v=a[i][k];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
 return [r[-1]for r in a]

def main():
 signal.alarm(500);start=time.monotonic();l,r,a,b,s=5,8,3,1,1
 raw=[(0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),(0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1)]
 def cell(layer,kind,ix):
  if kind=='cube':i,j,k=ix;ids=[i,2+j,4+k]if layer==1 else[j,2+i,6+k]
  else:n,ll=ix;ids=([1]*n+[0]*(2-n)+[6+ll])if layer==1 else([3]*n+[2]*(2-n)+[4+ll])
  return [sum(raw[i][j]for i in ids)for j in range(5)]
 al,rh,als,rhs=F(a,l),F(b,r),F(a-s,l),F(b+s,r);t1,t2=F(2*l-r,3),F(2*r-l,3);f,g=F(3*a-s,3*l),F(3*b+s,3*r)
 M=[[[F(0)]for _ in range(5)]for _ in range(5)]
 def outer(v,w):
  for i,j in product(range(5),repeat=2):M[i][j]=add(M[i][j],scale(w,v[i]*v[j]))
 for i,pop in enumerate((l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)):outer(raw[i],[F(3*(2 if i<4 else 1)*pop)])
 outer((a,r,b,-(a-s),-(b+s)),[F(-2,l+r)]);outer((-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s)),[F(-2*(l+r),9*l*l*r*r)])
 nu0=4*al-2+2*rh+2*als;P=1-rhs;upper=nu0-rhs-P
 hard=[('cube',(1,0,0),[2-2*rh-2*als,F(1)]),('cube',(0,1,0),[2*rh,F(-1)]),('cube',(0,0,1),[2*als,F(-1)]),('cube',(0,1,1),[F(0),F(1)]),('line',(1,0),[P-upper,F(1)]),('line',(2,0),[upper,F(-1)]),('line',(1,1),[rhs])]
 soft=[('cube',(0,0,0),F(3,10)),('cube',(0,0,1),F(1,2)),('cube',(0,1,0),F(6,5)),('line',(0,0),F(1,10)),('line',(0,1),F(2,5)),('line',(1,0),F(1,2))]
 # Check both complete marginal systems before forming the matrices.
 def margin_column(kind,ix):
  if kind=='cube':i,j,k=ix;return (1,0,j,k,0,i)
  n,ll=ix;return (0,1,0,0,ll,n)
 for rows,target in ((hard,(2,1,2*rh,2*als,rhs,4*al)),([(k,ix,[mass])for k,ix,mass in soft],(2,1,2*al,2*rhs,als,4*rh))):
  for j,value in enumerate(target):
   actual=[F(0)]
   for kind,ix,mass in rows:actual=add(actual,scale(mass,margin_column(kind,ix)[j]))
   assert actual==[F(value)]
 for kind,ix,w in hard:outer(cell(1,kind,ix),scale(w,-t1))
 for kind,ix,w in soft:outer(cell(2,kind,ix),[-t2*w])
 bv=[F(2*a)*(1-f),F(-2*s,3),F(2*b)*(1-g),F(a-s)*(1-f),F(b+s)*(1-g)]
 D=determinant(M);nums=[]
 for j in range(5):nums.append(determinant([[([bv[i]]if k==j else M[i][k])for k in range(5)]for i in range(5)]))
 N=[F(0)]
 for v,p in zip(bv,nums):N=add(N,scale(p,v))
 crit=add(mul(der(N),D),scale(mul(N,der(D)),-1));sturm=[crit,der(crit)]
 while any(sturm[-1]):
  rem=divrem(sturm[-2],sturm[-1])[1]
  if not any(rem):break
  sturm.append(scale(rem,-1))
 lo,hi=F(23447860959,10**11),F(23447860961,10**11)
 def changes(t):
  signs=[1 if val(p,t)>0 else -1 for p in sturm if val(p,t)]
  return sum(x!=y for x,y in zip(signs,signs[1:]))
 assert changes(lo)-changes(hi)==1 and val(crit,lo)*val(crit,hi)<0
 assert interval(D,lo,hi)[0]>0
 # Compare rational numerators; D is strictly positive on the interval.
 x,y,z,u,w=nums
 assert trim(crit)==trim(scale(add(mul(x,add(y,scale(x,-1))),mul(z,u)),2*t1))
 for p in (x,z,u,w,add(x,scale(z,-1)),add(x,scale(u,-1)),add(x,scale(w,-1))):assert interval(p,lo,hi)[0]>0
 for _,_,mass in hard:assert interval(mass,lo,hi)[0]>0
 def col(kind,ix):
  if kind=='cube':i,j,k=ix;return [1,0,j,k,0,i]
  n,ll=ix;return [0,1,0,0,ll,n]
 def cost(kind,ix):
  if kind=='cube':i,j,k=ix;return add(add(scale(mul(z,x),i*j),scale(mul(z,w),i*k)),scale(mul(x,w),j*k))
  n,ll=ix;return add(add(scale(mul(z,z),int(n==2)),scale(mul(z,y),n)),scale(mul(z,u),n*ll))
 costs=[cost(kind,ix)for kind,ix,_ in soft];dual=[[]for _ in range(6)]
 for power in range(max(map(len,costs))):
  coeff=solve([col(kind,ix)for kind,ix,_ in soft],[(p[power]if power<len(p)else 0)for p in costs])
  for i,v in enumerate(coeff):dual[i].append(v)
 rejected=[]
 for kind,ix in [('cube',v)for v in product((0,1),repeat=3)]+[('line',(n,ll))for n,ll in product(range(3),range(2))]:
  slack=cost(kind,ix)
  for factor,p in zip(col(kind,ix),dual):slack=add(slack,scale(p,-factor))
  bounds=interval(slack,lo,hi)
  if bounds[1]<0:rejected.append(dict(cell=[kind,ix],numerator=list(map(str,slack)),interval=list(map(str,bounds))))
 assert rejected
 doc=dict(status='PASS_EXACT_REJECTION',profile=[l,r,a,b,s],scope='Isolated algebraic critical point of an admissible coupling family; violates full soft transport dual. IG realization not asserted.',theta_interval=[str(lo),str(hi)],root_count=1,critical_polynomial=list(map(str,crit)),determinant=list(map(str,D)),potential_numerators=[list(map(str,p))for p in nums],negative_soft_slacks=rejected,elapsed_seconds=time.monotonic()-start)
 output_path().write_text(json.dumps(doc,indent=2)+'\n');print(json.dumps({k:v for k,v in doc.items()if k not in ('critical_polynomial','determinant','potential_numerators','negative_soft_slacks')},indent=2));print('negative_slacks',len(rejected))
if __name__=='__main__':main()
