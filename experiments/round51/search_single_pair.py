"""Bounded FLOATING discovery on generic six-cell soft supports. Not a proof."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,time,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];sys.path.insert(0,str(ROOT))
from experiments.round50_scalar.count_model import cell_row,RAW

def solve(a,b):
 a=[list(map(float,r))+[float(v)]for r,v in zip(a,b)];n=len(b)
 for k in range(n):
  p=max(range(k,n),key=lambda i:abs(a[i][k]))
  if abs(a[p][k])<1e-10:return None
  a[k],a[p]=a[p],a[k];v=a[k][k];a[k]=[x/v for x in a[k]]
  for i in range(n):
   if i!=k:
    v=a[i][k];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
 return [r[-1]for r in a]
def outer(M,row,factor):
 for i,j in product(range(5),repeat=2):M[i][j]+=float(factor)*row[i]*row[j]
def evaluate(M,D,b,t):
 v=solve([[M[i][j]+t*D[i][j]for j in range(5)]for i in range(5)],b)
 if v is None:return None,None
 return sum(v[i]*D[i][j]*v[j]for i,j in product(range(5),repeat=2)),v

def main():
 start=time.monotonic();supports=[r for r in json.loads((HERE/'soft_orders.json').read_text())['supports']if r['rank']==len(r['cells'])==6]
 patterns=[(0,0,0),(0,1,1),(1,0,1),(1,1,2),(1,0,0),(0,1,2)]
 out=dict(status='BOUNDED_FLOAT_DISCOVERY',scope='No irrationality or general impossibility certificate; arbitrary integer profiles not necessarily realized IG classes',profiles=0,feasible_faces=0,critical_roots=0,strict_hard_roots=0,candidates=[],closest=[])
 for l,r in product(range(3,9),repeat=2):
  if not (2*l>r and 2*r>l):continue
  for a,b,s in product(range(1,l),range(1,r),(-1,1)):
   if time.monotonic()-start>500:out['stopped_at_time_budget']=True;break
   pops=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
   if min(pops)<=0:continue
   out['profiles']+=1
   al,rh,als,rhs=F(a,l),F(b,r),F(a-s,l),F(b+s,r);f,g=F(3*a-s,3*l),F(3*b+s,3*r);t1,t2=F(2*l-r,3),F(2*r-l,3)
   vec=[F(2*a)*(1-f),F(-2*s,3),F(2*b)*(1-g),F(a-s)*(1-f),F(b+s)*(1-g)]
   base=[[0.0]*5 for _ in range(5)]
   for i,pop in enumerate(pops):outer(base,RAW[i],3*(2 if i<4 else 1)*pop)
   outer(base,(a,r,b,-(a-s),-(b+s)),F(-2,l+r));outer(base,(-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s)),F(-2*(l+r),9*l*l*r*r))
   point=(1,al,rh,als,rhs);soft=[]
   for row in supports:
    weights=[sum(F(x)*v for x,v in zip(w,point))for w in row['particular']]
    if min(weights)<0:continue
    sm=[v[:]for v in base]
    for cell,w in zip(row['cells'],weights):outer(sm,cell_row(2,*cell),-t2*w)
    soft.append((row['cells'],weights,sm))
   for eh,lh,other in patterns:
    pair=rhs if lh else 1-rhs;nu0=4*al-2+2*rh+2*als;up=nu0-other*(1-pair)-eh*pair
    hard=[('cube',(1,0,0),2-2*rh-2*als,1),('cube',(0,1,0),2*rh,-1),('cube',(0,0,1),2*als,-1),('cube',(0,1,1),F(0),1),('line',(eh,lh),pair-up,1),('line',(eh+1,lh),up,-1),('line',(other,1-lh),1-pair,0)]
    lo=max(-w/d for _,_,w,d in hard if d>0);hi=min(-w/d for _,_,w,d in hard if d<0)
    if lo>=hi:continue
    D=[[0.0]*5 for _ in range(5)];H=[[0.0]*5 for _ in range(5)]
    for kind,ix,w,d in hard:outer(H,cell_row(1,kind,ix),-t1*w);outer(D,cell_row(1,kind,ix),-t1*d)
    for cells,weights,sm in soft:
     out['feasible_faces']+=1;M=[[sm[i][j]+H[i][j]for j in range(5)]for i in range(5)];left=float(lo)+float(hi-lo)*1e-7;right=float(hi)-float(hi-lo)*1e-7
     ql,_=evaluate(M,D,vec,left);qr,_=evaluate(M,D,vec,right)
     if ql is None or qr is None or ql<=1e-9 or qr>=-1e-9:continue
     for iteration in range(45):
      mid=(left+right)/2;q,v=evaluate(M,D,vec,mid)
      if q is None:break
      if q>0:left=mid
      else:right=mid
     if q is None:continue
     out['critical_roots']+=1;x,y,z,u,w=v
     if not(x>max(z,u)>0 and z>0 and u>0 and w>0):continue
     if abs(y-(eh*x+lh*w-z*u/x))>1e-6:continue
     t=w/x
     if (eh,lh,other)==(0,1,1)or(eh,lh,other)==(1,0,1):
      if t>=1:continue
     if (eh,lh,other)in ((1,0,0),(0,1,2))and t<=1:continue
     out['strict_hard_roots']+=1
     def col(cell):
      kind,ix=cell
      if kind=='cube':i,j,k=ix;return [1,0,j,k,0,i]
      n,l0=ix;return [0,1,0,0,l0,n]
     def cost(cell):
      kind,ix=cell
      if kind=='cube':i,j,k=ix;return z*x*i*j+z*w*i*k+x*w*j*k
      n,l0=ix;return z*z*(n==2)+z*y*n+z*u*n*l0
     dual=solve([col(c)for c in cells],[cost(c)for c in cells]);assert dual is not None
     allcells=[('cube',ix)for ix in product((0,1),repeat=3)]+[('line',(n,ll))for n,ll in product(range(3),range(2))]
     slack=min(cost(c)-sum(vv*dd for vv,dd in zip(col(c),dual))for c in allcells)
     rec=dict(profile=[l,r,a,b,s],pattern=[eh,lh,other],theta=mid,potential=v,min_soft_slack=slack,cells=cells,weights=list(map(str,weights)))
     if slack>=-1e-8:out['candidates'].append(rec)
     out['closest'].append(rec);out['closest']=sorted(out['closest'],key=lambda d:d['min_soft_slack'],reverse=True)[:8]
  else:continue
  break
 out['elapsed_seconds']=time.monotonic()-start;out['parameters']=dict(l_range=[3,8],r_range=[3,8],epsilon=1e-7,bisection_iterations=45,max_seconds=500)
 (HERE/'search_single_pair.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in ('candidates','closest')},indent=2));print('candidates',len(out['candidates']))
if __name__=='__main__':main()
