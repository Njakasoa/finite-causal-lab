"""Bounded floating discovery preserving both hard and soft free masses."""
from fractions import Fraction as F
from itertools import product,combinations
from pathlib import Path
import sys,json,time,signal
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(ROOT))
from experiments.round51.search_single_pair import solve,outer
from experiments.round52_arithmetic.realization import realize
from experiments.round50_scalar.count_model import RAW,cell_row
PATTERNS=[(0,0,0),(0,1,1),(1,0,1),(1,1,2),(1,0,0),(0,1,2)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(M,v):return[dot(row,v)for row in M]
def bounds(weights,direction):
 if any(w<0 for w,d in zip(weights,direction)if not d):return None
 lo=max((-w/d for w,d in zip(weights,direction)if d>0),default=None);hi=min((-w/d for w,d in zip(weights,direction)if d<0),default=None)
 return (float(lo),float(hi))if lo is not None and hi is not None and lo<hi else None

def minimize(M,Ds,b,box):
 ts=[(lo+hi)/2 for lo,hi in box]
 def at(ts):
  mat=[[M[i][j]+sum(t*D[i][j]for t,D in zip(ts,Ds))for j in range(5)]for i in range(5)];v=solve(mat,b)
  if v is None:return None
  dv=[mv(D,v)for D in Ds];g=[-dot(v,q)for q in dv]
  return mat,v,dv,g,dot(b,v)
 for iteration in range(55):
  info=at(ts)
  if info is None:return None
  mat,v,dv,g,energy=info
  if max(map(abs,g))<1e-9:return ts,v,iteration
  inverse=[solve(mat,q)for q in dv]
  if any(x is None for x in inverse):return None
  H=[[2*dot(q,z)for z in inverse]for q in dv];step=solve(H,[-v for v in g])
  if step is None or dot(step,g)>=0:return None
  alpha=1.0
  for t,d,(lo,hi)in zip(ts,step,box):
   if d>0:alpha=min(alpha,.99*(hi-t)/d)
   elif d<0:alpha=min(alpha,.99*(lo-t)/d)
  if alpha<1e-12:return None
  for _ in range(25):
   trial=[t+alpha*d for t,d in zip(ts,step)];new=at(trial)
   if new is not None and new[4]<=energy+1e-4*alpha*dot(g,step)+1e-13:break
   alpha*=.5
  else:return None
  ts=trial
 return None

def dual_slack(cells,v):
 x,y,z,u,w=v
 def col(cell):
  kind,ix=cell
  if kind=='cube':i,j,k=ix;return [1,0,j,k,0,i]
  n,ll=ix;return [0,1,0,0,ll,n]
 def cost(cell):
  kind,ix=cell
  if kind=='cube':i,j,k=ix;return z*x*i*j+z*w*i*k+x*w*j*k
  n,ll=ix;return z*z*(n==2)+z*y*n+z*u*n*ll
 for ids in combinations(range(len(cells)),6):
  dual=solve([col(cells[i])for i in ids],[cost(cells[i])for i in ids])
  if dual is not None:break
 if dual is None:return None
 allcells=[('cube',ix)for ix in product((0,1),repeat=3)]+[('line',(n,ll))for n,ll in product(range(3),range(2))]
 slacks=[cost(c)-dot(col(c),dual)for c in allcells];eq=max(abs(cost(c)-dot(col(c),dual))for c in cells)
 return min(slacks),eq

def main():
 signal.alarm(540);start=time.monotonic();source=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text());supports=[(i,row)for i,row in enumerate(source['supports'])if row['rank']==6 and len(row['cells'])==7]
 out=dict(status='BOUNDED_FLOAT_DISCOVERY',scope='Two free masses retained, generic positive intervals only. Floating Newton failure is not impossibility. Only profiles with exact CP congruence realization retained.',profiles=0,feasible_boxes=0,interior_critical_points=0,hard_dominance=0,contrast_bounds=0,candidates=[],closest=[],failed_newton=0)
 stop=False
 for l,r in product(range(3,15),repeat=2):
  if not(2*l>r and 2*r>l):continue
  for a,b,s in product(range(1,l),range(1,r),(-1,1)):
   if time.monotonic()-start>480:stop=True;break
   pops=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
   if min(pops)<=0:continue
   realization=realize(l,r,a,b,s)
   if realization is None:continue
   out['profiles']+=1;al,rh,als,rhs=F(a,l),F(b,r),F(a-s,l),F(b+s,r);f,g=F(3*a-s,3*l),F(3*b+s,3*r);t1,t2=F(2*l-r,3),F(2*r-l,3)
   vec=[F(2*a)*(1-f),F(-2*s,3),F(2*b)*(1-g),F(a-s)*(1-f),F(b+s)*(1-g)];base=[[0.]*5 for _ in range(5)]
   for i,pop in enumerate(pops):outer(base,RAW[i],3*(2 if i<4 else 1)*pop)
   outer(base,(a,r,b,-(a-s),-(b+s)),F(-2,l+r));outer(base,(-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s)),F(-2*(l+r),9*l*l*r*r))
   soft=[];point=(1,al,rh,als,rhs)
   for index,row in supports:
    weights=[sum(F(x)*v for x,v in zip(w,point))for w in row['particular']];direction=list(map(F,row['kernel'][0]));interval=bounds(weights,direction)
    if interval is None:continue
    M=[v[:]for v in base];E=[[0.]*5 for _ in range(5)]
    for cell,w,d in zip(row['cells'],weights,direction):outer(M,cell_row(2,*cell),-t2*w);outer(E,cell_row(2,*cell),-t2*d)
    soft.append((index,row['cells'],M,E,interval,weights,direction))
   for eh,lh,other in PATTERNS:
    pair=rhs if lh else 1-rhs;nu0=4*al-2+2*rh+2*als;up=nu0-other*(1-pair)-eh*pair
    hard=[('cube',(1,0,0),2-2*rh-2*als,1),('cube',(0,1,0),2*rh,-1),('cube',(0,0,1),2*als,-1),('cube',(0,1,1),F(0),1),('line',(eh,lh),pair-up,1),('line',(eh+1,lh),up,-1),('line',(other,1-lh),1-pair,0)]
    ib=bounds([w for _,_,w,d in hard],[d for _,_,w,d in hard])
    if ib is None:continue
    D=[[0.]*5 for _ in range(5)];H=[[0.]*5 for _ in range(5)]
    for kind,ix,w,d in hard:outer(H,cell_row(1,kind,ix),-t1*w);outer(D,cell_row(1,kind,ix),-t1*d)
    for index,cells,sm,E,jb,weights,direction in soft:
     if time.monotonic()-start>480:stop=True;break
     out['feasible_boxes']+=1;M=[[sm[i][j]+H[i][j]for j in range(5)]for i in range(5)];result=minimize(M,[D,E],vec,[ib,jb])
     if result is None:out['failed_newton']+=1;continue
     ts,v,iteration=result
     if any(min(t-lo,hi-t)<1e-7*(hi-lo)for t,(lo,hi)in zip(ts,[ib,jb])):continue
     out['interior_critical_points']+=1;x,y,z,u,w=v
     if not(x>max(z,u)+1e-7 and min(z,u,w)>1e-7):continue
     t=w/x
     if other==1 and(eh,lh)in((0,1),(1,0))and t>=1-1e-7:continue
     if(eh,lh,other)in((1,0,0),(0,1,2))and t<=1+1e-7:continue
     out['hard_dominance']+=1
     if max(x,z,u,w)>.5+1e-7:continue
     out['contrast_bounds']+=1;slack,eq=dual_slack(cells,v)
     rec=dict(profile=[l,r,a,b,s],realization=realization,hard_pattern=[eh,lh,other],support_index=index,masses=ts,potential=v,min_soft_slack=slack,max_active_slack=eq,iterations=iteration)
     if slack>=-1e-7 and eq<=1e-7:out['candidates'].append(rec)
     out['closest'].append(rec);out['closest']=sorted(out['closest'],key=lambda r:r['min_soft_slack'],reverse=True)[:12]
    if stop:break
   if stop:break
  if stop:break
 out.update(elapsed_seconds=time.monotonic()-start,stopped_at_time_budget=stop,parameters=dict(l_range=[3,14],r_range=[3,14],newton_iterations=55,max_seconds=480,gradient_tolerance=1e-9,admissibility_tolerance=1e-7))
 (HERE/'discovery_ig.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in('candidates','closest')},indent=2));print('candidates',len(out['candidates']))
if __name__=='__main__':main()
