"""Exact projected one-parameter reconstruction of the CP-realizable candidate."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm
import sys,json,time,signal,argparse
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT))
from experiments.round51.exact_rejection import add,scale,mul,der,val,divrem,determinant,interval,trim,solve

def primitive(p):
 d=lcm(*(x.denominator for x in p));a=[int(x*d)for x in p];g=gcd(*a);a=[x//g for x in a]
 return [-x for x in a]if a[-1]<0 else a

def pgcd(a,b):
 while any(b):a,b=b,divrem(a,b)[1]
 return scale(a,1/a[-1])

def construct():
 l,r,a,b,s=6,10,3,1,1;al,rh,als,rhs=F(a,l),F(b,r),F(a-s,l),F(b+s,r);t1,t2=F(2*l-r,3),F(2*r-l,3);f,g=F(3*a-s,3*l),F(3*b+s,3*r)
 raw=[(0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),(0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1)]
 def cell(layer,kind,ix):
  if kind=='cube':i,j,k=ix;ids=[i,2+j,4+k]if layer==1 else[j,2+i,6+k]
  else:n,ll=ix;ids=([1]*n+[0]*(2-n)+[6+ll])if layer==1 else([3]*n+[2]*(2-n)+[4+ll])
  return [sum(raw[i][j]for i in ids)for j in range(5)]
 M=[[[F(0)]for _ in range(5)]for _ in range(5)];E=[[F(0)]*5 for _ in range(5)]
 def outer(v,weight,target=M):
  for i,j in product(range(5),repeat=2):target[i][j]=add(target[i][j],scale(weight,v[i]*v[j]))
 pops=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
 for i,pop in enumerate(pops):outer(raw[i],[F(3*(2 if i<4 else 1)*pop)])
 outer((a,r,b,-(a-s),-(b+s)),[F(-2,l+r)]);outer((-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s)),[F(-2*(l+r),9*l*l*r*r)])
 up=4*al-2+2*rh+2*als-(1-rhs)
 hard=[('cube',(1,0,0),[2-2*rh-2*als,F(1)]),('cube',(0,1,0),[2*rh,F(-1)]),('cube',(0,0,1),[2*als,F(-1)]),('cube',(0,1,1),[F(0),F(1)]),('line',(1,0),[1-rhs]),('line',(0,1),[rhs-up,F(1)]),('line',(1,1),[up,F(-1)])]
 soft=[('cube',(0,0,0),F(1,5),1),('cube',(0,0,1),F(2,5),0),('cube',(0,1,0),F(1),0),('cube',(1,0,0),F(2,5),-1),('line',(0,0),F(2,3),-1),('line',(0,1),F(1,3),0),('line',(1,0),F(0),1)]
 for kind,ix,w in hard:outer(cell(1,kind,ix),scale(w,-t1))
 for kind,ix,w,d in soft:
  row=cell(2,kind,ix);outer(row,[-t2*w])
  for i,j in product(range(5),repeat=2):E[i][j]-=t2*d*row[i]*row[j]
 bv=[F(2*a)*(1-f),F(-2*s,3),F(2*b)*(1-g),F(a-s)*(1-f),F(b+s)*(1-g)]
 indices=[0,2,3,4];P=[[M[i][j]for j in indices]for i in indices];bp=[bv[i]for i in indices];D=determinant(P);nums=[]
 for j in range(4):nums.append(determinant([[([bp[i]]if k==j else P[i][k])for k in range(4)]for i in range(4)]))
 full=[nums[0],[F(0)],nums[1],nums[2],nums[3]];N=[F(0)]
 for v,p in zip(bp,nums):N=add(N,scale(p,v))
 crit=add(mul(der(N),D),scale(mul(N,der(D)),-1));common=pgcd(crit,D);critical=divrem(crit,common)[0];critical=divrem(critical,pgcd(critical,der(critical)))[0]
 theta=primitive(critical)
 x,y,z,u,w=full;phi=add(mul(z,u),scale(mul(x,w),-1));assert trim(crit)==trim(scale(phi,2*t1))
 tau_num=scale(D,-bv[1])
 for j in range(5):tau_num=add(tau_num,mul(M[1][j],full[j]))
 tau_den=scale(z,t2)
 assert E[1][2]==E[2][1]==-t2 and all(E[i][j]==0 for i,j in product(range(5),repeat=2)if(i,j)not in((1,2),(2,1)))
 return dict(profile=[l,r,a,b,s],class_parameters=[16,3,10,7],theta_polynomial=theta,determinant=D,potential_numerators=full,energy_numerator=N,tau_numerator=tau_num,tau_denominator=tau_den,M0=M,E=E,b=bv,hard=hard,soft=soft)
if __name__=='__main__':
 signal.alarm(540);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'algebra.json');args=parser.parse_args();start=time.monotonic();d=construct();d['elapsed_seconds']=time.monotonic()-start;args.output.write_text(json.dumps(d,default=str,indent=2)+'\n');print('theta polynomial',d['theta_polynomial']);print('degrees',len(d['theta_polynomial'])-1,len(d['determinant'])-1);print('seconds',d['elapsed_seconds'])
